# Assignment cards (transcribed from the course-portal screenshots)

Transcribed so the plan does not depend on reading images. If this file and a PDF ever disagree, the PDF in this
folder wins, except for **due dates**, which only appear here (taken from the portal).

---

## SAD — Software Architecture & Design (603405)

Group project, 3 to 4 students. 30 points in total: 3 group phases (5 each), Discussion 1 (week 7, individual, 5),
Discussion 2 (week 10, live design defense, 10: group walkthrough 2 + individual 8).

### Project-part01 — Phase 1: Analysis — **due 12 Nov**
- System overview: purpose, scope, users and main features.
- Functional requirements, numbered (FR1, FR2 …) for later tracing, each written to the ISO/IEC/IEEE 29148
  characteristics: necessary, unambiguous, complete, singular, feasible and verifiable.
- Non-functional properties, each classified by an ISO/IEC 25010:2023 quality characteristic and given a measurable
  target (for example, "performance efficiency: search results in under 2 seconds"), numbered (NFR1 …).
- Design constraints: technology, legal, budget, time or platform limits.
- Use case diagram with short descriptions of the main use cases.
- Domain class diagram (classes, attributes and associations; no operations yet).

### Project-part02 — Phase 2: Design — **due 02 Dec**
Defines how the system is organized and behaves: dynamic model, UI behavior, architectural style, design rationale
and high-level components.
- Dynamic model: sequence diagrams for the main use cases and at least one state diagram.
- System behavior: each UI screen, what the user can do there and where it leads (sketches or wireframes welcome).
- Stakeholders and concerns (ISO/IEC/IEEE 42010): who has an interest in the architecture, what each is concerned
  about, and which viewpoint and view address each concern.
- Architecture decisions and rationale (ISO/IEC/IEEE 42010): why this style, which alternatives were rejected and
  why, linked to the concerns they address.
- Architecture high-level design: the style, the components and their responsibilities, and a component or package
  diagram.

### Project-part03 — Phase 3: Implementation and testing — Detailed Design — **due 20 Dec**
- Detailed class diagram (group): classes, relationships, attributes, operations and visibility.
- Operation definitions (group): input and output parameters for each operation, in the chosen …
  **[line is cut off in the screenshot — probably "notation"; default to UML operation signatures with typed
  parameters and return types, and ask the user to confirm with the professor]**
- Pseudocode (group): step-by-step logic for 2 to 3 key operations, consistent with the sequence diagrams.
- Design pattern (individual): one pattern applied to the system, modeled with a class diagram and, where useful, a
  sequence diagram, with a short explanation of why it fits.
- NFP design mapping: for each measurable NFP, the design decision or tactic that meets it and the components
  involved (for example, "search under 2 seconds → caching layer and indexed repository").
- Traceability matrix: each requirement linked to its use case, component, classes and operations.

---

## SQA — Software Quality Management & Process Improvement (603490), Dr. Kenza Meridji

Group project, 3 to 4 students. 30 marks: Phase 1 = 12, Phase 2 = 18. "The plan is the minimum requirement;
innovation is key."

### Project-part01 — Analysis and Design — **due 24 Nov**
- **Analyse:** system context, quality requirements (ISO/IEC 25010:2023, GQM) and quality risks.
- **Design:** SQA plan (IEEE 730 with SCM), defect workflow and the design of the quality toolchain.
  (The PDF also lists the test strategy.)

### Phase 2 — Implement and Test — **due date NOT in the screenshots** (the PDF says "end of week 9")
Ask the user for the date. Deliverables are listed in `brief/PROJECT_SPEC.md` §2 and in the PDF.

---

## Not provided yet (ask the user when they appear)
- SQA Phase 2 due date, and the dates of Discussion 1 (SAD week 7), Discussion 2 (SAD week 10), SQA group demo and
  individual hands-on (SQA week 10).
- The SQA **hands-on task bank** ("published in advance"). The PDF has the headings GitHub / Docker / SonarQube /
  CI pipeline but no tasks under them.
- The professor's **feedback** on SQA Phase 1 (needed for SQA plan v2 "response to Phase 1 feedback").
- Any required cover page / Word template for the submitted documents.
