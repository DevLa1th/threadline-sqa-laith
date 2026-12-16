# ADR-006 — Server-side sessions in an HttpOnly cookie

> GENERATED from docs/design/design.yml (AD6) — do not edit by hand.

**Status:** Proposed (becomes Accepted when the group has reviewed Document 02)
**Concerns:** CN3

## Context
Every protected request must show who the user is and which role they have (NFR5).

## Decision
The cookie holds a random token; the database holds its hash. The role is read on every request, and admin routes refuse by default.

## Rejected alternatives
- **JWT in browser storage** — scripts can read it, and an old role stays valid until it expires.
- **Login through an external provider** — FR1 asks for our own accounts.

## Consequences
A changed role counts at once. But each protected request reads the database once. Document 01 asks for no log out, so a session ends after eight hours.
