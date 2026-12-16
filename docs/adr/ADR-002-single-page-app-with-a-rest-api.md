# ADR-002 — Single-page app with a REST API

> GENERATED from docs/design/design.yml (AD2) — do not edit by hand.

**Status:** Proposed (becomes Accepted when the group has reviewed Document 02)
**Concerns:** CN6

## Context
DC1 asks for Python and DC2 for React; we want to work on both sides at the same time.

## Decision
React runs in the browser and gets JSON from the Python API.

## Rejected alternatives
- **Python page templates** — do not meet DC2.
- **Next.js** — adds a second server; its main gain, search-engine ranking, is not a requirement.

## Consequences
Both sides are tested separately. But the first page load is heavier.
