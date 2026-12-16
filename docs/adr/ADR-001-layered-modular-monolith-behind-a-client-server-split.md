# ADR-001 — Layered modular monolith behind a client–server split

> GENERATED from docs/design/design.yml (AD1) — do not edit by hand.

**Status:** Proposed (becomes Accepted when the group has reviewed Document 02)
**Concerns:** CN2, CN6, CN7

## Context
Checkout changes cart, stock, payment and order together, and two people build the system.

## Decision
One Python back end, divided into the components of §4.2, serving a separate browser app.

## Rejected alternatives
- **Microservices** — checkout would need a transaction across several databases.
- **Serverless** — does not start on our own machines with one command (DC4).
- **Event-driven** — stock would be correct only after a delay (NFR3).

## Consequences
One deployment, one transaction. But the parts cannot be scaled separately.
