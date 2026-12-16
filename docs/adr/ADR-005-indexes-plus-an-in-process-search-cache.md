# ADR-005 — Indexes plus an in-process search cache

> GENERATED from docs/design/design.yml (AD5) — do not edit by hand.

**Status:** Proposed (becomes Accepted when the group has reviewed Document 02)
**Concerns:** CN1, CN7

## Context
NFR1: 95 % of searches within 2 s with 1,000 products and 20 users.

## Decision
PostgreSQL indexes and a small cache in the API process. Each result is stored under the catalogue version; every saved product raises the version.

## Rejected alternatives
- **Redis** — one more container, while we have one API process.
- **A search engine** — too heavy for 1,000 products.

## Consequences
No extra server. But it works only with one API process. Not measured yet: if indexes alone meet NFR1, we remove the cache.
