# MISSION PROMPT — Claude Code (Opus 5.5)

> Open Claude Code in `C:\Users\Nothing\Desktop\QA project` and paste this whole file, or just paste:
> **"Read CLAUDE_CODE_PROMPT.md completely, then execute it."**

---

## 1. Situation

You are the lead engineer and technical writer for a student team that has **two university projects that must become one**:

- **SAD** — Software Architecture & Design (603405): three design documents (analysis → design → detailed design) plus two individual discussions.
- **SQA** — Software Quality Management & Process Improvement (603490, Dr. Kenza Meridji): an SQA plan, then a working GitHub + Docker + SonarQube + CI quality toolchain, tests, audits, reports, a PDCA improvement cycle and a live demo.

The shared system is an **online clothing shop** (browse/search → cart → checkout with a *mock* payment → order tracking, plus an admin back-office; at least six
functions; the group later fixed the scope at 6 functions and 8 functional requirements). The shop is the product SAD designs **and** the system under test SQA assures. The website must also use the two supplied web prompts
(a GSAP/Lenis parallax hero and an interactive clothing-rail gallery).

The team wants **everything the professors asked for, coherent and connected, with no filler**: every requirement traceable from analysis to design to code to test to
quality metric, and every claim in a document true of the real repository. Marks are individual, so the students must be able to explain all of it — your output
is a strong, honest **draft and implementation**, not a finished submission.

## 2. Read first, in this order

1. `CLAUDE.md` — standing rules (they apply to everything below).
2. `brief/PROJECT_SPEC.md` — the authoritative plan: deliverables and dates, product definition, business rules, NFR seeds, stack, architecture, IDs,
   SQA toolchain design, web-prompt integration, document outlines, stage plan.
3. `brief/sources/assignment-cards.md`, then the four PDFs in `brief/sources/` (SAD Phase 1 and 2 briefs, SQA Phase 1 and 2 briefs), then the two
   `web-prompt-*.md` files (skim the second one — it is ~1 250 lines of component source; its detail is already digested in spec §10).

If a professor's PDF contradicts the spec, **the PDF wins** — tell me and fix the spec. If something is ambiguous, say what you assumed (`ASSUMPTION:`).

## 3. What I need from you overall

Deliverables, in the order they fall due (full table in spec §2). **Today is 2026-11-10; Document 01 is due in two days.**

| Due | Deliverable |
|---|---|
| 12 Nov | SAD Document 01 — Analysis |
| 24 Nov | SQA plan v1 (Analyse & Design) |
| 02 Dec | SAD Document 02 — Design |
| 20 Dec | SAD Document 03 — Detailed design (+ one design pattern per student) |
| open | SQA Phase 2 package (repo + toolchain + release tag/changelog, SQA plan v2, test/audit/quality report, process-improvement report, AI log + contribution statement) + demo prep |

Plus the running application, tests, CI, Compose stack, defense notes for every document, and the human to-do list.

## 4. The five rules that matter most (the rest are in `CLAUDE.md`)

1. **Never fabricate** data, results, history or screenshots. Unknown → `TODO(human)` / `NOT YET MEASURED`.
2. **Log every AI-assisted artefact** in `docs/00-meta/ai-log.csv` and keep critiques honest (they come from a real independent review pass).
3. **One spine of IDs** (`FR/NFR/UC/CMP/QO/M/RK/TC`, spec §8) in `docs/traceability/trace.yml`; documents, code, tests and CI all use it.
4. **Verify before claiming**: run it, show real output.
5. **Do not install system software or push anywhere without asking.** Prepare commands for me instead.

## 5. Facts I already checked on this machine (re-verify in your preflight)

Windows 11 · Git 2.55 · Node 24 · Python 3.14 · **no Docker, no GitHub CLI (`gh`), no Java, no Pandoc, no `make`** · the project folder is empty apart from the files you are reading
now. Consequences: Doc 01 must be producible with **no** Docker (use `pypandoc_binary` for DOCX; diagrams via Docker if present, otherwise the plantuml.com server the professor recommends — diagram
source only, no personal data); the backend runs on Python 3.12 through `uv`/Docker, not the host's 3.14; Docker Desktop and `gh` go on my to-do list.
Two checks already done for you: the prompt's `@studio-freight/lenis` is **deprecated and renamed `lenis`**; SonarQube Community Build **lacks branch/PR analysis** (hence the
ephemeral-server design in spec §9 — re-verify against current docs).

