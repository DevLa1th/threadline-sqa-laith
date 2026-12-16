# Stage prompts — paste one at a time into Claude Code

Stage 0–1 is in `CLAUDE_CODE_PROMPT.md`. These cover everything after it. Each prompt is self-contained: `CLAUDE.md`, `brief/PROJECT_SPEC.md`
and `docs/HUMAN_TODO.md` carry the state, so **a fresh Claude Code session per stage is fine (and cleaner)**.

## Recommended run order (not the numeric order)

| # | Prompt | Target date | Why here |
|---|---|---|---|
| 1 | Stage 0–1 (`CLAUDE_CODE_PROMPT.md`) | **12 Nov** | SAD Doc 01 |
| 2 | **S2** SQA plan v1 + walking skeleton | **24 Nov** | SQA Phase 1 |
| 3 | **S3** SAD Doc 02 | **02 Dec** | SAD Phase 2; freezes the architecture |
| 4 | **S4a** Foundations + the two web components | from ~26 Nov | start once the architecture decisions are accepted |
| 5 | **S6a** Toolchain live (needs Docker) | right after S4a | SQA marks *data over time* — the earlier CI/Sonar run, the more real history you have |
| 6 | **S4b → S4c → S4d** The 6 functions (FR1–FR8) | Dec | S4b records the PDCA-1 *baseline before* optimising |
| 7 | **S5** SAD Doc 03 | **20 Dec** | needs the code to exist |
| 8 | **S6b** Test/audit/PDCA data | weeks 7–9 of SQA | real before/after |
| 9 | **S6c** Reports, SQA plan v2, demo prep | SQA Phase 2 date (OPEN) | |

Utility prompts **U1–U4** are at the bottom (resume a session, apply review feedback, pre-submission sweep, practise a hands-on task).

**Before you start any stage:** commit or stash your work; make sure the group has read and edited the previous stage's output; answer anything left in `docs/HUMAN_TODO.md`.
Lines marked `AUTHORIZATION` give Claude Code permission for one outward-facing action — delete the line if you don't want that.

---

## S2 — SQA plan v1 + walking skeleton  (due 24 Nov)

