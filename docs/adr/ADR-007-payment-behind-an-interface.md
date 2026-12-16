# ADR-007 — Payment behind an interface

> GENERATED from docs/design/design.yml (AD7) — do not edit by hand.

**Status:** Proposed (becomes Accepted when the group has reviewed Document 02)
**Concerns:** CN8

## Context
Real payments are forbidden (DC6), but the owner may want a provider later.

## Decision
CMP-CHECKOUT knows only IPaymentGateway; the simulator implements it.

## Rejected alternatives
- **Call the simulator directly** — a later provider would change the checkout code.
- **A real provider's test mode** — needs a card form, against DC6.

## Consequences
Tests can force 'approve' and 'decline'. But it is not a free swap: a real provider needs a refund call and a change to AD4.