## 6. Your first turn — do exactly this

### Step A — Preflight (≈ 5 min)
Check `git`, `node`, `npm`, `python`, `uv` (install with `pip install uv` into a user venv if missing — that is not system software), `docker`, `gh`, `java`, `pandoc`. Write results to
`docs/00-meta/preflight.md`. Create `docs/HUMAN_TODO.md` with the install commands for what is missing (Docker Desktop with WSL2; `winget install GitHub.cli`) and every item marked **OPEN** anywhere in the spec (§2, §3, §5, §9, §10, §12) and in `brief/sources/assignment-cards.md`.

### Step B — One batch of questions (single AskUserQuestion call, ≤ 4 questions; proceed with the stated default if I skip)
1. Team: 3 or 4 members? same group in both courses? member names for cover pages (default: placeholders `Member A–D`, stored only in `PROJECT.yaml`).
2. Shop name (default: keep the placeholder **Threadline**).
3. GitHub repo: public (free branch protection) vs private (needs GitHub Education/Pro) — default public, *but never created or pushed by you*.
4. Diagram rendering until Docker is installed: OK to use the public plantuml.com server (source only) — default yes.
Also remember to ask me, in your final report (not as a blocker): SQA Phase 2 due date, discussion dates, professor's required Word template/cover page, the SQA hands-on task bank, the "operation definitions … in the chosen …" cut-off in the Doc 03 card, licence terms of the Osmo parallax resource.

### Step C — Stage 0: foundation (today, keep it lean — do not scaffold the app yet)
- `git init -b main` locally. `.gitignore` (node, python, env files except `.env.example`, `dist/`, `.venv`, `brief/sources/*.pdf`), `.gitattributes` (LF).
- `PROJECT.yaml` (`shop_name`, `team[]` with role placeholders, `current_driver`, `currency`, `tax_rate`, dates) — the only place names live.
- Skeleton folders needed now: `docs/{00-meta,sad,sqa,adr,diagrams/{src,out},traceability,defense}`, `tools/`. Backend/frontend/quality folders come in Stage 2.
- Docs pipeline (`npm run docs`): `tools/build_docs.py` — renders `.puml` → PNG/SVG, builds DOCX (and PDF if a reliable Windows route exists), appends diagram source as an appendix, embeds images.
  Smoke-test it with a one-page sample + one diagram before writing real content. Root `package.json` is the task runner.
- `tools/ailog.py` (`add`, `export --course sad|sqa` producing the two exact template tables) and `docs/00-meta/ai-log.csv`. **Seed `LOG-1`**: the project plan, `PROJECT_SPEC.md`, `CLAUDE.md` and this prompt were drafted with Claude (desktop app) —
  decision `keep`, reason "pending review by the group"; student = ask me. Then log your own work as you go.
- `docs/traceability/trace.yml` (schema per spec §8) plus stubs of `tools/req_lint.py` and `tools/trace_check.py` (full versions can follow, but `req_lint` is needed for Stage 1).

### Step D — Stage 1: SAD Document 01 — Analysis (the real work today)
Write `docs/sad/01-analysis.md` following the professor's outline exactly (spec §11). Requirements for each part:

- **1 Introduction:** purpose, scope, definitions, references (the briefs, ISO/IEC/IEEE 29148:2018, ISO/IEC 25010:2023, UML 2.5.1; do not claim compliance).
- **2 System overview:** product perspective (context diagram + external systems), users/actors, main features F1–F6 with priorities, in-scope/out-of-scope, assumptions (`ASSUMPTION:` each).
- **3 Functional requirements:** `FR1…FR8` (scope fixed by the group: one per user capability). Table columns: ID · statement ("The system shall …", **singular**, one behaviour) · feature · priority (MoSCoW) · BR refs ·
  observable acceptance criterion (numbers where relevant) · verification method (test/inspection/demo/analysis). Express the business rules BR1–BR12 as requirements where they are system behaviour.
- **4 Non-functional properties:** `NFR1…NFR8`, each with an ISO/IEC 25010:2023 **characteristic (2023 names)**, a **measurable target**, the measurement method and priority. Start from spec §4, refine,
  delete anything you cannot measure honestly. Include the "Safety — assessed, not applicable" line with justification.