```text
Stage 2. Read CLAUDE.md, brief/PROJECT_SPEC.md (§2, §7, §8, §9, §11, §13), docs/HUMAN_TODO.md and the SQA Phase 1 + Phase 2 PDFs in brief/sources/.
Ask who is driving (PROJECT.yaml current_driver). Run `git status`. Precondition: Document 01 exists and the group's review changes are applied; if docs/sad/01-analysis.md has unresolved
`Group review: ☐` items, tell me and continue only with the parts that do not depend on them.

GOAL: (A) the SQA plan v1 — Analyse and Design, 12 marks, due 24 Nov — and (B) a minimal repo skeleton that proves the plan is implementable. A is the deliverable; B must not delay A.

PART A — docs/sqa/01-sqa-plan-v1.md, the professor's 12 sections in order (spec §11), IEEE 730-adapted, written in the group's voice:
 1 Purpose, scope, references (IEEE 730 adapted, SCM, ISO/IEC 25010:2023, GQM, the course briefs; never claim full compliance).
 2 Analysis: system context, stakeholders, computing environment. Reuse Doc 01 §2 (do not copy-paste; summarise and cross-reference FR/NFR IDs). Include the toolchain environment (GitHub, Actions, Docker, SonarQube) and the host constraints.
 3 Analysis: quality requirements and objectives. Objectives QO1… derived from the NFRs, each with an ISO/IEC 25010:2023 characteristic and a GQM table (Goal → Questions → Metrics M1… with target, data source, collection frequency, owner role).
 4 Analysis: quality risk analysis. Refine RK1–RK12 (spec §9) into a risk register: description, cause, probability (1–5) × impact (1–5) = exposure, mitigation, contingency, owner role, linked QO/M/tool. Add risks you find from Doc 01.
 5 Design: organisation, roles and responsibilities. Roles (SQA lead, configuration manager, test lead, tooling/DevOps owner, developers, documentation owner), RACI, reviewer independence, rotation so every member touches every tool. Member names come only from PROJECT.yaml.
 6 Design: SCM plan. Configuration items, repo structure, branching, naming, Conventional Commits, baselines and SemVer tags, changelog, change-control flow (change request → CCB decision → branch → PR → review → required checks → merge), access control, backup, SCM audit criteria.
 7 Design: evaluations, reviews, audits and test strategy. Test levels, techniques (equivalence partitioning, boundary values, decision tables, state-transition, property-based), entry/exit criteria per level, review types (PR review checklist, requirements inspection, design review), audit plan with the schedule for weeks 7–9, how test IDs link to FR/NFR IDs.
 8 Design: standards, practices and conventions. Coding standards, naming, definition of ready/done, documentation standards, the **Sonar exclusion policy for vendored code** (justified, spec §9), AI-use policy (log, PR disclosure, human review), responsible-AI rules from the SQA brief.
 9 Design: defect reporting, tracking and corrective action. Defect template, severity S1–S4 × priority P1–P3 with response targets, **lifecycle state diagram** (PlantUML), board design, root-cause procedure (5 whys / fishbone) and corrective-action tracking, defect metrics (density, escape rate, time-to-fix).
10 Design: quality toolchain. CI pipeline diagram (jobs, order, which are required), Compose/deployment diagram, quality gate table with thresholds and rationale, quality profile, the SonarQube Community design from spec §9 (persistent instance + ephemeral CI instance, why, the Community-Build limitation — VERIFY it against current SonarSource docs and cite the page), secrets handling, free-tools justification, fallback (SonarCloud) and the trigger for using it.
11 SQA documents, records and feedback to the team. Record list (what, where, who, retention), weekly quality report format, retrospective cadence.
12 Traceability matrix: objective / risk → metric → tool setting. Generate it from docs/traceability/trace.yml (do not hand-type it); every QO and RK appears; every metric has a concrete tool setting (Sonar condition, CI job, k6 threshold, scan).
 Appendices: templates as files in docs/sqa/templates/ (defect report, change request, audit checklist, quality report) and also embedded; AI-use log in the SQA template format (`ailog.py export --course sqa`).
 Add a short "Innovation and trend" subsection to §10: the traceability gate, requirements linter, gate/profile-as-code, auto-generated quality report, and the DevSecOps shift-left trend we will adopt.

PART B — walking skeleton (work on feature branches, Conventional Commits; commit, do not push):
 - backend/: uv-managed Python 3.12 project, FastAPI app with /health and /api/v1 router stub, settings from env, pytest with at least one real test carrying @pytest.mark.req, ruff + mypy config, import-linter contract skeleton for the layers in spec §7.
 - frontend/: Vite + React + TypeScript strict + Tailwind v4 + `npx shadcn@latest init` (components land in src/components/ui), ESLint/Prettier, Vitest with one real test, placeholder Home. Do NOT add the two web components yet (that is S4a).
 - compose.yaml (db, api, web; profile `quality` with sonarqube + sonar-db), .env.example, pinned image tags (look them up; never `latest`). If Docker is not installed, write the files but record them as NOT YET RUN in docs/HUMAN_TODO.md — never claim they work.
 - .github/: workflows/ci.yml (lint, backend-test, frontend-test, traceability, docs real; e2e/sonar/security/perf as clearly-labelled stubs), ISSUE_TEMPLATE forms (defect, change request, feature), PULL_REQUEST_TEMPLATE.md (linked issue, FR/NFR IDs, tests, AI assistance + LOG-n, checklist), CODEOWNERS (placeholders), labels.yml (type:*, sev:S1–S4, prio:P1–P3, area:*, ai-assisted).
 - tools/req_lint.py and tools/trace_check.py complete (not stubs) and wired to `npm run lint:docs` / CI; README.md quick start + troubleshooting (incl. the SonarQube vm.max_map_count note).
 - Root npm scripts for dev, test, lint, docs, up, down. Verify each one you can actually run here, and show the output.

PROCESS: write the plan in one pass yourself; then spawn a fresh reviewer subagent (give it the SQA Phase 1 PDF, the plan, and Doc 01 — not your reasoning) to check outline fidelity, IEEE 730/GQM correctness, internal consistency (every QO has metrics, every metric has a tool setting, every risk has an owner), and consistency with Doc 01 IDs. Fix its findings; keep them for the critique appendix. Log all AI work. Write docs/defense/02-sqa-plan-v1-qa.md (20–30 questions with model answers).

EXIT CRITERIA (show evidence): 12 sections + 4 templates present · §12 generated from trace.yml and complete · `npm run lint:docs` and `npm test` pass for what exists · skeleton backend and frontend test suites pass · CI YAML parses (state clearly if you could not run it) · DOCX exported · reviewer findings fixed · AI log updated.
Also add to docs/HUMAN_TODO.md: create the GitHub repo (public or Education-private), invite teammates, protect `main`, push — required before S4a.
Stop at Checkpoint 2 with the standard report (Done · Verified · Not done/assumptions · What the humans must do · Questions · Next stage proposal).
```

---

## S3 — SAD Document 02: Design  (due 02 Dec)

