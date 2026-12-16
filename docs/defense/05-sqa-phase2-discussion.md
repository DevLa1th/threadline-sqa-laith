# Discussion 2 — study notes (SQA Phase 2, Laith)

Answers to the areas the brief lists (§3.7). Open the file while you explain it.

**Branch protection (IM1).** One approving review by someone else → nobody merges unreviewed code (QO7, RK5). Required checks
`quality`, `dependency-review`, `pr-title` → nothing merges with failing tests, gate, vulnerable dependency or a bad title. "Include
administrators" → I cannot bypass it either. Squash only → one Conventional-Commit per PR on `main`.

**Dockerfile (IM2).** Stage 1 (`build`) makes a virtual environment and installs only `requirements.txt`. Stage 2 starts from a clean
slim image, copies the environment and `app/`, creates user `app` (uid 10001) and switches to it → no root, no pip cache, smaller image.
`HEALTHCHECK` calls `/health`. `.dockerignore` lets in only the requirements and the code.

**Compose (IM2).** `api` builds the Dockerfile and waits until `db` is healthy (`pg_isready`). Passwords come from `.env`, never from git.
Profile `quality` adds `sonarqube` (pinned 26.12 Community Build) and `sonar-db`; named volumes keep data, extensions and logs when containers are removed.

**Highest image-scan finding (IM2).** The first Trivy scan (run 49743053821) found 9 HIGH, 0 CRITICAL, all in Debian packages of
the base image, all with a fixed version. The worst: glibc CVE-2026-136270 (privilege escalation through the `OUTPUT_CHARSET`
variable in AT_SECURE programs). Handled by `apt-get upgrade` in the runtime stage; the next scan passed. Saved in
`docs/sqa/evidence/trivy-run-49743053821-before.txt`.

**SonarQube (IM3).** Profile "Threadline way" = copy of Sonar way (which cannot be edited) + S134 (nesting deeper than 3) and
S138 (very long functions), both for QO6 analysability; the CI export proves they are off in Sonar way and on in ours. No rule
deactivated: none gave a false positive yet. Gate: line coverage < 80 → QO6/M9 (changed from line+branch coverage by CR #3);
duplicated lines > 3 % → M11; maintainability worse than A → M10; reliability and security worse than A, any blocker or high
issue → QO4/QO6. New code = previous version, set on the local instance (not running yet).

**Workflow (IM4).** checkout (full history for blame) → Python 3.12 → install → ruff → mypy --strict → pip-audit → gitleaks →
req_lint + trace_check → pytest with coverage (fails < 80 %) → fix coverage
paths for the scanner container → bootstrap applies profile and gate to a throw-away SonarQube → scanner with `sonar.qualitygate.wait=true`
(fails when the gate fails) → docker build → Trivy (fails on fixable HIGH/CRITICAL). Separate jobs: dependency review, PR-title check.

**Board (IM4).** Columns = plan Figure 1: New → Triaged → In progress → In review → Verified → Closed / Rejected. Fix PRs say "Refs #n",
so merging does not close the defect before it is verified.

**One deviation.** Gate checked on overall code, not new code, in CI: a throw-away server has no earlier analysis to compare with.

**One AI suggestion I changed or rejected.** TODO(human): pick one from your own review of LOG-26 and say why.
