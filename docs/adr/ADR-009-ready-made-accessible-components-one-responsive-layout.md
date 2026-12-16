# ADR-009 — Ready-made accessible components, one responsive layout

> GENERATED from docs/design/design.yml (AD9) — do not edit by hand.

**Status:** Proposed (becomes Accepted when the group has reviewed Document 02)
**Concerns:** CN4

## Context
NFR6 asks for no serious accessibility errors, NFR7 for widths from 360 to 1920 pixels.

## Decision
Controls come from shadcn/ui (DC2); pages are laid out for 360 pixels first; axe-core checks the customer pages.

## Rejected alternatives
- **Our own controls** — keyboard and screen-reader behaviour built from zero.
- **A separate mobile site** — two interfaces to build and test.

## Consequences
Most accessibility work is done for us. But automatic checks miss problems, so we also test by keyboard.