```text
Stage 3. Read CLAUDE.md, brief/PROJECT_SPEC.md (§3, §4, §7, §8, §10, §11, §13), docs/HUMAN_TODO.md, brief/sources/SAD_Phase2_Brief.pdf, and the current docs/sad/01-analysis.md + docs/traceability/trace.yml.
Ask who is driving. Run `git status`.

GOAL: docs/sad/02-design.md — the professor's 8 sections in order (spec §11), ISO/IEC/IEEE 42010 + IEEE 1016 as teaching references. This document fixes the architecture the code will follow, so it must be precise.

 1 Introduction: purpose, scope, references to Document 01 (cite FR/NFR IDs, never re-write them).
 2 Stakeholders and concerns: SH1… (customers, guests, admin/shop staff, shop owner, developers/maintainers = the students, course assessors, ops/hosting, payment provider (mock), data-protection obligations). CN1… for each concern, **linked to NFR IDs**. Table: stakeholder → concerns → NFRs → viewpoint → view that addresses it. No concern without a view; no view without a concern.
 3 Viewpoints: the IEEE 1016 viewpoints used in this document (Context, Information, Composition, Dependency, Interaction, State dynamics, Interface) with the concerns each addresses and the model kinds used; list the Doc 03 viewpoints (Logical/structure, Algorithm, Patterns use, Resource) as "planned".
 4 Architecture view: style statement (client–server, layered modular monolith behind a versioned REST API, ports-and-adapters for external concerns — spec §7); **component diagram** with CMP IDs and provided/required interfaces; **package diagram** with the allowed dependency directions; **deployment diagram** (Compose services, browser, Sonar profile); a responsibility table per component (what it owns, what it must not do, FR/NFR IDs); dependency rules written so they can become an import-linter contract; the four design patterns' places (spec §7).
 5 Interaction view: ≥ 6 sequence diagrams — register/login (token issue/refresh), search & filter (cache hit and miss), add to cart, **checkout & pay** (facade, one DB transaction, row locks, simulated gateway approve and decline), cancel order (stock restore, refund mark), admin order status transition (state rules). Use alt/opt/loop fragments correctly, name participants by CMP ID, state the UC and FR IDs realised.
 6 State dynamics view: ≥ 2 state diagrams — order lifecycle (BR6 exactly), cart lifecycle (empty/active/checked-out); each with events, guards and effects. (The defect lifecycle already lives in the SQA plan — reference it.)
 7 User interface behaviour: screen inventory S1… (Home, search results, product page, login, register, cart, checkout, confirmation, my orders, order detail, admin products list/edit, admin orders, 404/error). For every screen: purpose, actors, main elements, user actions, outcome and **where it leads**, empty/loading/error states, FR IDs. A **PlantUML Salt wireframe per screen** and one navigation/screen-flow diagram. Home must describe the parallax hero and the clothing rail (spec §10) including the reduced-motion alternative.
 8 Architecture decisions: AD1… each with context, linked concerns/NFRs, options considered (≥ 2 real alternatives, rejected with reasons), decision, consequences. Also write each as docs/adr/ADR-00n-*.md (status Accepted). Cover at least: architectural style (vs microservices, serverless/BaaS, server-rendered monolith, event-driven), SPA + REST + generated client, PostgreSQL (vs SQLite/NoSQL), cache-aside in-process (vs Redis), auth tokens, mock payment behind a port, checkout in one transaction (vs saga), Vite SPA (vs Next.js), monorepo, SonarQube approach (spec §9), vendored-component policy.
 Appendices: AI log (SAD template), validation table (each diagram checked against FR/NFR/UC IDs and against Doc 01), diagram critiques (real — from the reviewer pass), diagram source code.

RULES: if writing Doc 02 shows a defect in Doc 01, do NOT silently edit it: open it as a change (a note in docs/HUMAN_TODO.md and a changelog entry), fix Doc 01 as v1.1 with a change history, and update trace.yml in the same commit. Update trace.yml with components, interfaces and the FR→UC→CMP links as you go. Names used in diagrams must be the names the code will use.
PROCESS: write the text yourself in one pass; author diagrams in parallel with subagents (one per diagram family) once component names and IDs are fixed; render everything; then a fresh reviewer subagent (briefs + document, not your reasoning) checks 42010/1016 fidelity, UML correctness (esp. sequence fragments, state guards, component interfaces), concern↔view completeness, and Doc 01 ↔ Doc 02 consistency. Fix and record findings. Log all AI work.
Write docs/defense/03-design-qa.md and a one-page docs/defense/discussion-1-cheatsheet.md (Discussion 1 is individual and covers analysis + design — every member must be able to explain every diagram).

EXIT CRITERIA (show evidence): all 8 sections · stakeholders↔concerns↔viewpoints↔NFRs table has no orphans (script it) · ≥ 6 sequence, ≥ 3 state diagrams, wireframes for every screen listed, navigation diagram, component + package + deployment diagrams, all rendered · ≥ 8 ADRs with rejected alternatives · trace.yml updated and `trace_check` still green · DOCX/PDF exported · reviewer findings fixed · AI log updated.
Mark `arch-freeze` in docs/adr/README.md once the human review accepts the ADRs; S4a starts after that. Stop at Checkpoint 3 with the standard report.
```

---

## S4a — Foundations + the two web components

