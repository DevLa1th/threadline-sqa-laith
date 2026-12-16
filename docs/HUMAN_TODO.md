# What the group must do (things an AI must not or cannot do for you)

Ticked items are done. Keep this file current; Claude Code reads it at the start of every session.

## A. Before submitting Document 01 (due 12 Nov 2026)

The file to upload is `dist/docs/Threadline_SAD_Document-01_Analysis.docx` (8 pages, or the `.pdf` beside it): her outline with the six deliverables
of the Phase 1 card. `..._full-with-appendices` adds the introduction and the appendices of the PDF brief (AI log, validation
table, critiques) — the brief says the AI log must be attached, so decide as a group which one to submit.
Rebuild both after every change with `npm run docs` (about a minute).

- [ ] **Read the whole document as a group.** Suggested split: Laith — §1–3 and Appendices A–B; Waleed — §4–7 and
      Appendix C. Each of you must still be able to explain every part — Discussion 1 (week 7) is individual and covers
      analysis **and** design.
- [ ] **Put it in your own words.** The brief says: "Final text is written in your own words." Edit the sources, not the DOCX:
      prose in `docs/sad/01-analysis.md`, requirement / use case tables in `docs/requirements/requirements.yml`.
      Then run `npm run lint:docs` (must say 0 failures) and `npm run docs`.
- [x] **Names.** Laith Hindawi (driver) and Waleed AlQisani are in `PROJECT.yaml`; the AI-log rows are under Laith, except LOG-16 and LOG-18 (Waleed, as in the submitted SQA plan).
- [ ] **Group size.** Both briefs say groups of 3–4 students — confirm with both instructors that a group of 2 is accepted.
- [ ] **AI-use log decisions.** In `docs/00-meta/ai-log.csv`, replace `pending` with keep / change / reject and write the reason for
      LOG-1 … LOG-n after you have reviewed the output. **Add a row for every other AI prompt any member used** for this project
      (`npm run ailog -- add …`). Unlogged AI use counts as an integrity violation in both courses.
- [ ] **Diagram critiques (Appendix C).** Read each critique, add your own observations, and change `☐ Group review` to `☑` only
      when the group has actually reviewed that diagram.
- [ ] **Confirm or change the assumptions** AS1–AS5 (single currency USD, 10 % tax, shipping rule, image URLs, data-protection regime)
      in `docs/requirements/requirements.yml` → `assumptions`, and the business settings in `PROJECT.yaml`.
- [ ] **Shop name.** Keep "Threadline" or change `shop_name` in `PROJECT.yaml` and rebuild (everything updates).
- [ ] **Format.** Check whether the instructor requires a specific cover page, template or file type (PDF/DOCX).
- [ ] **ISO/IEC 25010:2023 names.** The characteristic names are certain; if you can access the standard (library), check the
      sub-characteristic names used in §4 (Time behaviour, Functional correctness, Faultlessness, Confidentiality, Integrity,
      Inclusivity, Adaptability, Testability).
- [ ] **Study** `docs/defense/01-analysis-qa.md` (likely questions with answers and where to find the evidence).
- [ ] **Switch the document to final — last step, only when everything above is true.** In `PROJECT.yaml` set
      `documents: doc01_status: final`, then `npm run docs`. Until then the cover says *DRAFT 0.2 — for group review, not yet for
      submission* and the build prints a warning, so an unreviewed version is never uploaded by accident.
- [ ] **Commit the work under your own names** (nothing has been committed yet; git has no identity configured on this machine):
      `git config user.name "…"`, `git config user.email "…"`, then commit. The SQA course grades each member's GitHub activity.

## B. Install before Stage 2 (SQA plan v1 + repo skeleton, due 24 Nov)

- [ ] Docker Desktop with WSL 2: `winget install -e --id Docker.DockerDesktop` (restart; admin rights needed). Free for education.
- [ ] GitHub CLI: `winget install -e --id GitHub.cli`, then `gh auth login` (log in in the browser; never paste a token into a chat).
- [ ] Create the GitHub repository (public = free branch protection; private needs GitHub Education/Pro), invite all members,
      push `main`. Claude Code will not create remotes or push without your explicit go-ahead.

## C. Open questions (answer when you know)

- [ ] Whether the group (Laith, Waleed) is the same in both courses — Document 03 then needs 2 design patterns, one per student.
- [ ] SQA Phase 2 due date; dates of SAD Discussion 1 (week 7) and Discussion 2 (week 10); SQA demo / hands-on day.
- [ ] The SQA hands-on **task bank** (not in the PDF yet).
- [ ] Document 03 card: the line "Operation definitions … in the chosen …" is cut off — ask the instructor which notation.
- [ ] Data-protection regime that applies (AS5).
- [ ] Later (Stage 4): licence of the Osmo parallax resource used on the home page.

## D. Before submitting the SQA plan v1 (due 26 Nov 2026)

- [ ] File to upload: `dist/docs/Threadline_SQA_Phase-1_SQA-Plan-v1.docx` (8 pages, or the `.pdf`). Rebuild only this file with
      `npm run docs:sqa` — Document 01 is not touched.
