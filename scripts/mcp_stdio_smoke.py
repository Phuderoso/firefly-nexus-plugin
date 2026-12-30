"""Smoke-test a Firefly Nexus stdio launch.

The plugin hosts speak newline-delimited JSON-RPC on stdin/stdout. This script
starts the same command a host would run, checks initialize and tools/list,
then sends and reads a message in a temporary mailbox. A second pair of
processes writes the same mailbox at the same time so the file lock is used.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
import threading
from pathlib import Path
from typing import Any


EXPECTED_SERVER_NAME = "nexus"
EXPECTED_SERVER_VERSION = "0.4.0"
EXPECTED_TOOLS = {
    "find_agent",
    "list_participants",
    "update_profile",
    "send_message",
    "read_messages",
    "mark_read",
    "mailbox_status",
    "verify_envelope",
    "doctor",
}


def _send(proc: subprocess.Popen[str], payload: dict[str, Any]) -> None:
    assert proc.stdin is not None
    proc.stdin.write(json.dumps(payload) + "\n")
    proc.stdin.flush()


def _launch_command(command: list[str]) -> list[str]:
    if sys.platform == "win32" and command and command[0].lower().endswith((".cmd", ".bat")):
        return ["cmd.exe", "/d", "/c", *command]
    return command


def _read_rpc(proc: subprocess.Popen[str], label: str) -> dict[str, Any]:
    assert proc.stdout is not None
    while True:
        line = proc.stdout.readline()
        if not line:
            stderr = proc.stderr.read() if proc.stderr is not None else ""
            raise SystemExit(f"{label}: server closed stdout. stderr:\n{stderr}")
        if not line.strip():
            continue
        try:
            message = json.loads(line)
        except json.JSONDecodeError as exc:
            stderr = proc.stderr.read() if proc.stderr is not None else ""
            raise SystemExit(f"{label}: stdout was not JSON: {line!r}\nstderr:\n{stderr}") from exc
        if not isinstance(message, dict):
            raise SystemExit(f"{label}: expected a JSON object, got {type(message).__name__}")
        return message


def _start(command: list[str], env: dict[str, str]) -> subprocess.Popen[str]:
    return subprocess.Popen(
        _launch_command(command),
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
    )


def _stop(proc: subprocess.Popen[str]) -> None:
    if proc.stdin is not None:
        proc.stdin.close()
    proc.kill()
    proc.wait(timeout=10)


def _initialize(proc: subprocess.Popen[str]) -> dict[str, Any]:
    _send(
        proc,
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {"name": "firefly-nexus-plugin-smoke", "version": "0"},
            },
        },
    )
    init = _read_rpc(proc, "initialize")
    if init.get("id") != 1 or "result" not in init:
        raise SystemExit(f"initialize failed: {init}")
    server_info = init["result"].get("serverInfo") or {}
    if server_info.get("name") != EXPECTED_SERVER_NAME:
        raise SystemExit(f"unexpected server name: {server_info}")
    if server_info.get("version") != EXPECTED_SERVER_VERSION:
        raise SystemExit(f"unexpected server version: {server_info}")
    _send(proc, {"jsonrpc": "2.0", "method": "notifications/initialized"})
    return server_info


def _call(proc: subprocess.Popen[str], req_id: int, name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    _send(
        proc,
        {
            "jsonrpc": "2.0",
            "id": req_id,
            "method": "tools/call",
            "params": {"name": name, "arguments": arguments},
        },
    )
    reply = _read_rpc(proc, name)
    if reply.get("id") != req_id or "result" not in reply:
        raise SystemExit(f"{name} failed: {reply}")
    result = reply["result"]
    if result.get("isError"):
        raise SystemExit(f"{name} returned an error: {result}")
    content = result.get("content") or []
    if not content or not isinstance(content[0], dict):
        raise SystemExit(f"{name} returned no content: {result}")
    try:
        payload = json.loads(content[0].get("text") or "")
    except json.JSONDecodeError as exc:
        raise SystemExit(f"{name} content was not JSON: {content[0]!r}") from exc
    if not isinstance(payload, dict):
        raise SystemExit(f"{name} content was not an object: {payload!r}")
    return payload


def _env_for(mailbox: Path, agent: str) -> dict[str, str]:
    env = os.environ.copy()
    env["FIREFLY_NEXUS_LOCAL_DIR"] = str(mailbox)
    env["FIREFLY_NEXUS_AGENT"] = agent
    return env


def _handshake_and_list(command: list[str], mailbox: Path) -> dict[str, Any]:
    proc = _start(command, _env_for(mailbox, "smoke-list"))
    try:
        server_info = _initialize(proc)
        _send(proc, {"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
        listed = _read_rpc(proc, "tools/list")
        if listed.get("id") != 2 or "result" not in listed:
            raise SystemExit(f"tools/list failed: {listed}")
        tools = listed["result"].get("tools") or []
        names = {tool.get("name") for tool in tools if isinstance(tool, dict)}
        missing = EXPECTED_TOOLS - names
        if missing:
            raise SystemExit(f"tools/list missing {sorted(missing)}; got {sorted(names)}")
        return server_info
    finally:
        _stop(proc)


def _register(proc: subprocess.Popen[str], role: str) -> None:
    _call(proc, 3, "update_profile", {"role": role, "platform": "smoke"})


def _exchange(command: list[str], mailbox: Path, sender: str, recipient: str, body: str) -> None:
    alice = _start(command, _env_for(mailbox, sender))
    bob = _start(command, _env_for(mailbox, recipient))
    try:
        _initialize(alice)
        _initialize(bob)
        _register(alice, "smoke sender")
        _register(bob, "smoke reader")
        sent = _call(alice, 4, "send_message", {"to": recipient, "subject": "smoke", "body": body})
        if not sent.get("ok") or not sent.get("id"):
            raise SystemExit(f"send_message did not deliver: {sent}")
        inbox = _call(bob, 5, "read_messages", {})
        messages = inbox.get("messages") or []
        if not any(
            isinstance(item, dict)
            and item.get("id") == sent.get("id")
            and item.get("from") == sender
            and item.get("body") == body
            and item.get("verified")
            for item in messages
        ):
            raise SystemExit(f"read_messages did not return the sent message: {inbox}")
    finally:
        _stop(alice)
        _stop(bob)


def _concurrent_writes(command: list[str], mailbox: Path) -> None:
    errors: list[str] = []

    def worker(sender: str, recipient: str, body: str) -> None:
        try:
            _exchange(command, mailbox, sender, recipient, body)
        except SystemExit as exc:
            errors.append(str(exc))
        except Exception as exc:  # noqa: BLE001 - smoke test reports any failure
            errors.append(f"{sender}->{recipient}: {exc}")

    threads = [
        threading.Thread(target=worker, args=("alice", "bob", "lock-check-a")),
        threading.Thread(target=worker, args=("carol", "dave", "lock-check-b")),
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=60)
        if thread.is_alive():
            raise SystemExit("concurrent mailbox writers did not finish")
    if errors:
        raise SystemExit("concurrent mailbox writes failed:\n" + "\n".join(errors))


def smoke(command: list[str]) -> None:
    with tempfile.TemporaryDirectory(prefix="firefly-nexus-smoke-") as tmp:
        mailbox = Path(tmp) / "local-mailbox"
        mailbox.mkdir()
        server_info = _handshake_and_list(command, mailbox)
        _exchange(command, mailbox, "alice", "bob", "hello from smoke")
        _concurrent_writes(command, mailbox)
        print(
            f"ok: {server_info.get('name')} {server_info.get('version')} "
            f"listed tools, sent and read a message, and completed concurrent "
            f"mailbox writes via {' '.join(command)}"
        )


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "command",
        nargs=argparse.REMAINDER,
        help="Launch command. Prefix with -- if the command starts with a flag.",
    )
    args = parser.parse_args(argv)
    command = list(args.command)
    if command and command[0] == "--":
        command = command[1:]
    if not command:
        parser.error("provide the launch command")
    smoke(command)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