```text
Stage 4a. Read CLAUDE.md, brief/PROJECT_SPEC.md (§3, §6, §7, §9, §10), docs/sad/02-design.md, the ADRs, docs/HUMAN_TODO.md and both brief/sources/web-prompt-*.md files.
Ask who is driving. Precondition: ADRs accepted (`arch-freeze`) and the GitHub remote exists with `gh auth status` OK. If not, stop and tell me what is missing.
AUTHORIZATION: you may push feature branches to `origin` and open pull requests with `gh` for this stage. Never push to `main`, never force-push, never merge a PR yourself.

GOAL: the application foundations and a Home page built from the two supplied web prompts, delivered as small PRs (issue → branch → PR → required checks), each with tests and an AI-log row.

1. Backend foundations: SQLAlchemy models for the domain in Doc 01 §7 / Doc 03-to-be (use Doc 02 names), Alembic baseline migration, repository interfaces + SQL implementations for catalogue first, Unit of Work, error format (RFC 9457 problem+json or equivalent), pagination convention, structured JSON logging with request IDs, /health and /ready, settings, CORS, security headers. Seed script: ≥ 30 products over Tops/Outerwear/Bottoms/Accessories, **categories T-shirts, Knitwear, Hoodies, Shirts, Jackets, Coats with ≥ 3 products each (the rail derives its drawing from the category, spec §10.2) and real colours**, variants (size × colour) with stock, 3 demo users (customer, admin, second customer) — credentials only in the seed/.env.example, clearly marked demo.
2. API contract: FastAPI OpenAPI → generated TypeScript client (openapi-typescript + openapi-fetch) as an npm script; CI fails if the generated client is stale.
3. Frontend shell: React Router layout (header with search box, cart badge, account menu; footer), theme tokens, shadcn components needed so far, TanStack Query provider, cart store skeleton, error boundary, 404.
4. **Parallax hero** exactly as spec §10.1: install `gsap` and **`lenis`** (not @studio-freight/lenis), write parallax.css, replace third-party CDN images (layer 1 = verified Unsplash photo via tools/verify_images.py, layers 2 and 4 = transparent SVG/PNG we draw), title = shop name as the page's single <h1>, lucide-react icon instead of the Osmo SVG, keep the Osmo credit, and **apply all seven listed fixes** (gsap.context + revert, ticker removal, single SmoothScrollProvider that survives StrictMode and stops for modals, reduced-motion path, a11y/h1, no-CLS/LCP hints, ScrollTrigger.refresh). Mount on Home only.
5. **Clothing rail** exactly as spec §10.2: component into src/components/ui/product-rail-gallery.tsx, remove demo brands and copy, built-in illustrations (no `image`), `tw-animate-css` installed, the `renderDetailAction` patch (record the diff in THIRD_PARTY_NOTICES.md), a `NewArrivalsRail` wrapper that maps API products → RailGarment, `autoplay={false}`, skeleton/empty/error states, hidden when < 3 garments, data-testids.
6. Images: Unsplash only after verification; local sized copies in frontend/public/images/ with CREDITS.md; SVG fallback; never a broken image.
7. Quality wiring: Sonar exclusions for vendored/generated code with the justification text from SQA plan §8; import-linter contract made real and enforced in CI; THIRD_PARTY_NOTICES.md complete (name, source, licence status, modifications; mark the Osmo licence "unverified — ask the user").
8. Tests: Vitest for the wrapper/mapper, hero render test with gsap/lenis mocked, Playwright (Chromium) for Home incl. a reduced-motion run, `@axe-core/playwright` on Home, a 360 px viewport check of the rail, a Lighthouse CI config with a home-page performance budget of LCP ≤ 2.5 s (informative — not one of the 8 NFRs; run it and report the real number, even if it fails — a failing number is data, not a problem to hide).

PROCESS: one issue per numbered item (labels per spec §9), each PR small, PR description filled from the template, `AI assistance: yes — LOG-n`, links to FR/NFR IDs, trace.yml updated. Verify visually: start the dev server, open the Home page in the browser tool, scroll the hero, drive the rail (hover, drag, open a garment, close, keyboard), test at 360 px and with reduced motion, and report what you actually saw. Reviewer subagent on the vendored-component diff (does the patch change behaviour for existing props?).

EXIT CRITERIA (evidence): Home renders hero + rail from seeded API data · all seven parallax fixes demonstrably in place (name each file/line) · no third-party CDN image URLs in the repo (grep) · tests + lint + type-check + import-linter green · axe 0 serious/critical on Home · real Lighthouse number reported · PRs open for human review (list them) · AI log updated.
Stop at Checkpoint 4a with the standard report.
```

---

## S6a — Toolchain live  (needs Docker Desktop and `gh`; run right after S4a)

```text
Stage 6a. Read CLAUDE.md, brief/PROJECT_SPEC.md (§2, §9, §13), docs/sqa/01-sqa-plan-v1.md (esp. §6, §9, §10), the SQA Phase 2 PDF, docs/HUMAN_TODO.md.
Ask who is driving. Precondition: `docker --version`, `docker compose version`, `gh auth status` all succeed. If not, stop and tell me exactly what to install/run.
AUTHORIZATION: you may push feature branches, open PRs, create labels and the Projects board with `gh`, create tags on `main` only after a human-merged PR, and delete only the throw-away branches you created yourself. Never push to `main`, never force-push, never put a token in any file or message.

GOAL: make the SQA plan's rules enforced automatically on every change, and prove it with real runs. This stage produces the evidence for SQA Phase 2 "Implement".

1. Compose from a clean clone: `docker compose up --build` (db, api, web) works; healthchecks green; `npm run smoke:clean` (clone to a temp dir, copy .env.example, bring the stack up, hit /health, load Home, tear down) passes. Measure and record the time to ready (DC4).
2. SonarQube (profile `quality`): bootstrap script, idempotent, no default password left, token in a git-ignored file. **Quality profile and quality gate defined as files in quality/** and applied via the Web API. Verify the Community Build's PR/branch limitation against the current docs (record the page). Implement the persistent instance (local) and the **ephemeral CI instance**; sonar.exclusions per the vendored-code policy; run the first scan, save its measures to quality/history/<date>-<sha>.json (real numbers).
3. CI complete: jobs lint, backend-test (Postgres service), frontend-test, e2e, sonar (gate must wait and fail the job), security (gitleaks, pip-audit, npm audit, Trivy fs+image, SBOM artifact), traceability, docs, docker-build; `perf` (k6) nightly/on demand. Cache dependencies; keep total PR time reasonable and report it. Required checks listed for branch protection (the humans enable it — give exact steps).
4. GitHub board and labels: create from labels.yml; Projects board "Defects & Changes" with the six columns from SQA plan §9 (if `gh project` needs a scope refresh, tell me the command to run). Issue forms working (open one test issue of each type, then close them with a note — label them `type:process-test` so they are excluded from defect metrics).
5. First release: CHANGELOG.md, tag `v0.1.0` proposal (humans merge; you tag only after merge). Evidence for the SQA formative checkpoint "first green pipeline and quality gate" (not to be confused with features F1–F9): link or log excerpt of the first green run and gate result.
6. Deviation log: every difference between what the SQA plan v1 says and what you actually built goes into docs/sqa/deviations.md (date, plan section, what changed, why, impact) — this feeds SQA plan v2's change history. Do not edit plan v1 itself.

PROCESS: small PRs per item; reviewer subagent on the workflow files (secrets exposure, `pull_request_target` misuse, pinned action versions/SHAs, permissions: least privilege). Log AI work.
EXIT CRITERIA (evidence): clean-clone smoke test output · Sonar dashboard URL on localhost + saved measures JSON · CI run results for a real PR (green) and, on a throw-away branch, one run that **really fails the gate** (then delete the branch) · gitleaks run clean · list of what the humans must enable (branch protection, Actions permissions, secrets) with steps · deviation log started. Stop at Checkpoint 6a with the standard report.
```

