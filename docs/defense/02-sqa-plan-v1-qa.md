# Study notes — SQA Plan v1 (Phase 1: Analysis and Design)

Short answers to likely questions. Say them in your own words; the section number shows where to point in the plan.

**1. What is GQM, with one example from our plan?** Goal–Question–Metric: start from a goal, ask the question that shows whether it
is met, then pick a metric that answers it. QO1: goal "fast search" → question "is search fast enough under load?" → metric M1 "p95
search time with 20 users (k6)", target ≤ 2 s. [§3]

**2. Where do the quality objectives come from?** From the NFRs of our SAD Document 01, so both courses use the same targets
(QO1 = NFR1 … QO6 = NFR8). QO7 is a process objective: every change reviewed and gated. [§3]

**3. Which risk is most serious and how do you handle it?** RK5 (exposure 9): AI-generated work with errors or unlogged — every PR is
reviewed by the other member, AI use is logged and stated in the PR. Next, RK1 oversell (6): stock held with row locks during payment,
concurrency test 20 times in CI. [§4]

**3a. Why isn't the load test in the pull-request pipeline?** A CI runner can't reproduce the NFR1 conditions (1,000 products,
20 users, 5 minutes on a 4-core/8 GB machine), so k6 runs before each release and its result is stored. [§10, §12]

**4. What is SCM in our plan?** Software configuration management: what we put under version control (configuration items), how we
branch (protected `main`, short branches), how changes are approved (issue → PR → one review + green pipeline → squash-merge),
and how we mark baselines (tags `v0.1.0`, `v1.0.0` + changelog). [§6]

**5. Why can't the author approve their own pull request?** Independence — a second person catches what the author misses; branch
protection enforces one approving review. [§5, §6]

**6. Walk through the defect workflow.** New → Triaged (severity, priority) → In progress (fix branch) → In review (PR with a test)
→ Verified → Closed; Rejected for duplicates; reopened if it fails again. Board columns = these states. [§9, Figure 1]

**7. What is the difference between severity and priority?** Severity = how bad the effect is (S1 critical … S4 cosmetic); priority =
how soon we fix it (P1 … P3). An S1 always blocks a release. [§9]

**8. What is a quality gate, and what is in ours?** A pass/fail check on every analysis: coverage ≥ 80 %, duplication ≤ 3 %, ratings
A, no blocker or high-severity issues — on the overall code, because the temporary CI server has no earlier analysis to compare
"new code" with. A failing gate blocks the merge. Hotspots are reviewed on the permanent instance. [§10]

**9. Quality profile vs quality gate?** The profile is the set of rules SonarQube checks; the gate is the pass/fail conditions on the
results. [§10]

**10. Why a temporary SonarQube in CI?** The free Community Build cannot analyse pull requests directly, so each CI run starts its own
container and fails on the gate; a permanent instance in Docker Compose keeps the history for trend charts. [§10]

**11. How does §12 connect everything?** Each objective and risk → the metric that measures it → the tool setting that enforces it
(k6 threshold, gate condition, branch protection …). [§12]

**12. What is not done yet?** Everything here is the design. Phase 2 implements the toolchain and reports real measurements; we will
not report any number we have not measured. [§1]
