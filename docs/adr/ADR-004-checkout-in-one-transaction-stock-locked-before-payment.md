# ADR-004 — Checkout in one transaction, stock locked before payment

> GENERATED from docs/design/design.yml (AD4) — do not edit by hand.

**Status:** Proposed (becomes Accepted when the group has reviewed Document 02)
**Concerns:** CN2

## Context
NFR3: of 10 customers after the last unit, 9 must be refused before payment.

## Decision
Lock, check, request the payment, create the order and lower the stock, all in one transaction.

## Rejected alternatives
- **Check the stock only when saving** — the 9 others would be refused after paying.
- **Reserve stock with an expiry time** — needs a clean-up job; worth it only for slow payments.

## Consequences
One place to read and test. But buyers of one variant wait for each other, and if saving failed after the approval, a customer would have paid without an order. Harmless with a simulator; a real provider would need reservations.