---

## S4b — F1 Accounts, F2 Find products, F3 Cart + the PDCA-1 baseline

```text
Stage 4b. Read CLAUDE.md, brief/PROJECT_SPEC.md (§3, §7, §8, §9), docs/requirements/requirements.yml (FR1–FR4, BR1–BR4, NFR1, NFR4–NFR6), docs/sad/02-design.md (sequence diagrams for login, search, cart), docs/traceability/trace.yml, docs/HUMAN_TODO.md.
Ask who is driving. Precondition: S4a merged. AUTHORIZATION as in S4a (feature branches + PRs only).

GOAL: FR1–FR4 as vertical slices (API + UI + tests), one issue and PR per FR. Scope is fixed by the group at 6 functions / 8 FRs — do not add features.

- FR1 register / FR2 log in: password rule (≥ 10 characters), unique email (case-insensitive), roles Customer/Admin, short-lived access token + refresh token in an HttpOnly SameSite cookie, salted memory-hard hashing (NFR4), deny-by-default authorisation dependency, and an auto-generated test proving every back-office route refuses guests and customers (NFR5). Passwords and tokens never logged (test it).
- FR3 find products — **in two measured steps, because the SQA process-improvement report needs a real before/after:**
  1. Implement search + filters (category, size, colour, maximum price) + product page with stock status the straightforward correct way (no special index, no cache). Write quality/k6/search.js with the NFR1 threshold (p95 ≤ 2 s, 20 users, 1,000 products). Seed 1,000 products with a script. Run k6, **save raw output and summary to quality/history/pdca1-baseline-<date>.json**, commit it on its own PR "PDCA-1 baseline". Report the real p95.
  2. Only then add the planned tactics: DB indexes (Alembic), pagination limits, `CachedProductRepository` (Decorator, cache-aside, invalidated on admin writes). Re-run the same script, save pdca1-after-<date>.json, report the real change. If the target is still missed, say so and iterate — never change the target or the script to pass.
- FR4 cart: add / change / remove lines, 1–10 units, never above stock (BR3); cart only for logged-in customers (BR4).
- Frontend: register, login, search results with filters in the URL, product page, cart; empty/loading/error states; keyboard-operable; 360–1920 px.
- Tests: pytest with `@pytest.mark.req("FRn")`; boundary values (quantity 0/1/10/11, stock 0/1/3); Vitest; Playwright flow register → login → search → product → cart on Chromium; axe on the new pages (NFR6).

EXIT CRITERIA (evidence): FR1–FR4 each have a passing test (`trace_check` output) · gate green · baseline and after k6 files committed with real numbers · NFR5 route test passes · axe clean on new pages · AI log updated · PR list. Stop at Checkpoint 4b with the standard report.
```

---

## S4c — F4 Checkout and demo payment, F5 Order tracking and cancellation

```text
Stage 4c. Read CLAUDE.md, brief/PROJECT_SPEC.md (§3, §7, §8), docs/requirements/requirements.yml (FR5, FR6, BR1–BR7, NFR2, NFR3), docs/sad/02-design.md (checkout and cancel sequences, order state diagram), trace.yml, docs/HUMAN_TODO.md.
Ask who is driving. Precondition: S4b merged. AUTHORIZATION as in S4a.

GOAL: FR5 and FR6 with the design patterns from spec §7 genuinely in the code and named as in Doc 02.

- Money: integer cents everywhere; one pure pricing module (subtotal → shipping → tax → total, BR2) used by cart, checkout and tests. Property-based tests (Hypothesis) against an independent reference calculation, ≥ 200 generated orders (NFR2); boundary tests at subtotal 74.99 / 75.00.
- Checkout (FR5): `CheckoutFacade` → stock check → `PaymentGateway` port with `SimulatedPaymentGateway` (Strategy/Adapter; outcomes approve / decline; **no card fields anywhere**; UI says "Demo payment — nothing is charged") → on approval, **one DB transaction with row locks** creates the PAID order with line and address snapshots, decreases stock and empties the cart (BR5). Decline or missing stock → nothing changes, reason shown.
- **Concurrency test (NFR3):** 10 parallel checkouts of the last unit → exactly one order, stock 0, never negative; repeat 20 times against real Postgres; report flakiness honestly.
- Orders (FR6): status history (StatusChange entries with time), State pattern for the lifecycle (BR6; illegal transitions raise a domain error), customer cancel while PAID/PACKED → CANCELLED, stock restored, payment marked refunded; customers only ever see their own orders.
- Frontend: checkout page (address, totals, demo payment), confirmation with order number, "My orders" list and detail with status history and cancel (with confirmation). Playwright: full purchase and cancel on Chromium, Firefox and WebKit; axe on cart and checkout.
- Update trace.yml; record any design deviation in docs/sad/deviations.md.

EXIT CRITERIA (evidence): FR5–FR6 traced to passing tests · concurrency test output (20 runs) · state-transition test table (every legal and illegal transition) · property-test statistics · e2e on three engines · real coverage figure for the new code · gate green · AI log updated. Stop at Checkpoint 4c with the standard report.
```

