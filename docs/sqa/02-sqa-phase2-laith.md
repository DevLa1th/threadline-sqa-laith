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

Table: Document control and change log

# 1 What I built

I implemented our group's toolchain design (SQA plan v1, §6, §9, §10) in my personal repository. Our project had no code yet, so
I first added a small, tested slice: order totals in whole cents (BR1, BR2), the cart quantity rule (BR3) and a `/api/v1/quote` endpoint.

| Element | What is in the repository |
|-------------------|-------------------------------------------------------------------------------------------|
| IM1 Change control | Protected `main` (1 approving review by another member, required checks `quality`, `dependency-review`, `pr-title`, no bypass, squash only), set by `tools/setup-github.ps1`; `CODEOWNERS`; PR template; Conventional Commits check on PR titles; `CHANGELOG.md` |
| IM2 Docker | Multi-stage `Dockerfile` running as a non-root user with a health check; `compose.yaml` starts the API and PostgreSQL, and the `quality` profile adds SonarQube Community Build 26.12 and its PostgreSQL with named volumes; image scanned with Trivy 0.77 |
| IM3 SonarQube | Profile "{{shop_name}} way" (copy of Sonar way plus two rules) and gate "{{shop_name}} gate" kept as files in `quality/` and applied by `quality/sonar_bootstrap.py`; new code = previous version; coverage report imported |
| IM4 Pipeline and board | `.github/workflows/quality.yml`: build → lint → tests with coverage → SonarQube analysis → gate check → image build → image scan; any failed step fails the run. Dependabot (pip, Docker, Actions) and dependency review. Defect and change-request forms, severity and priority labels, board "Defects & Changes" with the columns of plan Figure 1 |

Table: What I built, by rubric element

# 2 Decisions and deviations from the Phase 1 design

| Phase 1 design | What I did | Why |
|--------------------------------|---------------------------------------------|--------------------------------------------------|
| Pipeline with lint, tests, sonar, security, e2e jobs | One `quality` job in the brief's order, plus dependency review and PR-title check | e2e, k6, gitleaks and front-end tests need code we have not written yet; added in Phase 3 |
| Coverage ≥ 80 % for back end and front end | Back end only | There is no front end yet |
| Gate on overall code (§10) | Same seven conditions, with SonarQube's current (MQR) metric names | The 26.x Community Build names "high" issues and the ratings this way |
| Gate checked in CI | Every run starts a throw-away SonarQube, applies the same files, and the scan waits for the gate | Community Build cannot analyse pull requests; this still blocks a bad PR before merge |
| New-code definition | Set to "previous version" on my local instance only | A throw-away server has no history, so CI uses overall code |
| CODEOWNERS both members | Only me for now | TODO(human): add Waleed's GitHub name; until then reviews are required, not code-owner reviews |
| Third-party actions | Pinned to a commit SHA, images to exact versions | Tags can be moved; Dependabot proposes updates |

Table: Decisions and deviations

# 3 Problems and how I solved them

- **No code to analyse.** SonarQube, coverage and the image need an application, so I wrote the smallest slice that matches our
  business rules: 21 unit and API tests marked with their requirement (`@pytest.mark.req("FR5")`).
- **Docker is not installed on my laptop.** The pipeline runs everything on GitHub's Linux runner, so the gate works without it; the
  local Compose stack waits until I install Docker Desktop.
- **My GitHub login cannot push workflows or make boards.** The token lacks the `workflow` and `project` scopes; I refresh it with
  `gh auth refresh -s workflow,project`.
- TODO(human): problems met during the first real runs, and how I fixed them.

# 4 First results compared with the Phase 1 objectives

| Objective / metric | Target | First result | Source |
|-------------------------------|-------------|----------------------------------------|------------------------------|
| QO6 M9 line coverage, back end | ≥ 80 % | 100 % of 48 statements, 21 tests passed | Local `pytest --cov` on Python 3.14, 16 Dec, not yet CI |
| QO6 M10 maintainability rating | A | NOT YET MEASURED | First SonarQube run |
| QO6 M11 duplicated lines | ≤ 3 % | NOT YET MEASURED | First SonarQube run |
| QO4 M6 critical/high vulnerabilities | 0 | NOT YET MEASURED | Trivy step, dependency review |
| QO7 M12 PRs with approval and green gate | 100 % | NOT YET MEASURED | GitHub PR history |

Table: First results

# 5 What the group should keep in Phase 3

The gate and profile as files with the bootstrap script, so every member's SonarQube has the same rules; the throw-away SonarQube in
CI, which gives a pull-request gate on the free Community Build; actions pinned by SHA; the requirement markers on tests.

# Appendix A — Verification against the design

| Objective / risk | Metric | Tool setting | Evidence |
|-------------------|------------|-------------------------------------------------|-------------------|
| QO6, RK9 | M9 | `--cov-fail-under=80` and gate `coverage < 80` fails | TODO: blocked PR link, then fixed PR link |
| QO6 | M10, M11 | Gate: maintainability rating worse than A, duplicated lines > 3 % | TODO: SonarQube gate page |
| QO4, RK4 | M6 | Trivy `--severity HIGH,CRITICAL --exit-code 1`; dependency review `fail-on-severity: high`; Dependabot | TODO: run link, alert link |
| QO4, QO6 | — | Gate: reliability and security rating A, 0 blocker and 0 high issues | TODO: SonarQube gate page |
| QO7, RK5, RK6 | M12 | Branch protection: 1 approval, 3 required checks, no bypass; PR-title check | TODO: protection screenshot, PR link |
| QO7 | M13 | Board columns = defect lifecycle; severity labels S1–S4 | TODO: board screenshot |

Table: Traceability matrix with actual settings (evidence added after the runs)

# Appendix B — AI use

<!-- gen:ailog sqa from=26 -->
