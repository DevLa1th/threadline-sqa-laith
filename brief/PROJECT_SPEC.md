# PROJECT_SPEC — one clothing shop, two courses

Authoritative plan. `CLAUDE.md` holds the standing rules; this file holds the decisions and the detail.
Items marked **DECIDED** are settled. Items marked **VERIFY** must be checked against current docs before you rely on
them. Items marked **OPEN** need an answer from the user (collect them in `docs/HUMAN_TODO.md`).

Working name of the shop: **Threadline** (placeholder, lives only in `PROJECT.yaml` → `shop_name`; never hard-code it).

---

## 1. Mission

Build **one** system that satisfies **two** courses at the same time:

| Course | What it grades | What this project gives it |
|---|---|---|
| **SAD** — Software Architecture & Design (603405) | Three design documents (analysis → design → detailed design), two individual discussions | The shop's requirements, UML models, architecture, detailed design, and a real implementation that matches them |
| **SQA** — Software Quality Management & Process Improvement (603490), Dr. Kenza Meridji | SQA plan (IEEE 730 + SCM), a working GitHub / Docker / SonarQube / CI toolchain, tests, audits, reports, PDCA, live demo | The shop is the **system under test**; the repo *is* the SCM, CI and quality toolchain |

**The glue (this is what makes it one project and not two):** a single requirements-and-quality spine.

```
FR / NFR (SAD doc 01) ──► use cases ──► components ──► classes/operations (SAD doc 03)
        │                                                   │
        └── NFR ──► quality objective (GQM) ──► risk ──► metric ──► tool setting (Sonar gate, CI job, k6 threshold)
                                                   │
                                                   └──► test case ──► defect / change request (GitHub issues)
```

Every FR/NFR has exactly one ID that is used in SAD docs, SQA plan, test names, code comments where useful, PR
descriptions and `docs/traceability/trace.yml`. See §8.

---

## 2. Deliverable map and calendar

Today (when this spec was written): **2026-11-10**.

| # | Due | Deliverable | Course | Output path | Depends on |
|---|---|---|---|---|---|
| D1 | **12 Nov** | Document 01 — Analysis | SAD Ph1 | `docs/sad/01-analysis.md` → `.docx`/`.pdf` | — |
| D2 | **24 Nov** | SQA plan v1 (Analyse & Design, 12 marks) | SQA Ph1 | `docs/sqa/01-sqa-plan-v1.md` | D1 (reqs, NFRs, context) |
| D3 | **02 Dec** | Document 02 — Design | SAD Ph2 | `docs/sad/02-design.md` | D1 |
| — | ~3–9 Dec (OPEN) | Discussion 1 — individual, analysis + design | SAD | `docs/defense/` notes for D1 and D3 | D1, D3 |
| D4 | **20 Dec** | Document 03 — Detailed design (+ individual patterns) | SAD Ph3 | `docs/sad/03-detailed-design.md` | D3, code |
| D5 | **OPEN** (end of SQA week 9) | SQA Phase 2 package: configured repo + new release tag + changelog; **SQA plan v2** with change history; **test, audit and quality report**; **process-improvement report** (PDCA + trend, before/after data); completed **AI-use log** + **contribution statement** | SQA Ph2 (18 marks) | `docs/sqa/02-*.md`, repo | code, CI, real data |
| — | OPEN (week 10) | SAD Discussion 2 (live design defense); SQA group demo + individual hands-on | both | `docs/defense/` | everything |

**Demo-day prerequisites (SQA brief, §2):** (a) a **pull request that fails the quality gate**, (b) an **open SonarQube
issue to triage**, (c) a **Compose stack that starts from a clean machine**.
**Hands-on:** each student is given 3 tasks from 3 different tools (GitHub, Docker, SonarQube, CI). The task bank is
not in the PDF yet → OPEN. Prepare `docs/defense/hands-on-runbook.md` anyway (see §12).

Because D1 is due in two days, **do the minimum scaffolding and then D1**. Do not start with the app.

---

## 3. Product definition

**Scope decision (group, 2026-11-10): six functions, eight functional requirements.** The authoritative baseline is
`docs/requirements/requirements.yml` (FR1–FR8, NFR1–NFR8, BR1–BR8, DC1–DC8, UC1–UC8). This section summarises it; if the two
ever differ, the YAML file wins. Do not add features back without an explicit decision by the group.

### 3.1 Vision and scope
An online shop selling clothing. A visitor finds products by searching and filtering; a registered customer puts size–colour
variants in a cart, checks out with a **simulated** payment and follows or cancels the order; an admin maintains the catalogue and
stock and moves orders through their statuses.

**Actors:** Guest, Customer, Admin. **External system:** Payment Gateway (simulated).

**Out of scope:** real payments and card data; guest carts and guest checkout; wishlist, reviews, discount codes, e-mail
notifications, sales dashboard; returns; multiple currencies or languages; native apps; image upload.

### 3.2 Functions and requirements (6 functions, 8 FRs — all MUST)

| ID | Function | FRs | Use cases |
|---|---|---|---|
| F1 | Accounts | FR1 register, FR2 log in | UC1, UC2 |
| F2 | Find products | FR3 search, filter, product page with stock status | UC3 |
| F3 | Shopping cart | FR4 add / change / remove lines (1–10, ≤ stock) | UC4 |
| F4 | Checkout and demo payment | FR5 address, total (BR2), simulated payment, atomic order + stock (BR5) | UC5 |
| F5 | Order tracking and cancellation | FR6 status history, cancel while PAID or PACKED | UC6 |
| F6 | Shop administration | FR7 products and variant stock, FR8 order status PAID → PACKED → SHIPPED → DELIVERED | UC7, UC8 |

