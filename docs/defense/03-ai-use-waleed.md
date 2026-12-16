---
title: "How We Used AI — Waleed's Parts"
subtitle: "{{shop_name}} online clothing shop — SAD (603405) and SQA (603490) — AI prompts, how they worked, and what our documents are based on"
author: "Prepared for: Waleed AlQisani"
date: "Version 0.1 — 29 November 2026 — for Waleed to review and put in his own words"
lang: en-GB
---

# 1 How the AI agent worked in our project

**Tool.** We used one AI agent, Claude Code (desktop app), on our own laptop and inside our project folder. It wrote Markdown
sources and small Python tools and ran commands. It did not submit anything, push to GitHub or decide anything for us. Model versions
are recorded per row in the AI-use log.

**The four kinds of prompt.** Every prompt is kept as a file in the repository, so an examiner can read exactly what was asked.

| Prompt | File | What it does |
|----------------------|---------------------------|------------------------------------------------------------------------|
| Standing rules | `CLAUDE.md` | Read by the agent at the start of every session: no invented numbers or results, verify before claiming, log every AI-assisted artefact, use the correct standard names, humans review everything |
| Mission prompt | `CLAUDE_CODE_PROMPT.md` | The first prompt: merge the two course projects into one shop, read the briefs first, then do stages 0–1 |
| Stage prompts | `STAGE_PROMPTS.md` | One ready-made prompt per deliverable (S2 = SQA plan v1, S3 = SAD Document 02, …), each listing the professor's sections in order and the checks to pass |
| Web-component prompts | `brief/sources/web-prompt-1/2` | Two prompts for the hero and clothing-rail components of the shop. **Not used yet** — they belong to implementation (Phase 2) |

Table: The prompts we used

**One run, step by step.**

1. The agent reads the standing rules, the course brief (PDF) and the stage prompt.
2. It writes the document source in Markdown. Requirement tables are not typed by hand: they are generated from one file,
   `docs/requirements/requirements.yml`, so every document uses the same IDs.
3. It runs our checks: `req_lint` (are the requirements singular, verifiable and unambiguous, per ISO/IEC/IEEE 29148) and
   `trace_check` (does every ID resolve, is every requirement covered).
4. A **separate reviewer agent**, which has not seen the first agent's reasoning, checks the draft against the brief. Its findings
   are fixed and listed in the log.
5. The build (`npm run docs`) renders the UML diagrams with PlantUML and produces the Word and PDF files.
6. The group reads the result and decides **keep / change / reject**. The prompt, the output and the decision go into the AI-use
   log (`docs/00-meta/ai-log.csv`), which is printed as an appendix of each document.

# 2 What our documents are based on

| Basis | SAD Document 01 | SQA plan v1 |
|------------------------|----------------------------------------------|----------------------------------------------|
| Course brief | SAD Phase 1 brief: outline and appendices | SQA Phase 1 card: analyse and design, 12 sections |
| Main standard | ISO/IEC/IEEE 29148 (requirement qualities) | IEEE 730 (SQA plan outline, adapted) with SCM |
| Quality model | ISO/IEC 25010:2023 for the NFRs | ISO/IEC 25010:2023 + GQM for objectives and metrics |
| Diagrams | UML 2.5.1 (use case, domain model, context) | UML 2.5.1 (state machine, activity) |
| Checks | `req_lint`, `trace_check`, reviewer agent | reviewer agent, checklist against the card |

Table: The basis of each document

**The briefs' AI rules, which our process follows:** AI use is allowed; every prompt is logged; the final text is in our own words;
each AI-made diagram gets a critique (what was wrong, what we corrected); every student must be able to explain any AI-assisted
part. We do not claim full compliance with any standard.

# 3 Waleed's parts in the SQA plan

Waleed's role in the plan (§5): **test lead and toolchain owner** — test strategy, CI pipeline, SonarQube gate and profile, the CI and
documentation audits, and the SCM audit of Laith's area. The **toolchain is designed, not built**: no pipeline has run and nothing has
been measured yet. That happens in Phase 2.

