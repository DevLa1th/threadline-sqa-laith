---
title: "SQA Plan v1 — Analysis and Design"
subtitle: "{{shop_name}} online clothing shop — {{sqa_name}} ({{sqa_code}}), {{sqa_instructor}} — Project Phase 1"
author: "Group: {{team_list}}"
date: "{{sqa01_status_line}}"
lang: en-GB
---

# 1 Purpose, scope and references

**Purpose.** This plan defines how we will assure the quality of {{shop_name}}: which qualities matter, which risks threaten them, and
the processes and tools that check them on every change. It is version 1 (analysis and design); version 2 will record what we
implemented and measured.

**Scope.** The product is {{shop_name}}, a web-based clothing shop: visitors find products, registered customers use a cart,
pay with a simulated payment and follow or cancel orders, and admins manage products, stock and order status. The plan covers its code, documents, configuration and the toolchain (GitHub, Docker,
SonarQube, GitHub Actions).

**References.** IEEE 730 (software quality assurance, adapted); ISO/IEC 25010:2023 (product quality model); Goal–Question–Metric
(Basili); course brief "SQA Project — Phase 1". The outline is adapted for teaching and does
not claim formal compliance.

# 2 Analysis: system context, stakeholders and computing environment

**System context.** Guests and customers use the storefront in a browser, admins
use the back office, and the only external system is a payment gateway, simulated in this project, so no card data is handled.
Compatibility needs no separate objective (the gateway is the only interface) and Safety does not apply (no physical equipment).

| Stakeholder | Main quality concern |
|-------------------|-----------------------------------------------------------------------------|
| Customer | Correct totals, no lost orders, accessible and responsive pages, account safety |
| Admin (shop staff) | Correct stock, only admins can change products and order status |
| Developers ({{team_list}}) | Code that is easy to test and change; fast feedback on every change |
| Instructor | A plan that is enforced by tools and backed by real data |

Table: Stakeholders and their quality concerns

**Computing environment.** Development on Windows 11; back end Python 3.12 (FastAPI), front end React + TypeScript, PostgreSQL 16,
all run with Docker Compose. CI runs on GitHub Actions (Linux). Static analysis with SonarQube Community Build. Only free tools.

# 3 Analysis: quality requirements and objectives (ISO/IEC 25010:2023, GQM)

Each quality objective (QO) is a GQM goal with the question it answers, the metric (M) that answers it and a measurable target.

| QO | Goal (characteristic) | Question | Metric | Target |
|-------|---------------------|------------------------------|--------------------------------|--------------|
| QO1 | Evaluate the *time behaviour* of search from the customer's viewpoint (Performance efficiency) | Is search fast enough under load? | M1 p95 search response time (k6, 1,000 products, 20 users, 5 minutes) | ≤ 2 s |
| QO2 | Evaluate the *correctness* of order amounts from the customer's viewpoint (Functional suitability) | Are totals ever wrong? | M2 share of generated orders with exact totals | 100 % of ≥ 200 |
| QO3 | Evaluate the *faultlessness* of checkout from the shop's viewpoint (Reliability) | Can concurrent checkouts sell the same unit twice? | M3 runs in which 1 order is created, 9 checkouts are refused before payment and stock never goes below 0 | 20 / 20 |
| QO4 | Evaluate *confidentiality and integrity* from the customer's and shop's viewpoint (Security) | Are passwords, admin functions and dependencies safe? | M4 passwords not stored as a salted memory-hard hash; M5 non-admin changes refused; M6 critical/high vulnerabilities | 0; 100 %; 0 |
| QO5 | Evaluate *inclusivity and adaptability* of the pages from the user's viewpoint (Interaction capability, Flexibility) | Can all users use the pages on any screen? | M7 serious/critical axe findings; M8 pages with horizontal scroll | 0; 0 |
| QO6 | Evaluate the *testability and analysability* of the code from the developers' viewpoint (Maintainability) | Is the code tested and clean? | M9 line coverage, back end and front end each; M10 SonarQube maintainability rating; M11 duplicated lines | ≥ 80 %; A; ≤ 3 % |
| QO7 | Evaluate *change control* from the instructor's viewpoint (process) | Does every change pass review and the gate? | M12 merged PRs with one approving review and a green gate; M13 open S1/S2 defects at a release | 100 %; 0 |

Table: Quality objectives (GQM)

