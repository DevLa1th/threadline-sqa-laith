# Threadline — online clothing shop

One project for two courses:

- **Software Architecture and Design (603405)** — analysis, design and detailed design documents.
- **Software Quality Management & Process Improvement (603490)** — SQA plan, quality toolchain (GitHub, Docker, SonarQube, CI), tests, audits.

The shop is the system both courses work on. Requirements, use cases and quality targets share one set of identifiers
(FR, NFR, UC, …) so that every requirement can be traced from analysis to design, code, tests and quality metrics.

## Where things are

| Path | What |
|---|---|
| `docs/requirements/requirements.yml` | Single source of the requirements baseline (FR, NFR, BR, DC, AS, UC) |
| `docs/sad/01-analysis.md` | Document 01 — Analysis (prose; tables are generated) |
| `docs/diagrams/src/*.puml` | UML diagrams (PlantUML) — rendered to `docs/diagrams/out/` |
| `docs/traceability/trace.yml` | Generated traceability file (extended in later stages) |
| `docs/00-meta/ai-log.csv` | AI-use log for both courses |
| `docs/defense/` | Study notes for the discussions and demos |
| `docs/HUMAN_TODO.md` | What the group still has to do |
| `tools/` | Requirements linter, traceability check, AI log, document builder |
| `dist/docs/` | Built DOCX / PDF (not committed) |
| `brief/` | Project plan and the course briefs (PDFs are not committed) |

## Build the documents

Requirements: Node, Python 3, a Python virtual environment with `tools/requirements.txt`, a Java runtime and `plantuml.jar` in
`.tools/` (see `docs/00-meta/preflight.md`). On Windows with Microsoft Word the build also updates the table of contents and exports PDF.

```bash
npm run lint:docs   # ISO/IEC/IEEE 29148 checks + traceability check
npm run docs        # diagrams + DOCX + PDF into dist/docs/
```

## AI use

AI assistance is allowed in both courses and is recorded in `docs/00-meta/ai-log.csv` (see Appendix A of each document).
