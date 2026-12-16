// Runs a Python script with the project's virtual environment, on Windows and Linux alike.
// Usage: node tools/py.mjs tools/build_docs.py [args...]
import { spawnSync } from "node:child_process";
import { existsSync } from "node:fs";
import { join } from "node:path";

const candidates = [
  join(".venv", "Scripts", "python.exe"), // Windows
  join(".venv", "bin", "python"),         // Linux / macOS
];
const python = candidates.find((p) => existsSync(p));
if (!python) {
  console.error("No .venv found. Create it with:\n  python -m venv .venv\n  .venv/Scripts/python -m pip install -r tools/requirements.txt");
  process.exit(1);
}
const result = spawnSync(python, process.argv.slice(2), { stdio: "inherit" });
process.exit(result.status ?? 1);