---

## S4d — F6 Shop administration + hardening

```text
Stage 4d. Read CLAUDE.md, brief/PROJECT_SPEC.md (§3, §8, §9), docs/requirements/requirements.yml (FR7, FR8, NFR1–NFR8), docs/sad/02-design.md, trace.yml, docs/HUMAN_TODO.md. Ask who is driving. Precondition: S4c merged. AUTHORIZATION as in S4a.

GOAL: finish the last function and harden the product against all eight NFRs.

- FR7: admin product list; create / edit / deactivate products with category, price, images (URLs) and size–colour variants; set stock per variant (never below 0). Deactivated products disappear from search immediately (cache invalidation).
- FR8: admin order list; status change only PAID → PACKED → SHIPPED → DELIVERED (BR6); illegal changes refused; the change appears in the customer's status history.
- Hardening, each measured and recorded in quality/history/: NFR1 (k6 after-state), NFR2 (property tests), NFR3 (concurrency), NFR4 (hash inspection + DB check), NFR5 (route test), NFR6 (axe on 5 pages), NFR7 (Playwright at 360/768/1280/1920 on three engines + one manual iPhone Safari pass — the humans do the manual pass), NFR8 (coverage ≥ 80 %, vendored code excluded only).
- Make `trace_check` strict: every FR has its use case, component, operation and a passing test; every NFR has tactic + metric + verification. Close gaps by adding tests, never by deleting the check.

EXIT CRITERIA (evidence): all 6 functions demonstrable end to end (write the demo script) · every NFR has a recorded measurement or an explicit `NOT YET MEASURED` with the reason · strict `trace_check` green · gate green on main · open issues listed. Stop at Checkpoint 4d with the standard report.
```

---

## S5 — SAD Document 03: Detailed design  (due 20 Dec)

```text
Stage 5. Read CLAUDE.md, brief/PROJECT_SPEC.md (§7, §8, §11, §12), brief/sources/assignment-cards.md (note the cut-off line on "operation definitions … in the chosen …"), docs/sad/02-design.md, docs/sad/deviations.md (where the code diverged from the design), trace.yml, and the real code under backend/ and frontend/src. Every deviation must end up either fixed in the code or documented in Doc 03.
Ask who is driving **and how many members there are**; assign the design patterns (spec §7 default) and write the assignment into PROJECT.yaml. Precondition: S4d merged.

GOAL: docs/sad/03-detailed-design.md, describing the system **that actually exists**, plus one chapter per student for an individual design pattern.

 1 Detailed class diagrams (group): split by package for readability — domain, services, repositories/infrastructure, API schemas, frontend feature modules (key types only). Attributes with types, operations with typed signatures, visibility (+ − #), relationships with multiplicities, stereotypes for ports/adapters. Generate a first draft from the code (pyreverse) and then correct it: the diagram must match the code and Doc 02 names. Run `tools/doc_code_sync.py` (write it): it parses the Python AST and the diagrams/tables and reports classes or operations present in one but not the other; zero unexplained differences allowed.
 2 Operation definitions (group): for every public operation of the service/facade/repository/domain layers: class · name · inputs (name, type, constraints) · output · errors raised · pre/post-conditions · FR IDs. Use UML operation signatures unless I have told you the professor wants something else.
 3 Pseudocode (group): step-by-step logic for 3 key operations — `place_order` (CheckoutFacade, transaction, row locks, payment, rollback), `calculate_price`, `search_products` (cache-aside). Names and step order must match the Doc 02 sequence diagrams; note any deliberate difference and why.
 4 Design patterns (individual): one chapter per student — pattern name, intent, the real classes/files that implement it (paths), **class diagram of the pattern as instantiated in this system**, a sequence diagram where useful, why it fits (linked to concerns/NFRs), alternatives considered and consequences. Author line = the student placeholder from PROJECT.yaml; the student must edit and be able to defend it. Verify each pattern exists in the code (open the files, quote the lines) — a pattern that is only drawn is a defect.
 5 NFP design mapping: for every measurable NFR — tactic/decision, components, evidence (test or metric ID), measured result **from quality/history/ or `NOT YET MEASURED`**. Example row from the professor: search < 2 s → cached repository + indexed queries (use our real k6 numbers).
 6 IEEE 1016 coverage table (Logical/structure, Algorithm, Patterns use, Resource, plus the Doc 02 viewpoints).
 7 Traceability matrix: generated from trace.yml — FR → UC → component → classes → operations (and tests as an extra column). Zero blanks for MUST FRs; explain SHOULD gaps.
 Appendices: AI log (SAD template), validation table, diagram critiques (real, from a reviewer pass), diagram source.

PROCESS: write text yourself; diagram families in parallel via subagents after names are fixed; fresh reviewer subagent checks class-diagram↔code fidelity, pseudocode↔sequence consistency, pattern authenticity, NFP mapping honesty, matrix completeness. Log AI work. Write docs/defense/04-detailed-design-qa.md and **one defense sheet per student for their pattern** (questions an examiner would ask, with answers pointing at code lines), plus a combined Discussion-2 (live design defense) cheat sheet and a 10-minute group walkthrough script.
EXIT CRITERIA (evidence): doc_code_sync clean · every pattern verified in code · matrix generated with no MUST blanks · all diagrams render · DOCX/PDF · reviewer findings fixed · AI log updated. Stop at Checkpoint 5 with the standard report.
```

