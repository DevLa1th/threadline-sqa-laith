---
title: "SQA Phase 2 — Individual Implementation Note"
subtitle: "{{shop_name}} online clothing shop — {{sqa_name}} ({{sqa_code}}), {{sqa_instructor}}"
author: "Laith Hindawi ({{laith_student_id}}) — individual work"
date: "{{sqa02_laith_status_line}}"
lang: en-GB
---

| Version | Date | Author | Change | Caused by (Phase 1 feedback) |
|---------|------------|---------------|---------------------------------------------|-------------------------------|
| 0.1 | 2026-12-16 | Laith Hindawi | First draft: toolchain files and this note | TODO(human): Phase 1 feedback not yet recorded |
| 0.2 | 2026-12-16 | Laith Hindawi | Real results from the first pipeline runs, gate-blocked PR, evidence links | First runs (no feedback item) |
| 0.3 | 2026-12-16 | Laith Hindawi | Independent-review fixes: line-coverage gate ([CR #3](https://github.com/DevLa1th/threadline-sqa-laith/issues/3)), added checks, honest status of open items | Review (LOG-27), not Phase 1 feedback |

Table: Document control and change log

# 1 What I built

I implemented our group's toolchain design (SQA plan v1, §6, §9, §10) in my personal repository
[DevLa1th/threadline-sqa-laith](https://github.com/DevLa1th/threadline-sqa-laith). Our project had no code yet, so
I first added a small, tested slice: order totals in whole cents (BR2), the cart quantity rule (BR3) and a `/api/v1/quote` endpoint.

| Element | What is in the repository |
|-------------------|-------------------------------------------------------------------------------------------|
| IM1 Change control | Protected `main` (1 approving review by another member, required checks `quality`, `dependency-review`, `pr-title`, no bypass, squash only), set by `tools/setup-github.ps1`; `CODEOWNERS`; PR template; Conventional Commits check on PR titles; `CHANGELOG.md`. **Release tag: NOT YET** (made after PR #1 is merged) |
| IM2 Docker | Multi-stage `Dockerfile` (base image pinned by digest, Debian security updates, non-root user, health check); `compose.yaml` starts the API and PostgreSQL, and the `quality` profile adds SonarQube Community Build 26.12 and its PostgreSQL with named volumes; image scanned with Trivy 0.77. **Local stack: NOT YET RUN** (needs WSL, §3) |
| IM3 SonarQube | Profile "{{shop_name}} way" (copy of Sonar way plus S134 nesting depth and S138 function length) and gate "{{shop_name}} gate", kept as files in `quality/` and applied by `quality/sonar_bootstrap.py`; coverage report imported. **New-code definition: NOT YET SET** (it belongs to the local instance) |
| IM4 Pipeline and board | `.github/workflows/quality.yml`: build → lint → type check → dependency audit → secret scan → requirement checks → tests with coverage → SonarQube analysis → gate check → image build → image scan; any failed step fails the run. Dependabot (pip, Docker, Actions) and dependency review. Issue forms, severity and priority labels. **Board: NOT YET CREATED** (my GitHub login lacks the `project` permission) |

Table: What I built, by rubric element

# 2 Decisions and deviations from the Phase 1 design

| Phase 1 design | What I did | Why |
|--------------------------------|---------------------------------------------|--------------------------------------------------|
| Jobs lint, tests, sonar, security, e2e, perf | One `quality` job in the brief's order, plus dependency review and PR-title check | e2e (Playwright), k6, Vitest and semgrep need the front end and the order code, which do not exist yet |
| Coverage ≥ 80 % for back end and front end | Back end only | There is no front end yet |
| Gate on overall code (§10) | Same seven conditions with SonarQube's current metric names ("MQR" mode, which rates issues by impact: blocker, high …) | The 26.x Community Build uses these names. Line coverage since [CR #3](https://github.com/DevLa1th/threadline-sqa-laith/issues/3); the first runs used line + branch coverage |
| Gate checked in CI | Each run starts a throw-away SonarQube (a fresh container for that run only), applies the same files, and the scan waits for the gate | Community Build cannot analyse pull requests; this still stops a bad PR before merge |
| Permanent SonarQube for `main`, new code = previous version | NOT YET RUNNING | Needs Docker on my laptop (§3); CI uses overall code because a fresh server has no history |
| Image scan fails on HIGH/CRITICAL | Fails only on findings that have a fix (`--ignore-unfixed`) | Unfixed findings cannot be acted on; they are still listed in the log |
| CODEOWNERS both members | Only me for now | TODO(human): add Waleed's GitHub name; until then reviews are required, not code-owner reviews |
| Pinned versions | Actions pinned to a commit SHA; images to exact versions; base image by digest | Tags can be moved; Dependabot proposes updates. `apt-get upgrade` takes the newest Debian fixes at build time, so two builds can differ |

Table: Decisions and deviations

# 3 Problems and how I solved them

| Problem met | How I solved it |
|------------------------------------------|---------------------------------------------------------------------|
| No application code to analyse | Smallest slice that matches our business rules, 21 tests marked with their requirement |
| Run 1: SonarQube setup failed with 401 | The new admin password broke SonarQube's password policy and the script ignored the error; CI password now meets the policy and the script stops on the real error |
| Run 2: built-in profile not found by its name | The script now copies the built-in default Python profile |
| Run 3: image scan, 9 HIGH (glibc, OpenSSL, zstd) | All had fixed versions; the runtime stage now installs Debian security updates; the next scan passed |
| Dependency review answered "Forbidden" | Turned on Dependabot alerts for the repository; the job then passed |
| Branch protection call: "Problems parsing JSON" | Windows PowerShell 5.1 changes piped text; the script now sends the JSON as a UTF-8 file and stops on errors |
| gitleaks: 3 findings | False positives: commit SHAs used as image tags in my saved Trivy output; listed by fingerprint in `.gitleaksignore`, so new findings still fail |
| An inline comment became part of the Trivy command | YAML folded text keeps `#`; moved the note into the step name |
| Docker Desktop needs WSL 2, which needs admin rights and a restart | Docker Desktop is installed; WSL and the local stack wait for the restart, so the CI runs carry the evidence for now |

Table: Problems and solutions

# 4 First results compared with the Phase 1 objectives

| Objective / metric | Target | First result | Source |
|-------------------------------|-------------|----------------------------------------|------------------------------|
| QO6 M9 line coverage, back end | ≥ 80 % | 100 % line coverage (55 lines of code) | SonarQube, [run 49743634447](https://github.com/DevLa1th/threadline-sqa-laith/actions/runs/49743634447) |
| QO6 M10 maintainability rating | A | A, technical debt 0 min | Same run |
| QO6 M11 duplicated lines | ≤ 3 % | 0 % | Same run |
| QO4/QO6 reliability and security rating; blocker and high issues | A; 0 | A, A; 0 and 0 (0 security hotspots) | Same run |
| QO4 M6 critical/high vulnerabilities | 0 | First scan 9 HIGH with a fix, after the fix 0 (unfixed ones not counted) | Trivy, runs 49743053821 and 49743634447 |
| QO7 M12 PRs with approval and green gate | 100 % | NOT YET MEASURED: no PR merged yet | GitHub PR history |

Table: First results

# 5 What the group should keep in Phase 3

All seven gate conditions met their targets on the first green run, but with only 55 lines of code; the real test comes in Phase 3. Keep:
the gate and profile as files with the bootstrap script, so every member's SonarQube has the same rules; the throw-away SonarQube in
CI, which gives a pull-request gate on the free Community Build; actions pinned by SHA; the requirement markers on tests.

# Appendix A — Verification against the design

| Objective / risk | Metric | Tool setting | Evidence |
|-----------|--------|----------------------------------|------------------------------------------|
| QO6, RK9 | M9 | `--cov-fail-under=80`; gate `line_coverage < 80` fails; `req_lint` and `trace_check` fail on a requirement problem | Line coverage 100 %: [run 49743634447](https://github.com/DevLa1th/threadline-sqa-laith/actions/runs/49743634447); line-coverage gate and all checks green in [run 49747156013](https://github.com/DevLa1th/threadline-sqa-laith/actions/runs/49747156013) |
| QO6 | M10, M11 | Gate: maintainability worse than A, duplicated lines > 3 % fail | [PR #2](https://github.com/DevLa1th/threadline-sqa-laith/pull/2): `quality` check failed, duplicated lines 62.4 % ([run 49744355934](https://github.com/DevLa1th/threadline-sqa-laith/actions/runs/49744355934)), then passed after the fix, 0 % ([run 49744889844](https://github.com/DevLa1th/threadline-sqa-laith/actions/runs/49744889844)). **Not merged yet**: it needs Waleed's approval |
| QO6 | M10 | Profile: S134, S138 active in our profile | Run 49747156013: project uses "Threadline way"; S134 and S138 off in Sonar way, on in ours (`evidence/sonar-measures-run-49747156013.json`) |
| QO4, RK4 | M6 | Trivy `--severity HIGH,CRITICAL --ignore-unfixed --exit-code 1`; pip-audit; gitleaks; dependency review `fail-on-severity: high`; Dependabot | 9 HIGH failed [run 49743053821](https://github.com/DevLa1th/threadline-sqa-laith/actions/runs/49743053821), 0 in run 49743634447 (`evidence/trivy-*.txt`) |
| QO4, QO6 | — | Gate: reliability and security rating A, 0 blocker and 0 high issues | OK in run 49743634447 (`evidence/sonar-measures-*.json`) |
| QO7, RK5, RK6 | M12 | Branch protection: 1 approval, 3 required checks, no bypass, squash only; PR-title check | `evidence/github-settings.txt` (read back from GitHub); M12 NOT YET MEASURED (no merge yet) |
| QO7 | M13 | Issue forms, labels S1–S4 and P1–P3; board columns = defect lifecycle | Labels in `github-settings.txt`; first change request [#3](https://github.com/DevLa1th/threadline-sqa-laith/issues/3); board NOT YET CREATED |

Table: Traceability matrix with actual settings and evidence

# Appendix B — AI use

<!-- gen:ailog sqa from=26 -->