# 4 Analysis: quality risk analysis

Probability (P) and impact (I) are rated 1 (low) to 3 (high); exposure = P × I.

| Risk | Description | P | I | Exp. | Mitigation | QO | Owner |
|--------|--------------------------------|---|---|------|-------------------------------------|-------|----------|
| RK5 | AI-generated code or text with errors, or AI use not logged | 3 | 3 | 9 | Human review of every PR; AI-use log; AI disclosure in PRs | QO7 | Laith |
| RK1 | Two customers buy the last unit at the same time (oversell) | 2 | 3 | 6 | Stock held with row locks during payment; concurrency test | QO3 | Waleed |
| RK2 | Wrong totals from rounding or float arithmetic | 2 | 3 | 6 | Money in whole cents; lint rule against floats; property tests | QO2 | Waleed |
| RK6 | Two-person team and four deadlines in six weeks | 3 | 2 | 6 | Scope fixed at six functions; schedule (§7); small PRs | QO7 | Laith |
| RK10 | Toolchain fails: SonarQube memory on Docker for Windows, free CI minutes, demo stack not starting on a clean machine | 3 | 2 | 6 | Pinned versions; documented Docker settings; cached CI jobs; clean-machine rehearsal before the demo | QO7 | Waleed |
| RK4 | Vulnerable dependency or secret committed to git | 2 | 2 | 4 | Dependency, container and secret scans in CI; GitHub secrets | QO4 | Waleed |
| RK7 | Search becomes slow as the catalogue grows | 2 | 2 | 4 | Database indexes, cache, load test before each release | QO1 | Waleed |
| RK8 | Animations and layout harm accessibility on phones | 2 | 2 | 4 | Reduced-motion support; axe and viewport tests | QO5 | Laith |
| RK9 | Documents and code drift apart | 2 | 2 | 4 | Requirement IDs in tests; traceability check in CI | QO6 | Laith |
| RK3 | A customer reaches admin functions | 1 | 3 | 3 | Deny by default; test of every admin route | QO4 | Waleed |

Table: Quality risk register (highest exposure first)

# 5 Design: organisation, roles and responsibilities

| Role | Person | Responsibilities |
|----------------------------|--------------------|----------------------------------------------------------------|
| SQA lead, configuration manager | Laith Hindawi | Owns this plan, triages defects, manages branches, tags and releases, runs SCM audits |
| Test lead, toolchain owner | Waleed AlQisani | Owns the test strategy, CI pipeline, SonarQube gate and profile, runs CI and documentation audits |
| Developers and reviewers | Both | Write code with tests; review each other's pull requests |

Table: Roles

Independence: the author of a pull request never approves it, and each member audits the other's area (Waleed audits SCM, Laith
audits CI and documentation). We swap the lead roles halfway through Phase 2 so that both of us operate every tool.

# 6 Design: software configuration management plan

- **Configuration items:** source code, requirements file, documents and diagrams, Docker and CI configuration, SonarQube profile and
  gate definitions, test data. All live in one GitHub repository; the professor's material and secrets are never committed.
- **Branching:** the repository is public, so branch protection is free. `main` is protected: no direct pushes, one approving review,
  required checks (lint, tests, sonar, security, e2e) and "do not allow bypassing" for admins. Work happens on short branches
  `feat/…`, `fix/#n-…`, `docs/…`, `chore/…`.
- **Commits:** Conventional Commits (`feat:`, `fix:`, `docs:` …) that cite the requirement or issue, e.g. `fix(cart): refuse 11 units (#12)`.
  Pull-request titles follow the same format, because squash-merge turns the title into the commit on `main`.
- **Change control:** every change starts as an issue (feature, defect or change request). A pull request links the issue, lists the
  requirement it serves with "Refs #n", states AI assistance, needs one approving review and a green pipeline, and is squash-merged. Both members form the
  change control board for change requests that alter requirements.
- **Baselines and releases:** semantic version tags — `v0.1.0` (walking skeleton), `v1.0.0` (Phase 2 release) — with a `CHANGELOG.md`.
- **Status accounting and audit:** the GitHub history, issue board and tags are the record; the SCM audit (§7) checks them.

# 7 Design: evaluations, reviews, audits and test strategy