### 3.3 Business rules (single source — FRs and tests cite them as BR#)
BR1 money in whole cents (USD) · BR2 total = subtotal + shipping (5.00, free from 75.00) + tax (10 %, half-up) · BR3 variant =
size–colour with SKU and stock ≥ 0; cart line 1–10 and ≤ stock · BR4 guests only find/view; cart and orders need an account ·
BR5 order created only on approved payment, stock decreased in the same atomic step · BR6 PAID → PACKED → SHIPPED → DELIVERED by
admin; customer may cancel while PAID/PACKED (stock restored, payment refunded) · BR7 simulated gateway, outcomes approve/decline,
no card data · BR8 personal data = name, email, shipping addresses entered at checkout.

### 3.4 Domain model (Doc 01 Figure 3)
User, Category, Product, Variant, Cart, CartItem, Order, OrderLine (snapshot), StatusChange, Payment; enumerations Role,
OrderStatus; data types Money, ShippingAddress. The clothing rail on the home page (§10.2) derives its garment drawing from the
product's category (no extra domain attribute).

## 4. Non-functional properties — seeds

> **Superseded for Document 01** by NFR1–NFR8 in `docs/requirements/requirements.yml` (search time, total correctness,
> no oversell, password hashing, admin-only changes, accessibility, responsive layout, coverage). The seeds below remain as
> ideas for later quality objectives in the SQA plan.

Doc 01 must classify each NFR with an **ISO/IEC 25010:2023** characteristic. The 2023 edition has **nine** characteristics:
Functional suitability · Performance efficiency · Compatibility · **Interaction capability** (was "Usability") ·
Reliability · Security · Maintainability · **Flexibility** (was "Portability") · **Safety** (new).
Use the 2023 names. **VERIFY** the sub-characteristic names against the standard or ISO's public catalogue before
printing them; if you cannot verify, classify at characteristic level only and say so.
Include one line for **Safety**: assessed, no safety-critical function, with justification.