| Part | Prompt behind it | What the AI produced | What the review changed |
|---------------------|--------------------------------|--------------------------------|------------------------------------|
| §7 Test strategy | S2 prompt, item 7: "test levels, techniques (equivalence partitioning, boundary values, decision tables, state-transition, property-based), entry/exit criteria" | Six test levels with tools and exit criteria; boundary values (quantity 0/1/10/11, subtotal 74.95/75.00); review and audit plan; Phase 2 schedule | Load test moved out of the pull-request pipeline to a run before each release; audits made independent (each member audits the other's area) |
| §10 Toolchain | S2 prompt, item 10: "CI pipeline diagram, quality gate table with thresholds and rationale, quality profile, the SonarQube Community design" | Pipeline diagram (Figure 2), gate table, profile "Sonar way" extension, Docker Compose with a `quality` profile | Gate uses **overall code**, because the CI starts a temporary SonarQube with no earlier analysis to compare with; coverage also checked **per code base** (pytest and Vitest, 80 %); scanner severities corrected (`npm audit --audit-level=high`, Trivy `HIGH,CRITICAL`) |
| Risks RK1, RK2, RK3, RK4, RK7, RK10 (§4) | S2 prompt, item 4: risk register with probability × impact, mitigation and owner | Risk register with owners | Risks ranked by exposure; toolchain risk **RK10** added; for RK2 a **semgrep rule** in the lint job that rejects floating-point money |

Table: Waleed's sections — prompt, output and review

The S2 prompt is `STAGE_PROMPTS.md` §S2; the review findings are AI-log row **LOG-15** (15 findings, all fixed). The whole plan was
written in one run (**LOG-14**).

**How these parts will work in Phase 2.** Every pull request runs lint, requirement checks and secret/dependency scans in parallel,
then the tests with coverage, then SonarQube; a failed gate blocks the merge. After each merge, `main` is analysed into the permanent
SonarQube instance that keeps the history. The k6 load test (1,000 products, 20 users, 5 minutes, p95 ≤ 2 s) runs before each
release and its result is stored.

TODO(Waleed): write two or three lines on what *you* checked or changed in §7 and §10 when you reviewed them.

# 4 The two AI-log rows recorded under Waleed

In the submitted SQA plan, rows LOG-16 and LOG-18 have Waleed as the student.

| Row | Prompt (short) | What the AI did | Decision |
|--------|------------------------------------|------------------------------------|-------------------------------|
| LOG-16 | Use the scope, FRs and NFRs of our SAD Document 01 in the SQA plan so it fits the SQA guidelines | Copied scope, FR1–FR8 and NFR1–NFR8 into §2 and §3 of the SQA plan | **Reject** — the SQA plan must not copy Document 01's tables; the change was undone |
| LOG-18 | Change the whole look of the document so it does not look like a generic AI template | Our own "Atelier" theme: cover page, Georgia headings with terracotta numbers, banded tables, running header | **Keep** — we wanted our own visual identity |

Table: AI-log rows under Waleed

LOG-16 is a good example of the human decision step: the AI did what was asked, the group judged that it was wrong for this course,
and the log shows the rejection instead of hiding it.

# 5 Waleed's part in SAD Document 01

Nothing records which student *wrote* which part of Document 01: the AI drafted it and the group reviewed it. Our review split
(`docs/HUMAN_TODO.md`) gave Waleed **§4 Non-functional properties, §5 Design constraints, §6 Use case model, §7 Domain model and
Appendix C (diagram critiques)**. In those sections, the AI's work was checked by `req_lint` (one "shall" per NFR, measurable
acceptance criteria) and by the reviewer agent, whose real findings on the diagrams are the critiques in Appendix C.

TODO(Waleed): confirm this split is right, or correct it.

# 6 Likely examiner questions

| Question | Short answer | Where |
|-------------------------------------------|-----------------------------------------------------------------------|------------|
| Why does the quality gate use overall code and not new code? | The Community Build cannot analyse pull requests, so CI starts a fresh SonarQube each time; it has no earlier analysis, so "new code" has no baseline | SQA §10 |
| Why is the load test not in every pull request? | It takes 5 minutes and needs 1,000 products loaded; it runs before each release and the result is stored | SQA §7, §10 |
| Why check 80 % coverage twice? | The gate checks overall code; the test jobs check each code base, so weak frontend coverage cannot hide behind strong backend coverage | SQA §10 |
| How do you stop wrong totals (RK2)? | Money in whole cents, a semgrep rule that rejects float money, property-based tests for totals | SQA §4, §8 |
| How do you test oversell (RK1)? | Stock is locked during payment; a concurrency test must pass 20 of 20 runs | SQA §4, §7 |
| What did the AI get wrong in your sections? | The reviewer found the new-code gate, the load test in every PR and wrong scanner severities; all fixed (LOG-15) | Appendix B |
| Why was LOG-16 rejected? | The SQA plan must stand on its own and not copy Document 01's tables | Appendix B |
| What is built and what is only designed? | Only the documents and our document tools exist; the pipeline, SonarQube and tests are designed for Phase 2. No results are claimed | SQA §7, §10 |

Table: Questions Waleed should be ready for
