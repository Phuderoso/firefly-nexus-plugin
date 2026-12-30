#!/usr/bin/env node
"use strict";

// Cross-platform launcher for plugin hosts. Finds uv on PATH and in the usual
// install directories, then starts the locked server. Desktop apps often start
// with a minimal PATH, so a bare "uv" command is not enough.

const { spawn } = require("child_process");
const { existsSync } = require("fs");
const { homedir } = require("os");
const { dirname, join } = require("path");

const ROOT = join(__dirname, "..");
const SERVER = join(ROOT, "server.py");

function uvCandidates() {
  const home = homedir();
  if (process.platform === "win32") {
    return [
      join(home, ".local", "bin", "uv.exe"),
      join(home, ".cargo", "bin", "uv.exe"),
    ];
  }
  return [
    join(home, ".local", "bin", "uv"),
    join(home, ".cargo", "bin", "uv"),
    "/opt/homebrew/bin/uv",
    "/usr/local/bin/uv",
  ];
}

function findUv() {
  const pathValue = process.env.PATH || process.env.Path || "";
  const names = process.platform === "win32" ? ["uv.exe", "uv.cmd", "uv"] : ["uv"];
  for (const dir of pathValue.split(process.platform === "win32" ? ";" : ":")) {
    if (!dir) {
      continue;
    }
    for (const name of names) {
      const candidate = join(dir, name);
      if (existsSync(candidate)) {
        return candidate;
      }
    }
  }
  for (const candidate of uvCandidates()) {
    if (existsSync(candidate)) {
      return candidate;
    }
  }
  return "";
}

function missingUv() {
  const lines = [
    'Firefly Nexus could not start: "uv" was not found.',
    "Looked on PATH and in the usual uv install directories.",
    "Install uv, then restart the app:",
    "  macOS / Linux:  curl -LsSf https://astral.sh/uv/install.sh | sh",
    "  Homebrew:       brew install uv",
    '  Windows:        powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"',
    "  More options:   https://docs.astral.sh/uv/getting-started/installation/",
  ];
  process.stderr.write(lines.join("\n") + "\n");
  process.exit(127);
}

const uv = findUv();
if (!uv) {
  missingUv();
}

const child = spawn(
  uv,
  [
    "run",
    "--directory",
    ROOT,
    "--project",
    ROOT,
    "--frozen",
    "--isolated",
    "--no-dev",
    "--no-build",
    "--no-config",
    "--no-python-downloads",
    SERVER,
    ...process.argv.slice(2),
  ],
  { stdio: "inherit", windowsHide: true },
);

child.on("error", (err) => {
  process.stderr.write("Firefly Nexus could not start uv: " + err.message + "\n");
  process.exit(1);
});

child.on("exit", (code, signal) => {
  if (signal) {
    process.kill(process.pid, signal);
    return;
  }
  process.exit(code === null ? 1 : code);
});