---

## S6b — Test, audit and improvement data  (SQA weeks 7–9; real data only)

```text
Stage 6b. Read CLAUDE.md, brief/PROJECT_SPEC.md (§9, §12), docs/sqa/01-sqa-plan-v1.md, docs/sqa/deviations.md, the SQA Phase 2 PDF, quality/history/, docs/HUMAN_TODO.md.
Ask who is driving. Precondition: S6a done, S4a–S4d merged. AUTHORIZATION: feature branches + PRs + issues via `gh` (no pushes to main, no merges).

GOAL: generate the *evidence* SQA Phase 2 is graded on — by operating the process, not by writing about it. Everything below must come from real runs and real repository activity. If a quantity is small or ugly, report it as it is.

1. Test execution against the strategy: run every level (unit, integration, contract, e2e on 3 engines, perf, a11y, security scans); store raw outputs (JUnit/coverage XML/k6 JSON/axe JSON/scan reports) under quality/history/<date>-<sha>/. `tools/quality_report.py` builds tables and charts (matplotlib) **only from those files**.
2. Defects and change requests through the lifecycle: file real issues for real findings (test failures, Sonar findings, review comments, a11y violations) using the issue forms; triage with severity/priority; fix through PRs; verify; close; record time-in-state. Do not invent defects. If the humans want practice material, create clearly-labelled `type:exercise` issues and exclude them from the metrics.
3. Audits per SQA plan §7: SCM audit (`tools/audit_scm.py` over git log and `gh api`: branch protection, Conventional-Commit compliance %, review coverage %, tag/changelog consistency, AI-trailer vs AI-log cross-check via `ailog.py verify`), CI audit (workflow vs plan), documentation/traceability audit, tool-configuration audit. Fill the checklist templates with actual findings, severity, owner, corrective action, due date; open issues for the actions; close them with evidence.
4. PDCA cycles: **PDCA-1 search performance** — baseline and after already stored by S4b; write the cycle (Plan, Do, Check with the numbers, Act = threshold locked into CI). **PDCA-2 maintainability** — take the Sonar baseline now, pick the top causes, refactor, re-scan, compare. **PDCA-3 process** — compute process metrics from the first weeks (PR lead time, review turnaround, CI pass rate, flaky tests, defect escape rate), choose the weakest, change the process (e.g. required checklist, test quarantine policy), measure again after a defined window. State the window honestly; if the window is short, say the result is preliminary.
5. Trend adopted: DevSecOps shift-left — evidence of secret scanning, dependency/container scanning, SBOM in CI, what they caught (or that they caught nothing), and what changed because of them.
6. Weekly quality feedback to the team: generate the weekly report from stored data (docs/sqa/weekly/YYYY-WW.md) and a retrospective stub for the humans to complete.
7. Dashboard screenshots: Claude Code cannot take them honestly for the humans — add the exact capture list to docs/HUMAN_TODO.md (Sonar overview, gate status, issues, trend per metric, GitHub board, Actions run, coverage). Generate charts from stored measurements as the "trend charts".

PROCESS: reviewer subagent verifies that every number in generated reports traces to a stored file (spot-check 10) and that nothing is extrapolated. Log AI work.
EXIT CRITERIA (evidence): quality/history populated with dated raw outputs · audit checklists filled · ≥ 3 PDCA write-ups with before/after tables · weekly reports · HUMAN_TODO capture list · `ailog.py verify` output. Stop at Checkpoint 6b with the standard report.
```

---

## S6c — Reports, SQA plan v2, demo prep  (SQA Phase 2 submission)