- [ ] Both read it; check the roles in §5 (Laith: SQA lead + configuration manager; Waleed: test lead + toolchain owner) and the
      risk owners in §4 — change them if you split the work differently.
- [ ] Fill the AI-log decisions (Appendix B), then set `documents: sqa01_status: final` in `PROJECT.yaml` and run `npm run docs:sqa`.
- [ ] Study `docs/defense/02-sqa-plan-v1-qa.md`.

## E. Document 02 — Design (SAD Phase 2)

- [ ] **Late:** the card gives 2 December 2026 as the due date. Ask the instructor whether and how late work is accepted.
- [ ] Both read Document 02 and change what you disagree with, above all §5.3 (checkout) and §8 (decisions). Sources: `docs/sad/02-design.md`,
      `docs/design/design.yml`. Rebuild with `npm run docs:design`.
- [ ] Appendix C: replace the line "Group review. TODO(human)" with your own check of the figures. The other critiques come from AI checks.
- [ ] Decide keep / change / reject for LOG-20 to LOG-23, with your own reason. Check that the student name on each row is the person who did it.
- [ ] Set `doc02_status: final` in `PROJECT.yaml` only after the steps above, then rebuild. The decisions in `docs/adr/` stay "Proposed" until then.
- [ ] Submit two files: the Word or PDF file, and `Threadline_SAD_Document-02_Diagram-Source.zip` (the brief asks for the diagram code).
- [ ] The brief asks for every prompt in the appendix. Appendix A holds the Phase 2 rows; attach the full log if the instructor wants all of them.
- [ ] Study `docs/defense/04-design-qa.md`. Confirm or change the suggested split of who explains which sections.

Found in Document 01 while designing (Document 01 was not changed):

- It has no requirement for logging out. Document 02 says that a session ends after eight hours. Add a requirement later if you want a button.
- It mentions BR2 to BR8 but does not print them. Document 02 §1 restates the ones it uses.

Design choices in Document 02 that are ours and not requirements (ASSUMPTION): session length of eight hours; an order is refused if the total
changed since the customer saw it; an admin's stock change is refused if the stock changed meanwhile.

## F. Laith's individual Phase 2 document

- [ ] Confirm with the instructor that Phase 2 is submitted individually and what it must contain. The brief lists Phase 2 as group work and also asks
      for stakeholders and concerns, viewpoints and architecture decisions. Those are only in the full Document 02 (section E).
- [ ] Read `Threadline_SAD_Phase-2_Laith-Hindawi` and change what you disagree with. Source: `docs/sad/02-individual-laith.md`.
- [ ] Appendix: replace the line "My own review. TODO(human)" with your own check. Decide LOG-20 to LOG-25 with your own reasons.
- [ ] Then set `doc02_individual_status: final` in `PROJECT.yaml` and rebuild. Submit the document together with the diagrams zip.

## G. SQA Phase 2 — Laith's individual implementation (updated 2026-12-16)

Done by the AI on 2026-12-16 (check each): public repo `DevLa1th/threadline-sqa-laith`; PR #1 (toolchain) green; `main` protected
(1 approval, checks `quality`, `dependency-review`, `pr-title`, no bypass, squash only); labels; Dependabot alerts on; PR #2 blocked
by the gate (duplicated lines 62.4 %) then fixed; Docker Desktop 4.103 installed; note filled with real results.

Still yours:
- [ ] **Deadline:** the brief says end of week 6 (likely about 8 Dec) and more than 3 days late = zero. Ask Dr. Meridji.
- [ ] Student ID in `PROJECT.yaml → student_ids`, then `npm run docs:phase2` (file `603490-Threadline-<ID>-Phase2.docx`).
- [ ] **WSL + restart** (the admin prompt was cancelled): open PowerShell as administrator, run `wsl --install --no-distribution`, restart, start Docker Desktop and accept its terms yourself.
- [ ] Then the local stack: copy `.env.example` to `.env` (own passwords), `npm run up`, `npm run quality:up`, then in PowerShell `$env:SONAR_ADMIN_PASSWORD='<yours>'; $env:NEW_CODE='previous_version'; npm run quality:bootstrap`. Screenshot http://localhost:9000 (profile, gate, new-code setting) and `docker compose ps`.
- [ ] Waleed: add his GitHub name to `.github/CODEOWNERS`, invite him (Settings → Collaborators); he reviews and approves PR #2, then PR #1 (from his own account); you squash-merge.
- [ ] After the merge: `git tag v1.0.0` on main, move CHANGELOG "Unreleased" under `[1.0.0]`, push the tag (via a PR for the CHANGELOG).
- [ ] Invite the instructor as a collaborator (her GitHub name).
- [ ] Board: GitHub → Projects → New project "Defects & Changes" (Board); Status options New, Triaged, In progress, In review, Verified, Closed, Rejected; link the repo; screenshot. (Or approve `gh auth refresh -h github.com -s project` and let the AI do it.)
- [ ] Phase 1 feedback: when you have it, open each toolchain correction as a change request (issue form) and add it to the note's change log.
- [ ] Read the note and `docs/defense/05-sqa-phase2-discussion.md`; decide LOG-26 and LOG-27; fill the one AI suggestion you changed or rejected.
