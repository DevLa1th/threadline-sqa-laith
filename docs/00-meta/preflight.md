# Preflight — 2026-11-10

Machine: Windows 11 Pro, PowerShell + Git Bash. Project folder: `C:\Users\Nothing\Desktop\QA project` (path contains a space — quote it).

| Tool | Status | Version / note |
|---|---|---|
| git | found | 2.55.0 — **no user.name / user.email configured** (commits must be made by group members with their own identity) |
| node / npm | found | 24.18.0 / 11.16.0 |
| python | found | 3.14.6 (host). Documentation tools run in `.venv` (3.14). The backend will be pinned to 3.12 later (Stage 2). |
| uv | missing | not needed yet (Stage 2) |
| docker | **missing** | needed from Stage 2 (Compose, SonarQube) — see HUMAN_TODO |
| gh (GitHub CLI) | **missing** | needed from Stage 2 — see HUMAN_TODO |
| java | missing on the system | portable Temurin JRE 21.0.13 downloaded to `.tools/jre` (SHA-256 verified), git-ignored |
| PlantUML | — | `plantuml.jar` 1.2026.9 in `.tools/` (git-ignored); built-in layout engine, no Graphviz needed |
| pandoc | missing on the system | bundled by the Python package `pypandoc_binary` (Pandoc 3.9) in `.venv` |
| make | missing | root `npm run …` scripts are the task runner |
| Microsoft Word | found | used by `tools/word_export.ps1` to update the table of contents and export PDF |
| Edge / Chrome | found | not used yet |

## Rebuild the tools on another machine

```bash
python -m venv .venv
.venv/Scripts/python -m pip install -r tools/requirements.txt      # Windows (Linux/macOS: .venv/bin/python)
```

Then put a Java runtime and `plantuml.jar` in `.tools/` (or install Java and PlantUML), and run `npm run docs`.