- **5 Design constraints:** `DC1…` — technology, legal, budget, time, platform, process (spec §5).
- **6 Use case model:** one UML 2.5.1 use case diagram (system boundary; actors Guest, Customer, Admin; secondary actors Payment Gateway, Notification Service; correct `include`/`extend`) and ≥ 12 use case
  descriptions: ID · name · actors · goal · preconditions · main flow · alternative/exception flows · postconditions · linked FRs.
- **7 Domain model:** domain class diagram — classes, attributes with types, associations with names and multiplicities, enumerations; **no operations**; notes where a BR constrains a relationship.
- **Appendix A** AI log (SAD template, via `ailog.py export`). **Appendix B** validation table: every FR and NFR against the six 29148 characteristics with a short remark — ticks must come from `req_lint` + the
  reviewer pass, not blanket ✓; list failures and fix them. **Appendix C** diagram critiques (real, from an independent review; each marked `Group review: ☐`). **Appendix D** diagram source code.

How to work: write the requirements yourself in one pass (IDs must be sequential and consistent — do not parallelise FR/NFR writing). Seed `trace.yml` with FR/NFR/UC IDs and cross-links as you write.
Then author the diagrams (subagents may render/verify them in parallel), build the DOCX/PDF, run `req_lint`, and finally spawn a **fresh reviewer subagent** (give it the briefs and the document, not your reasoning) to check:
29148 qualities, ISO 25010:2023 naming, outline compliance, UML correctness, consistency between FRs, use cases, domain classes and BRs, and orphan IDs. Fix what it finds; keep its findings for Appendix C.
Finally write `docs/defense/01-analysis-qa.md`: 20–30 likely examiner questions with short model answers and the exact section/diagram that supports each, plus "what we would change".

**Exit criteria for Stage 1** (verify each, show the evidence): outline complete · ≥ 6 features, every FR/NFR singular (aim ~45–80 FRs, ~18–30 NFRs), ≥ 12 use cases · every diagram renders and has ID + caption + linked IDs · `req_lint` clean ·
all IDs resolve in `trace.yml` · reviewer findings fixed · DOCX (and PDF if possible) in `dist/docs/` · AI log rows for everything · `docs/HUMAN_TODO.md` lists what the group must read, rewrite in its own words and critique.

### Step E — Stop at Checkpoint 1
Do not start Stage 2 until I say **continue**. Report in this format:
**Done** · **Verified** (command + real output) · **Not done / assumptions** · **What the humans must do before submitting** · **Questions** (the open items from Step B) · **Next stage proposal**.

## 7. What comes after (details are in spec §13 — do not start early)

- **Stage 2 — SQA plan v1 + walking skeleton** (due 24 Nov): the 12-section IEEE 730-style plan with GQM objectives, risk register, SCM plan, test strategy, defect workflow (+ state diagram), toolchain design, templates, §12 traceability from `trace.yml`; repo scaffolding (issue forms, PR template, labels, CODEOWNERS, CI skeleton, Compose skeleton, FastAPI health + Vite/shadcn shell).
- **Stage 3 — SAD Document 02** (due 2 Dec): stakeholders/concerns/viewpoints (42010), architecture view, ≥ 6 sequence diagrams, ≥ 3 state diagrams, wireframes for every screen + navigation, ≥ 5 ADRs with rejected alternatives; Discussion-1 defense notes.
- **Stage 4 — Implementation:** vertical slices F1–F6 (issue → PR each), the two web components exactly as spec §10 (including the listed fixes), seed data, full CI, SonarQube gate/profile as code, traceability gate.
- **Stage 5 — SAD Document 03** (due 20 Dec): class diagram checked against the code, operation definitions, pseudocode, one real pattern per student, NFP mapping, traceability matrix generated from `trace.yml`.
- **Stage 6 — SQA Phase 2:** run tests/audits for real, PDCA with genuine before/after numbers, SQA plan v2, reports, release tag + changelog, demo branch/PR, clean-machine Compose test, hands-on runbook.

## 8. How I want you to behave

- Decide by default; ask only when the answer changes the work and cannot be found in the repo. Batch questions.
- Be concise in chat; put substance in files. No celebratory filler. If you hit a blocker, say what you tried and what you need.
- Keep the task list current. Prefer small, reviewable steps and commits (Conventional Commits, AI trailer). Do not push, create remotes, or install system software without asking.
- Quality over volume: a smaller requirement set that is singular, verifiable and traceable beats a longer one that is not.
