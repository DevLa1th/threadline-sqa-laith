---
title: "Document 02 — Design"
subtitle: "{{shop_name}} online clothing shop — {{sad_name}} ({{sad_code}}) — Project Phase 2"
author: "Group: {{team_list}}"
date: "{{doc02_status_line}}"
lang: en-GB
---

# 1 Introduction

**Purpose.** This document shows how {{shop_name}} is organised, how it behaves, and why we chose this design.

**Scope.** It covers the eight use cases of Document 01. Classes with operations, pseudocode and design patterns follow in Document 03.
Nothing is built yet, so statements about speed or correctness are goals, not measurements.

**References.** Document 01 — Analysis (FR1–FR8, NFR1–NFR8, DC1–DC8, UC1–UC8, domain classes), ISO/IEC/IEEE 42010:2022, IEEE 1016-2009 and
UML 2.5.1. Document 01 mentions some business rules only by number; these are the ones the design depends on:

| Rule | In short |
|--------|------------------------------------------------------------------------------------------------|
| BR1, BR2 | Whole cents. Shipping 5.00, free from a subtotal of 75.00. Tax 10 % of the subtotal, rounded half up. Total = subtotal + shipping + tax. |
| BR3 | One cart line per variant; quantity 1 to 10 and not above the stock. |
| BR4 | Cart, checkout and orders need a customer account; the back office needs an admin account. |
| BR5 | Checkout holds the stock while the payment is requested. Too little stock or an inactive product: no payment. Approved: order created and stock lowered in one step. Declined: nothing changes. |
| BR6 | PAID → PACKED → SHIPPED → DELIVERED, one step at a time, by an admin. The customer may cancel while PAID or PACKED; stock is restored and the payment marked as refunded. |
| BR7 | The payment gateway is a simulator; the customer picks 'approve' or 'decline'. No card data. |

Table: Business rules used by the design

# 2 Stakeholders and concerns

<!-- gen:stakeholders -->

<!-- gen:concerns -->

# 3 Viewpoints

<!-- gen:viewpoints -->

The context and information viewpoints are in Document 01; the logical, algorithm and patterns use viewpoints follow in Document 03.

# 4 Architecture view

## 4.1 Style

{{shop_name}} is a **client–server system whose server is a layered, modular monolith**: one program, divided into components with clear
borders. Section 8 explains why (AD1).

![Figure 1 — Component diagram (UML 2.5.1). A circle is an interface that a component provides; a dashed arrow means "requires".](../diagrams/out/D06-components.png){width=14.6cm}

## 4.2 Components

<!-- gen:components -->

The domain classes of Document 01 (such as `Order` and `Cart`) form a shared package without an interface, so Figure 1 does not draw them.

## 4.3 Dependency rules

1. The Web App reaches the server only through the REST API, and the REST API uses only service interfaces.
2. Services use the domain, adapter and data interfaces. Only Checkout uses another service (Orders).
3. Pricing, Payment and Data Access never call a service, so there are no cycles.

## 4.4 Deployment

One command starts three Docker containers (DC4): `web` (the built Web App, passes `/api` on), `api` (all server components, one process) and
`db` (PostgreSQL, reached only by `api`).

# 5 Interaction view

We draw the use cases in which the most components work together; §5.5 describes the others. Solid arrows are calls, dashed arrows are
replies; calls that return nothing have no reply. Every operation that changes data runs in one transaction.

## 5.1 Check access

![Figure 2 — Sequence diagram: check access, used by every protected request (BR4, NFR5)](../diagrams/out/D08-seq-check-access.png){width=9.6cm}

## 5.2 Find products (UC3)

![Figure 3 — Sequence diagram: search, then open a product (FR3, NFR1)](../diagrams/out/D09-seq-search.png){width=13cm}

Stored results contain no stock figures, and the product page is always read from the database, so the stock shown there is current. An unknown
or inactive product gives 404.

## 5.3 Check out and pay (UC5)

![Figure 4 — Sequence diagram: check out and pay (FR5, NFR2, NFR3, BR2, BR5)](../diagrams/out/D11-seq-checkout.png){width=12.4cm}

- **The last item is sold once (NFR3).** The first transaction locks the variant; the other nine customers wait. Then the stock is 0, so they
  are refused *before* a payment is requested. If the first payment is declined, the next customer can buy.