```text
Stage 6c. Read CLAUDE.md, brief/PROJECT_SPEC.md (§2, §9, §12), brief/sources/SQA_Phase2_Implement_Test.pdf, docs/sqa/*, quality/history/, docs/00-meta/ai-log.csv, docs/HUMAN_TODO.md.
Ask who is driving. Ask me for: the professor's Phase 1 feedback (paste or file path), the Phase 2 due date, and the published hands-on task bank. If any is missing, build everything else and leave a marked placeholder — never invent feedback or tasks.
Precondition: S6b done. AUTHORIZATION: branches + PRs only; tags only after a human-merged PR.

GOAL: the five SQA Phase 2 deliverables plus demo-day readiness.

1. Configured repository: README with the full quick start, `npm run smoke:clean` passing, release proposal **v1.0.0** (CHANGELOG updated; humans merge, then you tag).
2. **SQA plan v2** (docs/sqa/02-sqa-plan-v2.md): same 12 sections, updated to what is true, with a **change history** table (version, date, section, change, reason, source — Phase 1 feedback item or deviation ID from docs/sqa/deviations.md). Include a "Response to Phase 1 feedback" section, one row per feedback point, with where/how it was addressed.
3. **Test, audit and quality report** (docs/sqa/test-audit-quality-report.md): test results vs the strategy; audit checklists, findings, corrective actions and their closure; metrics vs each quality objective (met / not met / not measured) with the stored-file reference and the trend charts; honest analysis of what the data says about the product and the process.
4. **Process-improvement report** (docs/sqa/process-improvement-report.md): the PDCA cycles with before/after tables, the trend adopted, the innovations (traceability gate, requirements linter, gate/profile as code, auto-generated report) each with evidence of what it caught.
5. **AI-use log + contribution statement:** run `ailog.py verify` (AI trailers/PR disclosures vs log rows; missing rows listed and fixed); export the SQA-template table. Generate per-member contribution statistics (commits, PRs, reviews, issues) with a script from git/`gh`; write docs/00-meta/contribution-statement.md as a **draft with the numbers and an empty "in my own words" block per member** — the humans write the statement.
6. **Demo-day prerequisites** (SQA brief): branch `demo/failing-quality-gate` with a PR that genuinely fails the gate (e.g. uncovered new code + a duplicated block) and a note on what the gate shows — open it, never merge it; a real open SonarQube issue to triage (pick a genuine finding on main; document how to triage it in the runbook); `npm run smoke:clean` from a fresh clone, run twice, results recorded.
7. **Hands-on runbook** (docs/defense/hands-on-runbook.md): step-by-step, copy-paste-ready tasks per tool — GitHub (issue from template, branch protection settings, PR with required checks, revert a merge, resolve a conflict, release/tag), Docker (up/down/logs/exec/ps/rebuild/volumes/networks, env, healthchecks, why it fails and how to read it), SonarQube (project, quality profile change, quality gate condition change, triage an issue, token), CI (read a failing job, add a job/step, secrets, caching). Add each task from the published task bank if I provided it. Then a 20-question oral Q&A per tool and a **practice schedule** for the SQA week-9 practice run, with a timer-based drill list.
8. Defense notes: docs/defense/05-sqa-phase2-qa.md and a group-demo script (10 minutes, who shows what, fallback if the network or Docker fails).

PROCESS: fresh reviewer subagent checks the five deliverables against the Phase 2 PDF line by line and against stored data (every figure traceable). Log AI work.
EXIT CRITERIA (evidence): five deliverables present · every metric/figure traceable to a file · change history complete · `ailog.py verify` clean · demo branch/PR/issue/smoke test ready · runbook complete · HUMAN_TODO shows exactly what the group must still do (screenshots, own-words statement, practice runs). Stop at Checkpoint 6c with the standard report.
```

---

## Utility prompts

### U1 — Resume / start a session
```text
Read CLAUDE.md, brief/PROJECT_SPEC.md §13 and docs/HUMAN_TODO.md. Run `git status` and `git log --oneline -15`. Tell me, in ≤ 10 lines: which stage we are in, what is merged, what is open (branches/PRs/issues), what is blocked on a human, and your proposal for this session. Ask who is driving, then wait.
```

### U2 — Apply the group's review feedback to a document
```text
The group reviewed <path to document>. Feedback is in <file or pasted below>. For each item: decide keep / change / reject with a one-line reason, apply the change, and update every dependent artefact (trace.yml, diagrams, other documents, code if the document describes it). Do not silently rewrite sections the group edited in its own words — preserve their wording and only fix factual or consistency problems, listing each. Bump the document version and add a change-history row. Re-run req_lint, trace_check, the diagram render and the build. Add AI-log rows. Report what changed and what you rejected and why.
```

### U3 — Pre-submission sweep (run before every submission)
```text
Pre-submission sweep for <deliverable>. Check, with commands, not impressions: (1) outline matches the professor's PDF section by section; (2) every ID used in the document exists in trace.yml and vice versa; (3) every diagram renders, has an ID, caption and linked IDs, and its source is in the appendix; (4) the document describes what the repo really does (spot-check 10 claims against code/config/CI); (5) AI log has a row for every AI-assisted artefact and the appendix table matches `ailog.py export`; (6) no placeholders left except intentional `TODO(human)`; (7) no secrets, no personal data, no professor PDFs in git; (8) DOCX/PDF build from a clean checkout. Spawn a fresh reviewer subagent for (1) and (4). Output a pass/fail table and fix everything fixable.
```

### U4 — Practise a hands-on task (the individual demo)
```text
Hands-on drill. I am <member name or "a member">. Pick 3 tasks from docs/defense/hands-on-runbook.md, each from a different tool (GitHub, Docker, SonarQube, CI). Give me one at a time, tell me nothing about the solution, let me do it on this repo (in a throw-away branch/stack), then check my result with commands and tell me what I missed and how long it took. After three tasks give me a score per tool and the two tasks to repeat.
```