| Level | What it checks | Tool | Exit criterion |
|------------------|-------------------------------------------------|--------------------------|----------------------------|
| Unit | Pricing, cart rules, order status rules | pytest, Vitest | All pass; coverage ≥ 80 % |
| Integration | API with a real PostgreSQL database; concurrency | pytest, Docker | All pass; concurrency test 20/20 runs |
| End-to-end | Register → find → cart → checkout → track | Playwright (3 browsers) + one manual pass on an iPhone | All pass on Chromium, Firefox, WebKit |
| Accessibility, layout | WCAG 2.2 AA on 8 pages; 360–1920 px | axe-core, Playwright | 0 serious/critical; no horizontal scroll |
| Performance | Search under load (before each release, 1,000 products, 20 users, 5 minutes; result stored) | k6 | p95 ≤ 2 s |
| Security | Admin routes, secrets, dependencies, images | pytest, gitleaks, pip-audit, npm audit, Trivy | 0 critical/high |

Table: Test levels

**Test design techniques:** boundary values (quantity 0/1/10/11; subtotal 74.95/75.00), state-transition tests for the order statuses,
a decision table for checkout outcomes, and property-based tests for totals. Each test carries the ID of the requirement it checks.

**Reviews:** every pull request is reviewed against a checklist (tests added, IDs cited, no secrets, AI use stated); each document is
reviewed by the member who did not write it. **Audits (Phase 2, week 8):** SCM audit (branch rules, commit format, reviews, tags), CI
and tool audit (pipeline and gate match this plan), documentation audit (traceability, AI log). Findings become issues with an owner
and a due date.

| Week (of 10) | SQA milestone |
|--------------|------------------------------------------------------------------------------|
| 5 | Repository, branch protection, Docker stack, SonarQube profile and gate set up |
| 6 | First green pipeline and quality gate; tag `v0.1.0` |
| 7–8 | Tests and defects through the workflow; audits run; first load test |
| 9 | Corrective actions closed; tag `v1.0.0`; SQA plan v2 and reports |

Table: SQA schedule (Phase 2)

# 8 Design: standards, practices and conventions

- **Code:** Python typed and checked with ruff and mypy; TypeScript strict with ESLint and Prettier; money only in whole cents, enforced
  by a semgrep rule in the lint job that rejects floating-point money.
- **Definition of done:** tests written with the feature and passing, lint clean, quality gate green, requirement IDs updated, reviewed.
- **Analysis exclusions:** third-party and generated code (UI component library, generated API client) is excluded from SonarQube
  coverage and duplication, because we do not maintain it; it is still covered by end-to-end and accessibility tests. Our own code is
  never excluded to pass the gate.
- **AI use:** allowed for drafts and code; every AI-assisted artefact is reviewed, logged in the AI-use log (Appendix B) and stated in
  the pull request.

# 9 Design: defect reporting, tracking and corrective action

Defects are GitHub issues created from a defect form (Appendix A) and tracked on the board "Defects & Changes", whose columns are the
states of Figure 1. Fix PRs use "Refs #n" (not "Fixes #n") so that merging does not close the issue before it is verified. Change
requests use the same columns, with "Triaged" meaning approved by both members.

![Figure 1 — Defect workflow (UML 2.5.1 state machine)](../diagrams/out/D04-defect-lifecycle.png){width=11cm}

| Severity | Meaning | Response target |
|---------------|------------------------------------------------------------|-------------------------------|
| S1 Critical | Wrong money, lost order, security hole, system down | Fix started the same day; blocks release |
| S2 Major | A requirement fails, no workaround | Fixed before the next release |
| S3 Minor | A requirement fails, a workaround exists | Planned in the next two weeks |
| S4 Cosmetic | Layout or text problem | When time allows |

Table: Defect severity

**Corrective action:** every S1 or S2 defect gets a short root-cause note (5 whys) and a regression test; if the cause is in the
process (e.g. a missing check), we change the pipeline or checklist. **Defect metrics:** open defects by severity, time to close, and
defects found after merge.

# 10 Design: quality toolchain

Figure 2 shows the pipeline that runs on every pull request; any failed step fails the pipeline and blocks the merge. The k6 load
test is not in this pipeline: it runs before each release (1,000 products, 20 users, 5 minutes) and its result is stored.

![Figure 2 — Quality pipeline (UML 2.5.1 activity diagram)](../diagrams/out/D05-ci-pipeline.png){width=10cm}