| Seed | Characteristic (2023) | Target (refine, keep measurable) | Measured by | Tactic / control |
|---|---|---|---|---|
| NFR-a | Performance efficiency — time behaviour | Search/filter API p95 ≤ 500 ms and results visible ≤ 2 s, catalogue of 5 000 products, 50 concurrent users (the professor's own example) | k6 thresholds in CI | DB indexes (btree + pg_trgm/tsvector), cache-aside layer, pagination |
| NFR-b | Performance efficiency — time behaviour | Home page LCP ≤ 2.5 s (mobile preset, throttled) | Lighthouse CI | image sizing/priority, lazy-load rail, perf budget for GSAP/Lenis chunk |
| NFR-c | Performance efficiency — capacity | 100 concurrent users on cart+checkout, error rate < 1 % | k6 | stateless API, connection pool |
| NFR-d | Functional suitability — correctness | Order totals exact to the cent in 100 % of test cases | unit + property tests (Hypothesis) | integer money, single pricing function |
| NFR-e | Functional suitability — completeness | 100 % of MUST FRs implemented and traced to a passing test | `trace_check` CI gate | traceability matrix as code |
| NFR-f | Reliability — fault tolerance / integrity | No oversell: 20 concurrent checkouts of the last unit → exactly 1 succeeds | concurrency test | row locks, transaction boundary |
| NFR-g | Reliability — recoverability | After `api` container crash, service healthy again ≤ 60 s; DB restore from backup ≤ 5 min | compose chaos test, restore script | restart policy, healthchecks, backup script |
| NFR-h | Security — confidentiality | Passwords never stored or logged in clear; Argon2id | unit test + log scan | hashing, log redaction |
| NFR-i | Security — authenticity / accountability | Every admin endpoint returns 403 for non-admins (100 % of routes) | auto-generated route-permission test | RBAC dependency, deny-by-default |
| NFR-j | Security — resistance | 0 critical/high findings in dependency, container and secret scans at release; Sonar security rating A | pip-audit, npm audit, Trivy, gitleaks, Sonar | shift-left scans in CI |
| NFR-k | Security — confidentiality | Login limited to 5 attempts / minute / IP | integration test | rate limiter |
| NFR-l | Interaction capability — inclusivity | 0 serious/critical axe violations on Home, Catalogue, Product, Cart, Checkout; `prefers-reduced-motion` honoured by hero and rail | axe + Playwright | semantic HTML, motion guard |
| NFR-m | Interaction capability — operability / user error protection | Checkout completes in ≤ 4 screens; every form field error is announced next to the field | Playwright step count + a11y test | multi-step checkout, inline validation |
| NFR-n | Interaction capability — responsive | 360 → 1920 px with no horizontal scroll on the 6 key pages | Playwright viewports | responsive layout |
| NFR-o | Compatibility — interoperability / co-existence | Works on current Chromium, Firefox, WebKit; API conforms to OpenAPI 3.1 and passes schema-based fuzzing | Playwright 3 engines, schemathesis | OpenAPI as contract |
| NFR-p | Maintainability — testability / analysability | Coverage ≥ 80 % (new + overall, vendored code excluded); cognitive complexity ≤ 15 per function; duplication ≤ 3 %; Sonar maintainability A | Sonar gate | layered design, DI |
| NFR-q | Maintainability — modifiability | Adding a payment provider touches 1 new module + 1 registry line | change-impact exercise recorded in SQA report | Strategy + factory |
| NFR-r | Flexibility — installability | Clean clone → `docker compose up` → shop usable ≤ 5 min (images cached) | scripted clean-machine test | Compose, `.env.example`, seed data |
| NFR-s | Flexibility — adaptability | Config (DB URL, tax, currency, payment adapter) via env only; no code change | config test | 12-factor config |

Refine, merge or split these into final **NFR1…NFRn** (Stage 1 result: 29, after splitting every two-"shall" or two-target statement). Every NFR must have a number, a characteristic and a
*measurable* target. Delete any seed you cannot measure honestly.

---

## 5. Design constraints (Doc 01 §5, IDs `DC1…`)
- **Technology:** Python backend (the SAD brief says the next stage uses Python), React + TypeScript + Tailwind CSS +
  shadcn/ui frontend (required by the supplied web prompts), PostgreSQL, Docker.
- **Platform:** browser-based; runs through Docker on Windows 11 / macOS / Linux.
- **Budget:** 0 — free tools and free plans only; no paid SaaS, no real payment provider.
- **Legal:** personal-data protection principles (minimisation, consent, deletion; treat GDPR-style principles as the
  baseline — jurisdiction OPEN); no card data ⇒ outside PCI scope by design; third-party assets/components used under
  their licences, cited in `THIRD_PARTY_NOTICES.md`; Unsplash License for photos.
- **Time:** D1 12 Nov, D2 24 Nov, D3 02 Dec, D4 20 Dec, D5 OPEN.
- **Process:** UML 2.5.1 notation; PlantUML preferred; every AI-assisted artefact logged; documents must be explainable by every member.
- **Team:** 3–4 students (OPEN: exact size; same group in both courses?).

---

## 6. Technology stack — DECIDED

| Layer | Choice | Why / notes |
|---|---|---|
| Backend | **Python 3.12**, FastAPI, Pydantic v2, SQLAlchemy 2 (sync), Alembic, psycopg 3, argon2-cffi, pydantic-settings, slowapi | Python per the SAD brief; typed; OpenAPI for free. **Pin 3.12 via `uv` and the Docker image — the host has Python 3.14; do not rely on it.** |
| DB | **PostgreSQL 16** | Real row locks (BR6), `pg_trgm`/tsvector for search. **No SQLite** — behaviour differs, tests would lie. |
| Frontend | **Vite + React + TypeScript (strict) + Tailwind CSS v4 + shadcn/ui**, React Router, TanStack Query, react-hook-form + zod, Zustand (cart), lucide-react, `tw-animate-css`, `gsap`, `lenis` | SPA + REST is the simplest honest fit for a separate API (ADR it). The rail component needs Tailwind v4 theme tokens (`--color-foreground`…) and `animate-in` utilities (`tw-animate-css`) |
| API contract | OpenAPI 3.1 from FastAPI → typed client via `openapi-typescript` + `openapi-fetch` | FE and BE cannot drift silently |
| Tests | pytest, pytest-cov, httpx, Hypothesis, schemathesis (backend) · Vitest, Testing Library, MSW (frontend) · Playwright + `@axe-core/playwright` (e2e, a11y) · k6 via Docker (performance) | |
| Static analysis | ruff (lint+format), mypy, **import-linter** (layer contracts = architecture conformance test), ESLint (typescript-eslint, jsx-a11y), Prettier, **SonarQube Community Build** | the layer rules of Doc 02 §4 become an executable contract |
| Security scans (the "current trend" — DevSecOps shift-left) | gitleaks, pip-audit, `npm audit`, Trivy (fs + image), SBOM (CycloneDX/Syft), CodeQL if enabled | all free |
| Infra | **Docker Compose** (`db`, `api`, `web` = nginx serving the build and proxying `/api`; profile `quality` adds `sonarqube`, `sonar-db`), **GitHub Actions** | pin image tags explicitly, never `latest`; healthchecks; named volumes |
| Task runner | Root `package.json` scripts (`npm run dev|test|lint|quality|docs|up|down`) | `make` is **not installed** on the host (Windows). CI is Linux — scripts must work in both. |
| Docs | Markdown → DOCX + PDF; PlantUML diagrams (`.puml` source + rendered PNG/SVG) | see §11 |

Dependency hygiene: commit lockfiles; before adding a package confirm it exists and is the intended one (AI tools
invent package names — typosquatting risk); record each runtime dependency's licence.

---

## 7. Architecture target (becomes Doc 02 — keep code and document identical)

**Style (DECIDED):** client–server. A **layered modular monolith** behind a versioned REST API (`/api/v1`), consumed by a
React SPA. Ports-and-adapters around anything external (payment, cache, clock) so the Strategy / Decorator /
Factory patterns below are real.
**Alternatives to evaluate and reject in Doc 02 §8 (each linked to concerns/NFRs):** microservices, serverless/BaaS,
server-rendered monolith (Django/Next.js full stack), event-driven/CQRS, headless SaaS commerce engine.

**Backend packages / components** (`backend/app/`):

| Component ID | Package | Responsibility |
|---|---|---|
| CMP-API | `api/` | routers, request/response schemas, auth dependencies, error mapping — no business logic |
| CMP-AUTH | `services/auth` | registration, login, token issue/refresh, RBAC |
| CMP-CATALOG | `services/catalog` | products, categories, variants, stock view |
| CMP-SEARCH | `services/search` | `SearchCriteria` → query, pagination, cached results |
| CMP-CART | `services/cart` | cart rules, merge, validation |
| CMP-CHECKOUT | `services/checkout` | **Facade** over pricing, stock check, payment, order creation |
| CMP-PRICING | `domain/pricing` | pure functions: subtotal, shipping, tax, total (BR1, BR2) |
| CMP-ORDER | `services/order` + `domain/order_state` | **State**-based lifecycle (BR8, BR9), cancellation |
| CMP-PAYMENT | `ports/payment` + `adapters/payment_mock` | **Strategy/Adapter** `PaymentGateway` |
| CMP-ADMIN | `services/admin` | F6 operations: catalogue, stock, order status (FR7, FR8) |
| CMP-REPO | `repositories/` | repository interfaces + SQLAlchemy implementations; `CachedProductRepository` (**Decorator**) |
| CMP-INFRA | `infra/` | settings, DB session/UoW, cache, security helpers, logging, health |

Frontend (`frontend/src/`): `pages/`, `features/<feature>/` (hooks, components), `components/ui/` (shadcn + the two vendored
components), `lib/api/` (generated client), `state/` (cart store), `styles/`.

**Design-pattern allocation (SAD Doc 03: one pattern per student; each must exist in the code).**
The group has two members (Laith Hindawi, Waleed AlQisani), so Document 03 needs **two** patterns, one each; they choose from the
list below (suggestion: Strategy and State, the two most visible in checkout and order handling):
1. **Strategy** — `PaymentGateway` implementations (simulated now, a real provider later) and shipping-fee rules.
2. **State** — `Order` lifecycle objects (allowed transitions per state).
3. **Decorator** (cache-aside proxy) — `CachedProductRepository` wrapping `SqlProductRepository` (serves NFR-a).
4. **Observer / domain events** — `OrderPaid`, `OrderStatusChanged` → status history entries and low-stock log.
Spares: **Facade** (`CheckoutFacade`), **Factory Method** (gateway selection from config), **Builder**
(`SearchCriteria`), **Adapter** (external payment API shape → port).

**Ties the professor's own example:** "search under 2 seconds → caching layer and indexed repository" is NFR-a, tactic =
pattern 3 + DB indexes.

**Repo layout (DECIDED):**
```
.
├─ CLAUDE.md  PROJECT.yaml  README.md  THIRD_PARTY_NOTICES.md  package.json  compose.yaml  .env.example  .gitignore  .gitattributes
├─ backend/        (FastAPI app, alembic, tests/)
├─ frontend/       (Vite app, tests/, e2e/)
├─ quality/        (sonar-project.properties, quality-gate.json, quality-profile.xml, sonar-bootstrap script, k6/, history/)
├─ tools/          (trace_check.py, req_lint.py, ailog.py [add|export|verify], build_docs.py, doc_code_sync.py, quality_report.py, audit_scm.py, verify_images.py)
├─ docs/
│  ├─ 00-meta/     (ai-log.csv, contribution-statement.md, glossary.md, preflight.md)
│  ├─ sad/         (01-analysis.md, 02-design.md, 03-detailed-design.md)
│  ├─ sqa/         (01-sqa-plan-v1.md, 02-sqa-plan-v2.md, test-audit-quality-report.md, process-improvement-report.md, templates/)
│  ├─ adr/         (ADR-001-….md)
│  ├─ diagrams/    (src/*.puml, out/*.png|svg)
│  ├─ traceability/(trace.yml, generated matrices)
│  ├─ defense/     (per-document Q&A study notes, hands-on-runbook.md)
│  └─ HUMAN_TODO.md
├─ brief/          (this spec + sources; PDFs are git-ignored)
└─ .github/        (workflows/, ISSUE_TEMPLATE/*.yml, PULL_REQUEST_TEMPLATE.md, CODEOWNERS, labels.yml)
```
`brief/sources/*.pdf` are the professor's materials: **git-ignore them** (the repo may be public).

---

## 8. Identifiers and the traceability spine

| Thing | ID | Notes |
|---|---|---|
| Feature | F1…F6 | §3.2 |
| Functional requirement | `FR1…` | brief mandates this format |
| Non-functional property | `NFR1…` | brief mandates this format |
| Design constraint | `DC1…` | |
| Use case | `UC1…` | |
| Business rule | `BR1…` | |
| Stakeholder / concern | `SH1…` / `CN1…` | ISO/IEC/IEEE 42010 |
| Architecture decision | `AD1…` ↔ `docs/adr/ADR-00n` | |
| Component | `CMP-<NAME>` | §7 |
| Quality objective / metric | `QO1…` / `M1…` | GQM (SQA plan §3) |
| Risk | `RK1…` | SQA plan §4 |
| Test case | `TC-<FR|NFR>-<nn>` | pytest/Playwright names carry it; backend tests also `@pytest.mark.req("FR12")` |
| Defect / change request | GitHub issue `#n` with label `type:defect` / `type:change` | |
| AI log row | `LOG-n` | PR descriptions cite it |

**`docs/traceability/trace.yml`** is the single machine-readable source. Per FR: `feature, priority, use_cases[], components[],
classes[], operations[], tests[]`. Per NFR: `characteristic, target, tactics[], components[], objective (QO), metric (M),
tool_setting, verification`. Per risk: `objective, metric, tool_setting, owner`. Generated views feed Doc 03's matrix and
SQA plan §12. **`tools/trace_check.py`** fails CI when a MUST FR has no use case / component / operation / test, when an
NFR has no tactic + metric + tool setting, or when an ID in a document is not in `trace.yml`. **`tools/req_lint.py`**
flags requirement text that is compound ("and/or"), vague ("fast", "easy", "user-friendly", "etc.") or lacks "shall".
Both run in CI. This is the project's **innovation** for SQA ("innovation is key").

---

## 9. SQA toolchain design (SQA plan §5–§12; designed in Stage 2, skeleton in Stage 2, fully implemented in Stages 4–6)

- **SCM:** GitHub repo; `main` protected; short-lived branches `feat/F4-cart-merge`, `fix/…`, `docs/…`, `chore/…`;
  Conventional Commits; squash-merge; SemVer tags `v0.x.y`; `CHANGELOG.md` (Keep a Changelog); every change = issue →
  branch → PR (template has: linked issue, FR/NFR IDs, tests, **AI assistance: yes/no + LOG-n**, checklist) → ≥ 1 human
  review → required checks → merge. `CODEOWNERS` maps areas to people. **Never fake history** (no back-dating, no invented contributors).
  Branch protection is free on **public** repos (private needs a paid plan or GitHub Education) — OPEN: ask.
- **Defect workflow:** issue forms `defect`, `change-request`, `feature`; labels `type:*`, `sev:S1–S4`, `prio:P1–P3`,
  `area:*`, `ai-assisted`; GitHub Projects board "Defects & Changes": New → Triaged → In progress → In review → Verified → Closed.
  Provide a **state diagram of the defect lifecycle** and a severity × priority table with response targets.
  `gh` is not installed — the user must install and `gh auth login` (never ask for tokens in chat).
- **CI (GitHub Actions)**, jobs: `lint` · `backend-test` (Postgres service) · `frontend-test` · `e2e` (compose + Playwright) ·
  `sonar` · `security` (gitleaks, pip-audit, npm audit, Trivy) · `perf` (k6, nightly + on-demand) · `traceability`
  (`req_lint`, `trace_check`) · `docs` (diagrams render, DOCX builds) · `docker-build`. Required for merge: everything except `perf`.
- **SonarQube (Community Build) — VERIFY against current docs:** branch and pull-request analysis are Developer-Edition
  features (SonarSource staff and forums say so; the unofficial `mc1arke` plugin exists but is fragile — do not use it).
  Design that works either way:
  1. **Compose profile `quality`** runs a persistent SonarQube + its own Postgres → dashboards, trends, the "open issue to
     triage", the live demo. `quality/sonar-bootstrap` is idempotent and creates project, **quality profile** and
     **quality gate from files in `quality/`** via the Web API ("gate as code"), changes the default admin password from env, writes a token to a git-ignored file.
  2. **CI** starts an **ephemeral** SonarQube service container per run, applies the same bootstrap, analyses the checked-out
     code as a throw-away project, and fails the job on `sonar.qualitygate.wait`. Same rules, same gate, no secrets in the repo.
  3. **Trend data:** each scan of `main` (milestones, audits) exports its measures to `quality/history/<date>-<sha>.json`
     (committed, small) so trend charts are reproducible from real numbers.
  If the ephemeral job proves too slow (> ~6 min) or flaky, the documented fallback is SonarCloud free tier on a public
  repo — record it as an ADR and a deviation in SQA plan v2.
  Pitfall: SonarQube needs `vm.max_map_count ≥ 262144`; check Docker Desktop/WSL2 and document the fix in README troubleshooting.
- **Quality gate defaults** (justify any change in the plan): coverage ≥ 80 %, duplicated lines ≤ 3 %, reliability / security /
  maintainability rating A, 100 % security hotspots reviewed, 0 blocker/critical issues.
  **Sonar exclusions policy:** `frontend/src/components/ui/**` (shadcn-generated and the two vendored components) and generated
  API client are excluded from coverage/duplication/issues, **documented as a deliberate, justified exclusion** in SQA §8/§10 and
  compensated by e2e + axe tests. Do not exclude our own code to pass the gate.
- **GQM seeds (SQA §3):** Goal *reliable checkout* → Q: are totals right? is stock consistent? → M: pricing test pass rate 100 %, oversell
  incidents 0. Goal *maintainable code* → coverage, complexity, duplication, Sonar ratings. Goal *fast search* → p95 latency.
  Goal *secure by default* → open vulnerabilities, secrets found, hotspots reviewed. Goal *effective process* → PR review coverage 100 %,
  CI pass rate, defect escape rate, PR lead time, time-to-fix broken `main`.
- **Risk seeds (SQA §4; probability × impact, mitigation, linked objective + metric + tool):**
  RK1 heavy animation (GSAP, Lenis, clothing rail) hurts performance/accessibility on mobile ·
  RK2 vendored third-party components: quality, licence, maintainability ·
  RK3 stock oversell under concurrency · RK4 mock payment mistaken for real / card data creeping in ·
  RK5 AI-generated defects and invented dependencies · RK6 schedule: four deadlines in six weeks ·
  RK7 a member cannot explain their work (marks are individual) · RK8 CI/SonarQube infra flakiness ·
  RK9 secrets in git · RK10 document ↔ code drift · RK11 external image links rot · RK12 a member's machine cannot run Docker.
- **Test strategy (SQA §7):** unit · integration (API + Postgres) · contract (schemathesis) · e2e (Playwright, 3 engines) ·
  performance (k6) · accessibility (axe) · security (scans; ZAP baseline optional). Techniques: equivalence partitions and
  boundary values (quantity 1–10, stock 0/1/n, free-shipping threshold 74.99/75.00), decision table (checkout outcomes), state-transition tests (order
  lifecycle), property tests (pricing). Entry/exit criteria per level. Test IDs per §8.
- **Audits (SQA §7, run in Stage 6 on real data):** SCM audit (branch protection, commit convention compliance, tags,
  review coverage — `tools/audit_scm.py` over `git log`/`gh api`), CI audit (config vs plan), documentation audit
  (traceability, versioning), tool audit. Checklists in `docs/sqa/templates/`.
- **PDCA cycles (must be real, with before/after numbers):** (1) search performance: baseline k6 **without** index/cache →
  add indexes + `CachedProductRepository` → re-measure → lock the threshold in CI. (2) maintainability: first Sonar baseline →
  refactor top findings → re-scan. (3) process: pick the worst process metric from the first weeks (e.g. flaky e2e, slow
  reviews) → change → re-measure. **Trend adopted:** DevSecOps shift-left (secret/dependency/container scanning + SBOM in CI) and
  governed AI-assisted engineering (AI log, PR disclosure, human review). **Innovation:** traceability gate, requirements linter,
  gate/profile as code, auto-generated quality report from real measurements.
- **Demo prep (branches, not `main`):** `demo/failing-quality-gate` (a PR that really fails the gate, e.g. uncovered code +
  duplicated block; never merged), a real open Sonar issue to triage, `npm run smoke:clean` (clean-clone compose start).

---

## 10. The two web prompts (in `brief/sources/web-prompt-*.md`) — how they land in this shop

Both prompts say: shadcn structure, Tailwind, TypeScript; component goes to `components/ui`; install deps; use Unsplash
images you *know* exist; use lucide icons for logos. Our decisions:

**shadcn/Tailwind setup first (Vite):** `npm create vite@latest` (React + TS) → Tailwind v4 (`@tailwindcss/vite`) → `@/*` alias in
`tsconfig` + `vite.config` → `npx shadcn@latest init`. Default component path becomes `frontend/src/components/ui`
(that is where the shadcn CLI and the `@/components/ui/...` imports in the prompts point; keep it so future `shadcn add` works).

### 10.1 Parallax hero — `web-prompt-1-parallax-hero.md` → Home page hero
- Deps: `gsap`, **`lenis`**. The prompt says `@studio-freight/lenis` — that package is **deprecated and renamed `lenis`**; use
  `import Lenis from "lenis"`. Log the deviation in `THIRD_PARTY_NOTICES.md`.
- The prompt ships **no CSS**; the markup uses `.parallax`, `.parallax__header`, `.parallax__visuals`, `.parallax__black-line-overflow`,
  `.parallax__layers`, `.parallax__layer-img`, `.parallax__layer-title`, `.parallax__title`, `.parallax__fade`, `.parallax__content`,
  `.osmo-icon-svg`, `.osmo-credits*`. Write `frontend/src/styles/parallax.css` (layers absolutely positioned in a full-viewport
  container; `data-parallax-layers` is the ScrollTrigger target; title is clamp()-sized; `.parallax__fade` blends into the page background).
- Images: the three layer images in the prompt are third-party CDN assets — **do not hotlink them**. Layer 1 = a verified Unsplash fashion
  photo (full-bleed); layers 2 and 4 must be **transparent** (SVG/PNG fabric or hanger silhouettes we draw) because opaque rectangles would hide
  the layers below. Title layer = shop name/tagline. Replace the Osmo logo SVG with a `lucide-react` icon or the shop logo; keep the Osmo credit
  and record provenance/licence status in `THIRD_PARTY_NOTICES.md` (licence OPEN — tell the user).
- **Must fix before shipping (the prompt's code has these defects):**
  1. cleanup kills **every** ScrollTrigger in the app (`ScrollTrigger.getAll().forEach(kill)`) → use `gsap.context(..., ref)` and `ctx.revert()`;
  2. `gsap.ticker.add(cb)` is never removed → keep the callback reference and `gsap.ticker.remove(cb)`;
  3. Lenis is created per mount → own it in one app-level provider (`SmoothScrollProvider`), survive React StrictMode double-mount, and stop it
     while modals/the rail dialog are open (`data-lenis-prevent` / `lenis.stop()`);
  4. `prefers-reduced-motion: reduce` → no Lenis, no scrub timeline, static layout;
  5. the page must have exactly one `<h1>` — the prompt uses `<h2>`; decorative layers get `alt=""` and `aria-hidden`;
  6. size/`aspect-ratio` on images (no CLS), `fetchpriority="high"` on the LCP layer only, `ScrollTrigger.refresh()` after images/route changes;
  7. `'use client'` is a Next.js directive — harmless in Vite, may be dropped.
- Tests: Vitest render test (gsap/lenis mocked), Playwright reduced-motion test, axe on Home, Lighthouse budget (NFR-b).

### 10.2 Clothing rail — `web-prompt-2-clothing-rail.md` → "New arrivals" section on Home (and category pages if useful)
- File → `frontend/src/components/ui/product-rail-gallery.tsx` (exports `ClothingRailHero`, `RailGarment`, `GarmentKind`). **No npm deps beyond
  React/ReactDOM.** It needs shadcn/Tailwind v4 tokens (`bg-background`, `text-foreground`, `text-muted-foreground`, `border-border`, `ring-ring`,
  `--color-foreground`, `--color-muted-foreground`) and `tw-animate-css` (`animate-in fade-in`). It is ~1 250 lines of vendored code: treat as
  vendored (Sonar exclusion §9), keep patches minimal and list them in `THIRD_PARTY_NOTICES.md`.
- Data: map the newest active products → `RailGarment { id, name, kind, color = colourHex of the first variant, tag = formatted price, description, details = [material, …] }`.
  `kind` is derived from the product's **category** (T-shirts → tee, Knitwear → knit, Hoodies → hoodie, Shirts → shirt, Jackets → jacket, Coats → coat);
  products in other categories are not shown on the rail. This is presentation logic — the domain model has no garment-kind attribute.
  **Do not set `image`**: the built-in garment illustrations need no assets; the demo's photos are 21st.dev-hosted transparent cut-outs on a
  200 × 310 canvas and Unsplash photos are not that. Remove the demo brand names (DHxWHY, CCgather, Maestiq) and copy.
- **One small, backwards-compatible patch** (the dialog has no way to reach the product page): add `renderDetailAction?: (item: RailGarment, index: number) => React.ReactNode`
  to `ClothingRailHeroProps`, pass it to the detail dialog and render it in the right-hand column after the Front/Back toggle (≈ line 1243 of the prompt's file).
  Portals keep React context, so a router `<Link>` and "Add to cart" work inside it. `onOpenChange` is for tests/analytics only.
- A11y/motion: the demo uses `autoplay` — default to **`autoplay={false}`** (auto-moving content needs a pause control, WCAG 2.2.2). The component
  already honours `prefers-reduced-motion`; verify. Check 360 px (it switches to carousel mode), keyboard operation, focus return after the dialog closes.
- States: skeleton while loading, hide the section if fewer than 3 garments, error boundary around it. Add `data-testid`s for e2e.
- The catalogue seed therefore needs ≥ 6 products across the six kinds with real colours.

### 10.3 Images and icons (both prompts)
Product/hero photos come from Unsplash, but **verify every URL** (HTTP 200, `image/*`) with `tools/verify_images.py` before use — do not trust
remembered photo IDs. Download sized copies (e.g. 800 / 1600 w, WebP) into `frontend/public/images/`, write `frontend/public/images/CREDITS.md`
(photographer, source URL, licence = Unsplash License). If a URL fails or the network is down, fall back to a generated SVG placeholder — never ship a broken image.
Icons: `lucide-react` only.

---

## 11. Documents pipeline

- Write each document in Markdown with YAML front matter (`title`, `doc_id`, `version`, `course`, `date`, `authors` from `PROJECT.yaml`).
- `npm run docs` → `tools/build_docs.py`: renders `.puml` → PNG/SVG, builds DOCX (+ PDF where possible) into `dist/docs/`,
  and appends **diagram source code** as an appendix (the SAD brief requires "final diagram code with the rendered image").
  - Diagrams: `plantuml/plantuml` Docker image when Docker exists. Until then use the professor-approved public server (plantuml.com), sending only
    diagram source with no personal data. No Java on the host.
  - DOCX: `pypandoc_binary` (bundles Pandoc, no install) or Pandoc via Docker; PDF via Pandoc/LaTeX-less route (HTML → PDF) or DOCX → PDF — pick what works on Windows and record the choice.
- Required outlines (from the briefs):
  - **Doc 01 (SAD, 29148-based):** 1 Introduction (purpose, scope, definitions, references) · 2 System overview (product perspective, users, main features) ·
    3 Functional requirements · 4 Non-functional properties · 5 Design constraints · 6 Use case model (diagram + descriptions) ·
    7 Domain model (class diagram, no operations) · Appendices: AI log, validation table, diagram critiques.
  - **Doc 02 (SAD, 42010/1016-based):** 1 Introduction (refs to Doc 01) · 2 Stakeholders and concerns (linked to NFRs) · 3 Viewpoints · 4 Architecture view
    (style, components, responsibilities, component or package diagram; dependencies) · 5 Interaction view (sequence diagrams) · 6 State dynamics view ·
    7 User interface behaviour (each screen, actions, navigation) · 8 Architecture decisions (style, rejected alternatives, rationale) · Appendices.
    IEEE 1016 viewpoints to cover by name: Context, Information, Composition, Dependency, Interaction, State dynamics, Interface (UI), and in Doc 03: Logical/structure, Algorithm, Patterns use, Resource.
  - **Doc 03 (SAD):** detailed class diagram (attributes, operations, visibility) · operation definitions (inputs/outputs; notation per `assignment-cards.md` caveat) ·
    pseudocode for 2–3 key operations consistent with the sequence diagrams (suggested: `place_order`, `calculate_price`, `search_products`) ·
    individual design pattern chapters (class diagram + sequence diagram + why it fits) · NFP design mapping table · traceability matrix.
  - **SQA plan v1 (IEEE 730-adapted, 12 sections):** 1 Purpose, scope, references · 2 Analysis: context, stakeholders, computing environment ·
    3 Analysis: quality requirements and objectives (ISO/IEC 25010:2023, GQM) · 4 Analysis: quality risk analysis · 5 Design: organisation, roles, responsibilities ·
    6 Design: SCM plan · 7 Design: evaluations, reviews, audits and test strategy · 8 Design: standards, practices, conventions · 9 Design: defect reporting, tracking,
    corrective action · 10 Design: quality toolchain (pipeline, quality gate, profile, Docker, board) · 11 SQA documents, records, feedback to the team ·
    12 Traceability matrix: objective/risk → metric → tool setting · Appendices: templates (defect report, change request, audit checklist, quality report) and AI-use log.
  - **SQA Phase 2 package:** see §2 D5.
- UML 2.5.1 only; every diagram has a caption, an ID and the requirement IDs it realises. Diagram set: use case · domain class · component · package ·
  deployment · sequence (register/login, search, add-to-cart, checkout & pay, cancel order, admin order transition) · state (order, defect lifecycle) ·
  activity (checkout) · wireframes (PlantUML Salt) + a screen-navigation diagram · detailed class (derive/cross-check against code, e.g. with `pyreverse`) · CI pipeline.

---

## 12. AI-use log, integrity, and making the work defensible

The briefs: AI use is allowed; **every prompt must be logged**; final text in the students' own words; each AI-generated diagram/pseudocode needs a
critique (what was wrong/missing, what the group corrected, why the final one is right); every student must explain any AI-assisted part;
undisclosed AI use = integrity violation; individual marks can be scaled down for people who cannot explain their work or have minimal GitHub activity.

- **Master log** `docs/00-meta/ai-log.csv`, columns: `#, date, student, tool, prompt_short, ai_suggested_or_output_used, decision (keep|change|reject), reason_or_changes, course (SAD|SQA|both), artefact`.
  `tools/ailog.py export --course sad|sqa` emits the exact template tables for the appendices (SAD: # Date Student Prompt AI-suggested Decision Reason; SQA:
  # Date Student Tool Prompt Output-used Change/reject-and-why). The student column = `PROJECT.yaml → current_driver` (ask who is driving at session start).
  Never put personal data, secrets or tokens in the log.
- **Critiques must be real:** after generating any diagram or pseudocode, run an independent review pass (a separate subagent that has not seen your reasoning)
  against the requirements; record the genuine defects found and how they were fixed. Mark each critique `Group review: ☐` — the humans add their own.
- **Defense notes** (`docs/defense/NN-*.md`): per document, 20–30 likely examiner questions with short model answers and the pointer to the exact section/diagram/code
  that proves it, plus "what we would change". Discussion 1 (week 7) covers analysis + design; Discussion 2 is a live design defense. Also
  `docs/defense/hands-on-runbook.md`: step-by-step GitHub / Docker / SonarQube / CI tasks (create issue from template, protect branch, open PR, revert, rebase;
  compose up/down/logs/exec/rebuild/volumes; Sonar profile/gate/issue triage/token; add a CI job/read logs/secrets).
- `docs/HUMAN_TODO.md` lists everything only humans can do: install Docker Desktop and `gh`, create the GitHub repo and invite teammates, enable branch
  protection, review PRs under their own accounts, rewrite the documents in their own words, add their own critique lines, take real dashboard screenshots,
  fill the contribution statement, provide the Phase 1 feedback and task bank.

---

## 13. Stage plan and exit criteria

| Stage | Window | Scope | Exit criteria (all verifiable) |
|---|---|---|---|
| **0 Foundation** | today | preflight; `git init`; layout skeleton; `PROJECT.yaml`; docs pipeline (diagram render + DOCX); `ailog.py`; `.gitignore`/`.gitattributes`; HUMAN_TODO | `npm run docs` builds a one-page sample DOCX with one rendered diagram; AI log has rows |
| **1 SAD Doc 01** | → 11 Nov (ready for human review), due 12 Nov | D1 + `trace.yml` seed + `req_lint` + defense notes | outline complete; ≥ 6 features; 8 FRs / 8 NFRs / 8 UCs after the group's scope decision (an earlier 94-FR draft was judged too big for one semester); domain diagram; validation table filled; `req_lint` clean; every diagram renders; independent review findings fixed; DOCX + PDF exported |
| **2 SQA plan v1 (+ walking skeleton)** | → 22 Nov, due 24 Nov | D2; repo scaffolding: templates, labels, CI skeleton, compose skeleton, FastAPI health + Vite shell that pass CI | 12 sections + templates + AI log; traceability §12 filled from `trace.yml`; skeleton CI green locally (`act` optional) |
| **3 SAD Doc 02** | → 30 Nov, due 02 Dec | D3 + Discussion-1 defense notes | all 8 sections; ≥ 6 sequence diagrams, ≥ 3 state diagrams, wireframes for every screen + navigation map; ≥ 5 ADRs incl. rejected alternatives; stakeholders ↔ concerns ↔ viewpoints ↔ NFRs consistent |
| **4 Implementation** | 02 Dec → mid Dec (continues) | features F1–F6 vertical slices, each issue → PR; the two web components; seed data; Sonar/CI fully working | MUST features pass their tests; `trace_check` green; gate green on `main`; `docker compose up` works from a clean clone |
| **5 SAD Doc 03** | → 18 Dec, due 20 Dec | D4 | class diagram matches code; patterns real in code; NFP mapping complete; traceability matrix generated from `trace.yml` |
| **6 SQA Phase 2** | per OPEN date | verify toolchain; run tests, audits; PDCA cycles with real before/after; SQA plan v2; reports; release tag + changelog; demo prep; runbook | every metric in reports traceable to a stored measurement; `demo/` branch ready; clean-machine test passes |

At the end of each stage: stop, report (what is done, what you verified with which command and its real output, what is not done, what the humans must do), and wait.

---

## 14. Facts about the host (checked 2026-11-10)
Windows 11 Pro · Git 2.55 · Node 24 · Python 3.14 · **no** Docker, **no** `gh`, **no** Java, **no** Pandoc, **no** `make` · working folder `C:\Users\Nothing\Desktop\QA project`
(contains a space — quote paths). Do not install system software silently: list what the user must install (Docker Desktop, GitHub CLI) in `docs/HUMAN_TODO.md` and
carry on with what works without them (D1 needs none).
