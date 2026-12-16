# ADR-003 — Data access only through repositories

> GENERATED from docs/design/design.yml (AD3) — do not edit by hand.

**Status:** Proposed (becomes Accepted when the group has reviewed Document 02)
**Concerns:** CN6

## Context
NFR8 asks for 80 % line coverage; rules mixed with SQL can be tested only with a database.

## Decision
Services use IRepositories; only CMP-REPO contains SQL.

## Rejected alternatives
- **SQL inside the services** — every rule test would need PostgreSQL.
- **Classes that save themselves** — ties the domain classes to the database.

## Consequences
Rules are tested without a database. But locks and queries still need tests on PostgreSQL.
