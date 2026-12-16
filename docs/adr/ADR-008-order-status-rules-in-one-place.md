# ADR-008 — Order status rules in one place

> GENERATED from docs/design/design.yml (AD8) — do not edit by hand.

**Status:** Proposed (becomes Accepted when the group has reviewed Document 02)
**Concerns:** CN5

## Context
The customer (cancel) and the admin (next step) both change the status, limited by BR6.

## Decision
Only the Order class changes the status, following Figure 6.

## Rejected alternatives
- **Checks in each API route** — the same rule in two places drifts apart.
- **Database triggers** — hidden from the Python tests.

## Consequences
Each transition is tested once. But every status change must go through CMP-ORDER.