| Quality gate condition (SonarQube, overall code) | Threshold |
|-----------------------------------------------------------|-----------------------|
| Line coverage | ≥ 80 % |
| Duplicated lines | ≤ 3 % |
| Reliability, security and maintainability ratings | A |
| Blocker or high-severity issues | 0 |

Table: Quality gate "{{shop_name}} gate"

- **Quality profile:** "{{shop_name}} way" extends SonarQube's built-in "Sonar way" for Python and TypeScript (the built-in profile cannot
  be edited). Profile and gate are kept as files in the repository and applied by a script, so they cannot drift.
- **SonarQube setup:** the Community Build cannot analyse pull requests, so the CI job starts a temporary SonarQube container and fails on
  the gate above; the gate therefore uses overall-code conditions, because a fresh server has no earlier analysis to compare with. After
  each merge, `main` is analysed into a permanent instance in our Docker Compose stack (version pinned); it keeps the history for trend
  charts and is where security hotspots are reviewed and issues are triaged.
- **Coverage per code base:** besides the gate, the test jobs fail below 80 % (pytest `--cov-fail-under=80`, Vitest coverage threshold 80).
- **Docker:** one Compose file starts the shop (database, API, web) with one command; a `quality` profile adds SonarQube and its database.
- **Board:** GitHub Projects board with the columns of Figure 1; labels for type, severity and priority.

# 11 SQA documents, records and feedback to the team

| Record | Where | Who |
|---------------------------------------|-----------------------------------------|------------------|
| This plan (v1, v2 with change history) | Repository, `docs/sqa` | SQA lead |
| Test and coverage results | CI artefacts of each run | Test lead |
| SonarQube measures and trends | SonarQube instance, exported per release | Test lead |
| Defects and change requests | GitHub issues and board | Both |
| Audit checklists and findings | Repository, `docs/sqa/audits` | The member who does not own the area |
| AI-use log | Repository, `docs/00-meta` | Both |

Table: SQA records

**Feedback:** a 15-minute quality review each week — gate status, open defects, risks — with actions recorded as issues.

# 12 Traceability matrix: objective / risk → metric → tool setting

| Objective / risk | Metric | Tool setting that enforces it |
|-------------------|-----------------|--------------------------------------------------------------------|
| QO1, RK7 | M1 | k6 threshold `p(95) < 2000` ms on the search scenario, run before each release (1,000 products, 20 users, 5 minutes) |
| QO2, RK2 | M2 | Property test with ≥ 200 generated orders in the unit-test job; semgrep rule against float money |
| QO3, RK1 | M3 | Concurrency test repeated 20 times in the integration job |
| QO4, RK3 | M4, M5 | Password-storage test; generated test that calls every admin route as guest and customer |
| QO4, RK4 | M6 | gitleaks and pip-audit fail on any finding; `npm audit --audit-level=high`; Trivy `--severity HIGH,CRITICAL` |
| QO5, RK8 | M7, M8 | axe check and viewport check in the Playwright job |
| QO6, RK9 | M9, M10, M11 | pytest `--cov-fail-under=80` and Vitest threshold 80; SonarQube quality gate (§10); `trace_check` fails if a requirement has no test |
| QO7, RK5, RK6, RK10 | M12, M13 | Branch protection: one approving review, required checks green, no bypass; release checklist: no open S1/S2 |

Table: Traceability from objectives and risks to tool settings

# Appendix A — Templates

| Defect report (issue form) | Change request (issue form) | Audit checklist (each item: yes / no / evidence) | Weekly quality report |
|------------------------------|------------------------------|----------------------------------------|------------------------------|
| Title; steps to reproduce; expected vs actual result; requirement ID; severity S1–S4; priority P1–P3; environment; screenshot or log | Title; reason; requirements affected; impact on design, tests and plan; decision of the change control board | `main` protected? · every PR reviewed by the other member? · Conventional Commits used? · tags and changelog up to date? · gate green on `main`? · AI use logged? · gate and profile on the server match the files in the repo? · `trace_check` green? | Gate status; coverage, rating, duplication; open defects by severity; risks that changed; actions with owner |

Table: Templates

# Appendix B — AI-use log

We used an AI assistant (Claude) to help prepare this plan, as the course allows. Every prompt is recorded in the course template;
*pending* means our decision had not yet been recorded when this version was built.

<!-- gen:ailog sqa -->
