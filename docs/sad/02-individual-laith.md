---
title: "Phase 2 — Design"
subtitle: "Architectural style, dynamic model and UI behaviour of the {{shop_name}} online clothing shop — {{sad_name}} ({{sad_code}})"
author: "Laith Hindawi — individual work"
date: "{{doc02_individual_status_line}}"
lang: en-GB
---

# 1 Architectural style

This design builds on Document 01, which I wrote together with Waleed AlQisani, and uses its numbers (FR, NFR, DC, UC). Nothing is built yet.
{{shop_name}} is a **client–server system whose server is a layered, modular monolith**: one program, divided into components with clear
borders. Checkout changes the cart, the stock, the payment and the order together. In one program this is one database transaction, so the
last item cannot be sold twice (NFR3). The price is that the parts cannot be scaled separately.

| Rejected style | Why not |
|-----------------|------------------------------------------------------------------------------------|
| Microservices | Checkout would need a transaction across several databases |
| Serverless | Does not start on my own computer with one command (DC4) |
| Event-driven | The stock would be correct only after a delay (NFR3) |

Table: Rejected styles

![Figure 1 — Component diagram (UML 2.5.1). A circle is an interface that a component provides; a dashed arrow means "requires".](../diagrams/out/D06-components.png){width=12.8cm}

| Component (layer) | Responsibility |
|--------------------------|----------------------------------------------------------------------------|
| **Web App** (presentation) | Shows the screens and calls the REST API |
| **REST API** (API) | Checks format, session and role, then calls one service |
| **Accounts** (service) | Registers and logs in users, checks sessions and roles |
| **Catalogue** (service) | Searches and shows products, saves products and stock for the admin |
| **Cart** (service) | Adds, changes and removes lines |
| **Checkout** (service) | Runs the whole checkout as one transaction |
| **Orders** (service) | Places, cancels and advances orders; lowers and restores stock |
| **Pricing** (domain) | Calculates subtotal, shipping, tax and total |
| **Payment** (adapter) | Simulates the payment gateway; no card data |
| **Data Access** (data) | Loads and saves data, runs transactions and locks |

Table: Components and their responsibilities

# 2 Dynamic model

Solid arrows are calls, dashed arrows are replies.

![Figure 2 — Sequence diagram: check access, used by every protected request (NFR5)](../diagrams/out/D08-seq-check-access.png){width=9.4cm}

![Figure 3 — State machine diagram of the class Order (FR5, FR6, FR8)](../diagrams/out/D13-state-order.png){width=7.6cm}

Any event without an arrow is refused. An order exists only after its payment is approved, so there is no "unpaid" state.

![Figure 4 — Sequence diagram: check out and pay (UC5, FR5, NFR2, NFR3)](../diagrams/out/D11-seq-checkout.png){width=11.3cm}

**The last item is sold once (NFR3).** The first customer's transaction locks the variant and the others wait. Then the stock is 0, so they are
refused before a payment is requested. If the first payment is declined, the lock is released and the next customer can buy.

| Use case | How it works |
|----------------------|------------------------------------------------------------------------------------------|
| UC1, UC2 Accounts | Accounts saves only a hash of the password; logging in compares it and starts a session |
| UC3 Find products | Catalogue searches the active products; the product page always shows the current stock |
| UC4 Manage cart | Cart accepts 1 to 10 pieces per item, never more than the stock |
| UC6 Cancel an order | Orders locks the order, restores the stock and marks the payment as refunded |
| UC7 Catalogue | Catalogue refuses a stock number that changed since the admin opened the form |
| UC8 Order status | Orders accepts only the next step of Figure 3 |

Table: The other use cases

# 3 User interface behaviour

<!-- gen:screens -->

Every shop page has a header with search (S2), cart (S6), my orders (S8) and log in (S4). Errors appear next to the field.

![Figure 5 — Screen navigation as a UML state machine. Left out: header links and the return from S4 to the page a guest asked for.](../diagrams/out/D14-navigation.png){width=10.4cm}

# Appendix — AI use

<!-- gen:ailog sad from=20 compact -->

An AI assistant drafted the diagrams. Checking the figures and a second AI agent (LOG-21) found these defects:

| Figure | What was wrong | What was corrected | Why it is right now |
|------------------|------------------------------------------|----------------------------|------------------------------|
| 1 Components | The database was a cylinder, which is not UML | Component with «database» | Only UML symbols |
| 2 Check access | No name, although Figure 4 refers to it | Frame "sd Check access" | `ref` points to a named diagram |
| 3 Order states | The first arrow had an event and a condition | Only the effect stays | Valid UML 2.5.1 |
| 4 Check out | Two conditions of `alt` could be true together | `[else]` | Exactly one branch applies |
| 5 Navigation | No way from the cart back to the shop | "Continue shopping" added | Matches the cart screen (S6) |

Table: Diagram critiques

**My own review.** TODO(human): my own check of the figures, and what I changed. Diagram code: `{{shop_name}}_SAD_Phase-2_Laith-Hindawi_Diagrams.zip`.