- **Double click.** The button is switched off. A second request that still arrives finds an empty cart and is refused without a payment.
- **Changed price.** If the total differs from the one the customer saw, the order is refused and the new total is shown.
- **No deadlock.** These operations lock in one order: cart or order, products by ID, variants by SKU.

## 5.4 Cancel an order (UC6)

![Figure 5 — Sequence diagram: cancel an order (FR6, BR6)](../diagrams/out/D12-seq-cancel.png){width=9.6cm}

Cancelling and the admin's "Mark as SHIPPED" both lock the order first, so only one of them can succeed.

## 5.5 The other use cases

| Use case | How it works |
|----------------------|------------------------------------------------------------------------------------------|
| UC1 Register account | Accounts refuses a password under 10 characters or an email already registered, and saves the password as an Argon2id hash with role CUSTOMER |
| UC2 Log in | Accounts compares the password with the stored hash, or with a dummy hash if the email is unknown, so both errors look the same. It then starts a session of eight hours |
| UC4 Manage cart | Cart locks the cart, checks the new quantity against BR3 and the stock, saves it and returns the subtotal from Pricing |
| UC7 Maintain catalogue | Catalogue locks the product and refuses a used SKU, a negative stock, or a stock that changed since the admin opened the form (otherwise an item sold meanwhile would come back) |
| UC8 Update order status | Orders locks the order and accepts only the next step of Figure 6 |

Table: Use cases without their own diagram

# 6 State dynamics view

![Figure 6 — State machine diagram of the class Order (BR6; FR5, FR6, FR8)](../diagrams/out/D13-state-order.png){width=7.5cm}

Each change adds one *StatusChange* with its time, the history the customer sees. Any event without an arrow is refused. An order exists only
after its payment is approved, so there is no "unpaid" state.

# 7 User interface behaviour

<!-- gen:screens -->

Every shop page has the same header: search (S2), cart (S6), my orders (S8), log in (S4). A guest who opens a customer page logs in first and
then returns to that page. Errors appear next to the field and are announced to screen readers (NFR6); if the server cannot be reached,
the page offers "Try again".

![Figure 7 — Screen navigation as a UML state machine. Left out: header links and the return from S4 to the page a guest asked for.](../diagrams/out/D14-navigation.png){width=10.4cm}

![Figure 8 — Wireframes of four key screens (sketches, not UML). On a phone the columns stand below each other (NFR7).](../diagrams/out/D15-wireframes.png){width=12.6cm}

# 8 Architecture decisions

<!-- gen:decisions -->

# Appendix A — AI-use log (Phase 2)

<!-- gen:ailog sad from=20 -->

LOG-1 to LOG-19 belong to earlier phases; we can provide them in full.

# Appendix B — Validation table

<!-- gen:design-coverage -->

# Appendix C — Diagram critiques

An AI assistant drafted the diagrams (LOG-20). The defects were found by inspecting every rendered figure and by a second AI agent that had not
written the draft (LOG-21).

| Figure | What was wrong or missing | What was corrected | Why the final version is right |
|-----------------|-------------------------------------|----------------------------------|---------------------------------|
| 1 Components | Lines ran through interface names; the database was a cylinder, which is not UML | New layout; a component with «database» | Every name is readable; only UML symbols |
| 2 Check access | No name, although other figures refer to it | Frame "sd Check access" | The `ref` boxes point to a named diagram |
| 3 Find products | The catalogue version was not read before the query, so an old result could be stored as new | Version read first and used in the key | The cache cannot hide a change |
| 4 Check out | Two conditions of `alt` could be true together; several calls in one arrow | `[else]`; one arrow per call | Exactly one branch applies |
| 5 Cancel | Variants not locked; "PAID or PACKED" was also true for another customer's order | `lockVariants`; "own order" in the condition | Same lock order as checkout; one branch applies |
| 6 Order states | The first arrow had an event and a condition, which UML does not allow there | Only the effect stays; the rest is a note | Valid UML 2.5.1; BR5 still shown |
| 7 Navigation | The start was inside "Everyone"; no way from the cart back to the shop | Start moved out; "continue shopping" added | The paths between the screens are complete |
| 8 Wireframes | The admin could not see an order's lines and address | The order number opens them | The admin can pack an order |

Table: Critique of every diagram

In Figures 4 and 5 the drawing tool ends an activation bar only in the last branch, although each branch ends with a reply. The source code of
every figure is in `{{shop_name}}_SAD_Document-02_Diagram-Source.zip`, submitted with this document.

**Group review.** TODO(human): our own check of the figures, and what we changed because of it.
