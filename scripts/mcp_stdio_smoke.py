"""Smoke-test a Firefly Nexus stdio launch: initialize, then tools/list.

The plugin hosts speak newline-delimited JSON-RPC on stdin/stdout. This script
starts the same command a host would run and checks that the server answers.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from typing import Any


EXPECTED_SERVER_NAME = "nexus"
EXPECTED_SERVER_VERSION = "0.3.4"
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


def _read_rpc(proc: subprocess.Popen[str], label: str) -> dict[str, Any]:
    assert proc.stdout is not None
    line = proc.stdout.readline()
    if not line:
        stderr = proc.stderr.read() if proc.stderr is not None else ""
        raise SystemExit(f"{label}: server closed stdout. stderr:\n{stderr}")
    try:
        message = json.loads(line)
    except json.JSONDecodeError as exc:
        raise SystemExit(f"{label}: stdout was not JSON: {line!r}") from exc
    if not isinstance(message, dict):
        raise SystemExit(f"{label}: expected a JSON object, got {type(message).__name__}")
    return message


def _send(proc: subprocess.Popen[str], payload: dict[str, Any]) -> None:
    assert proc.stdin is not None
    proc.stdin.write(json.dumps(payload) + "\n")
    proc.stdin.flush()


def smoke(command: list[str]) -> None:
    proc = subprocess.Popen(
        command,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    try:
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
        _send(proc, {"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
        listed = _read_rpc(proc, "tools/list")
        if listed.get("id") != 2 or "result" not in listed:
            raise SystemExit(f"tools/list failed: {listed}")
        tools = listed["result"].get("tools") or []
        names = {tool.get("name") for tool in tools if isinstance(tool, dict)}
        missing = EXPECTED_TOOLS - names
        if missing:
            raise SystemExit(f"tools/list missing {sorted(missing)}; got {sorted(names)}")
        print(
            f"ok: {server_info.get('name')} {server_info.get('version')} "
            f"listed {len(names)} tools via {' '.join(command)}"
        )
    finally:
        if proc.stdin is not None:
            proc.stdin.close()
        proc.kill()
        proc.wait(timeout=10)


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
