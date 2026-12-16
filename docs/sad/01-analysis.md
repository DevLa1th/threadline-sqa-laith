---
title: "Document 01 — Analysis"
subtitle: "{{shop_name}} online clothing shop — {{sad_name}} ({{sad_code}}), Project Phase 1"
author: "Group: {{team_list}}"
date: "{{doc01_status_line}}"
lang: en-GB
---

# Document control

| Version | Date | Description | Prepared by |
|---------|------------|------------------------------------------------------------------|-------------------|
| 0.1 | 2026-11-10 | First draft with nine features, prepared with AI assistance (see Appendix A) | {{current_driver}} |
| 0.2 | 2026-11-10 | Corrections after an independent review | {{current_driver}} |
| 0.3 | 2026-11-10 | Scope reduced by the group to six functions and eight functional requirements | {{current_driver}} |
| 0.4 | 2026-11-10 | Corrections after a second independent review (Appendices B and C) | {{current_driver}} |
| 1.0 | 2026-11-12 | Version submitted for Phase 1 after review by the whole group{{doc01_planned}} | Group |

Table: Version history

All requirements, business rules, constraints and use cases are kept in a single source from which the tables in Sections 3–6 and
Appendix B are generated, so an identifier always means the same thing. The same identifiers will be used in Document 02 (design),
Document 03 (detailed design), the quality plan of {{sqa_name}} ({{sqa_code}}), the code and the tests.

# 1 Introduction

## 1.1 Purpose

This document specifies **what** {{shop_name}} must do: its purpose and scope, its users, its functional requirements, its
measurable non-functional properties, the constraints on its design, its use cases and its domain model. It does not describe how
the system is built; that is the subject of Document 02.

It is written for our group, who must design, build and test the system; for the instructor, who assesses the analysis; and for the
quality-assurance project of {{sqa_name}}, which uses the same requirements as its quality baseline.

## 1.2 Scope

{{shop_name}} is a web-based online shop for clothing. Visitors find products by searching and filtering; registered customers put
size–colour variants in a cart, check out with a demonstration payment and follow or cancel their orders; shop staff maintain the
catalogue and stock and move orders through their statuses.

The aim is a small but complete shop: a customer can find an item and buy it in a few minutes, and stock and money are always
correct. We deliberately limited the first release to **six functions and eight functional requirements** so that it can be
designed, built and tested well within one semester. Everything else — including real payments, wishlists, reviews and discount
codes — is listed as out of scope in Section 2.6.

## 1.3 Definitions and abbreviations

| Term | Meaning in this document |
|----------------------|------------------------------------------------------------------------------------------------|
| Shopper | Anyone who finds products: a guest or a customer (abstract actor). |
| Registered user | Anyone with an account who logs in: a customer or an admin (abstract actor). |
| Guest | A visitor who is not logged in. |
| Customer | A registered user with the role Customer. |
| Admin | A shop staff member with the role Admin, using the back office. |
| Product | An item offered for sale (for example "Denim Trucker Jacket"), with a description, material, price and images. |
| Variant | One size–colour combination of a product. The variant is what goes in the cart and what holds stock. |
| SKU | Stock-keeping unit: the unique code of a variant (for example TL-JKT-M-BLK). |
| Order | A paid purchase with its lines, amounts, shipping address and status. |
| Payment gateway | The external service that approves or declines a payment; simulated in this project (BR7). |
| Back office | The part of the system reserved for admins. |
| FR / NFR | Functional requirement / non-functional property (requirement). |
| BR / DC / AS / UC | Business rule / design constraint / assumption / use case. |
| MoSCoW | Priority scale: Must, Should, Could (and Won't). |
| p95 | 95th percentile: 95 % of measured values are at or below this value. |
| WCAG | Web Content Accessibility Guidelines (W3C). |

Table: Terms and abbreviations

## 1.4 References

1. ISO/IEC/IEEE 29148:2018 — Systems and software engineering — Life cycle processes — Requirements engineering.
2. ISO/IEC 25010:2023 — Systems and software engineering — Systems and Software Quality Requirements and Evaluation (SQuaRE) — Product quality model.
3. OMG Unified Modeling Language (UML), version 2.5.1.
4. W3C Web Content Accessibility Guidelines (WCAG) 2.2.
5. Course brief: Software Design Project — Phase 1: Analysis, {{sad_name}} ({{sad_code}}).
6. Course brief: SQA Project — Phase 1: Analyse and Design, {{sqa_name}} ({{sqa_code}}).

The outline is adapted from ISO/IEC/IEEE 29148 for teaching, as required by the course brief; it does not claim formal compliance
with any of these standards.

## 1.5 Conventions

- Every requirement has a permanent identifier (FR*n*, NFR*n*, DC*n*) and is one sentence with one "shall".
- Each functional requirement describes **one user capability**; the individual steps of that capability are in its use case
  (Section 6.3), which has the same scope as the requirement.
- **Priority** uses MoSCoW. **Verification** method: **T** test, **I** inspection, **D** demonstration, **A** analysis.
- Each functional requirement has an **acceptance criterion**: an observable result that decides whether it is met.
- Business rules (BR*n*, Section 3.1) state the shop's policies once; requirements refer to them instead of repeating them.
- The requirements were checked against the six ISO/IEC/IEEE 29148 characteristics; results and findings are in Appendix B.

# 2 System overview

## 2.1 Product perspective

{{shop_name}} is a new, self-contained system; it does not replace or extend an existing one. Figure 1 shows its context. Guests,
customers and admins use it through a web browser. It exchanges information with one external system, a **payment gateway** that
approves or declines a payment. In this project the gateway is simulated (BR7); the system only depends on what is exchanged, so a
real gateway could later take its place.

![Figure 1 — System context diagram of {{shop_name}} (UML actors and components)](../diagrams/out/D01-context.png){width=100%}

## 2.2 Users and their characteristics

| User class | Characteristics | Main tasks | How often |
|---------------|-------------------------------------------------|---------------------------------------------|------------------|
| Guest | Anyone on a phone or computer; no account, no training. | Find and view products, register. | Occasional |
| Customer | A registered guest; expects checkout to be short and the order status to be clear. | Find products, keep a cart, check out, follow and cancel orders. | Weekly to monthly |
| Admin | Shop staff; short training on the back office; works mostly on a desktop computer. | Maintain products and stock, move orders through their statuses. | Daily |

Table: User classes

## 2.3 Main features

<!-- gen:features -->

## 2.4 Operating environment

The customer pages run in current desktop and mobile browsers (Chrome, Firefox, Safari) at screen widths from 360 to 1920 pixels
(NFR7); the back office is designed for desktop browsers. The server side runs in Docker containers on Windows, macOS or Linux with
an open-source relational database (DC3, DC4). Nothing has to be installed on the users' devices.

## 2.5 Assumptions and dependencies

<!-- gen:assumptions -->

## 2.6 Out of scope

The following are deliberately **not** part of the first release:

<!-- gen:out-of-scope -->

# 3 Functional requirements

This section lists what the system shall do. There is one requirement per user capability: two for accounts and two for shop
administration, and one for each of the other four functions. Each has an acceptance criterion and a verification method and is
realised by one use case (Section 6.3). Policies shared by several requirements are stated once as business rules (Section 3.1).

## 3.1 Business rules

<!-- gen:business-rules -->

## 3.2 F1 — Accounts

<!-- gen:fr-table F1 -->

## 3.3 F2 — Find products

<!-- gen:fr-table F2 -->

## 3.4 F3 — Shopping cart

<!-- gen:fr-table F3 -->

## 3.5 F4 — Checkout and demo payment

<!-- gen:fr-table F4 -->

## 3.6 F5 — Order tracking and cancellation

<!-- gen:fr-table F5 -->

## 3.7 F6 — Shop administration

<!-- gen:fr-table F6 -->

# 4 Non-functional properties

Each non-functional property is classified by a characteristic and sub-characteristic of the **ISO/IEC 25010:2023** product quality
model and has a measurable target and a measurement method. The 2023 edition has nine characteristics; compared with the 2011 edition,
*Usability* became **Interaction capability**, *Portability* became **Flexibility**, and **Safety** was added.

In the quality plan of {{sqa_name}} each target becomes a quality objective with a metric and a tool setting (for example a
quality-gate condition or a load-test threshold); in Document 03 each target is mapped to the design decision that meets it.

## 4.1 Properties

<!-- gen:nfr-table -->

## 4.2 Coverage of the quality model

<!-- gen:nfr-summary -->

<!-- gen:quality-notes -->

# 5 Design constraints

Design constraints limit the choices open to the design. They come from the courses, the tools we must use, the budget, the law and
the calendar.

<!-- gen:dc-table -->

# 6 Use case model

## 6.1 Actors

<!-- gen:actors -->

## 6.2 Use case diagram

Figure 2 shows the eight use cases. Each one realises exactly one functional requirement, so the use case model and Section 3 have
the same scope.

- *Shopper* and *Registered user* are abstract actors (names in italics). Guest and Customer specialise Shopper, so both can find
  products (UC3); Customer and Admin specialise Registered user, so both log in (UC2). This avoids two primary actors on one use case.
- The Payment Gateway is a secondary actor: the system starts the interaction with it during checkout (UC5). In Figure 1 the same
  gateway is drawn as a component, because there it is shown as a system the shop exchanges data with rather than as a role in a use case.

![Figure 2 — Use case diagram](../diagrams/out/D02-use-cases.png){width=13cm}

## 6.3 Use case descriptions

<!-- gen:uc-descriptions -->

## 6.4 Requirements coverage

Every functional requirement is realised by a use case, and every requirement cited in a use case flow is listed with that use
case. Both rules are checked automatically each time the document is built.

<!-- gen:uc-fr-matrix -->

# 7 Domain model

## 7.1 Overview

The domain model (Figure 3, on a landscape page for readability) shows the concepts of the shop, their attributes and how they are
related. Following the brief it contains no operations, and its associations are left undirected: which class navigates to which is
a design decision for Documents 02 and 03. `{id}` marks the attribute that identifies an object, `/` marks an attribute derived from
others, and other constraints are written in braces in the class or in a note. *String*, *Integer*, *Boolean* and *DateTime* (a point in
time, in UTC) are primitive types.

The main modelling decisions are:

- **The variant is the sellable unit.** A product has one price and zero or more variants (they are added after the product is
  created, FR7); each variant is one size–colour combination with its own SKU and stock (BR3). Cart lines and order lines therefore
  refer to a variant.
- **An order exists only once it is paid.** Because an order is created only when the payment is approved (BR5), every order has
  exactly one *Payment*; a declined payment leaves no trace in the model. Cancelling marks the payment as refunded (BR6).
- **Order lines are snapshots.** An order line copies the product name, size, colour, SKU and unit price, and the order keeps the
  shipping address, so later catalogue changes never alter a past order.
- **History is kept, not overwritten.** Each status an order reaches is a *StatusChange* with its time; this is the status history of
  FR6, and the order's current */status* is derived from the latest entry. The amounts */subtotal*, */shippingFee*, */taxAmount* and
  */total* are derived from the lines by BR2.
- **Only a password hash is kept.** *User* stores *passwordHash*, never the password itself (NFR4).
- **Money is a value, not a number.** All amounts use the data type *Money* (whole cents and a currency, BR1).
- **One User class with a role.** Customers and admins differ only in their permissions, so one class with the attribute *role* is
  used instead of two subclasses.

## 7.2 Domain class diagram

[[LANDSCAPE-START]]

![Figure 3 — Domain model](../diagrams/out/D03-domain-model.png){width=100%}

[[LANDSCAPE-END]]

## 7.3 Classes, enumerations and data types

| Class | Meaning | Rules and requirements |
|------------------|---------------------------------------------------------------|------------------------------|
| User | A person with an account; role Customer or Admin; email unique ignoring letter case; only a password hash is stored. | FR1, FR2, BR8, NFR4 |
| Category | A group of products used as a filter. | FR3, FR7 |
| Product | An item for sale with one price, a description and images; can be deactivated. | FR3, FR7 |
| Variant | A size–colour combination of a product with a unique SKU and its stock. | BR3, FR3, FR4, FR7 |
| Cart, CartItem | A customer's cart and its lines (1–10 units each). | BR3, FR4 |
| Order | A paid purchase with its amounts, shipping address and current status. | BR2, BR5, BR6, FR5, FR6, FR8 |
| OrderLine | A snapshot of one purchased variant and its quantity. | FR5, FR6 |
| StatusChange | One entry of an order's status history, with its time. | FR6, FR8 |
| Payment | The approved payment of an order; marked as refunded if the order is cancelled. | BR5, BR6, BR7, FR5, FR6 |
| Role | Enumeration: CUSTOMER, ADMIN. | BR4, FR2 |
| OrderStatus | Enumeration: PAID, PACKED, SHIPPED, DELIVERED, CANCELLED. | BR6 |
| Money, ShippingAddress | Data types: an amount in whole cents with its currency; a copy of the address entered at checkout. | BR1, BR8 |

Table: Elements of the domain model

# Appendix A — AI-use log

The group used an AI assistant to help prepare this document, as the course allows. Every prompt is recorded below in the course
template. The *Decision* column records what the group decided after reviewing the AI's output; an entry marked *pending* had not yet
been reviewed by the group when this version was built.

<!-- gen:ailog sad -->

# Appendix B — Validation table

Every functional requirement and non-functional property was checked against the six characteristics of a good requirement in
ISO/IEC/IEEE 29148, so far in two ways: a rule-based check that runs each time the document is built, and an independent review of
the whole document. The group's own review is still to be recorded (see the *Decision* column of Appendix A).

- **Nec. — necessary:** the requirement traces to a feature and is realised by a use case (NFRs: classified by an ISO/IEC 25010:2023 characteristic).
- **Unamb. — unambiguous:** the statement contains none of the vague or weak words on the check's list (for example *fast*, *easy*,
  *appropriate*, *etc.*, *and/or*, *should*, *may*), **and** the independent review found no remaining ambiguity. The ambiguities it did
  find are listed below with their corrections.
- **Compl. — complete:** priority, acceptance criterion (or target) and verification (or measurement) are present, nothing is left open, and every referenced ID exists.
- **Sing. — singular:** one sentence with exactly one "shall", stating one capability. **(✓)** means *partly singular*: the
  requirement joins two operations or objects that belong to one user capability. We accept this knowingly, because we limited the
  project to eight functional requirements; the remark names the capability and the use case that describes its steps.
- **Feas. — feasible:** achievable with the constraints DC1–DC8 in the available time. This cannot be checked mechanically; ✓ means
  that the independent review found no feasibility problem.
- **Verif. — verifiable:** a verification method and an observable acceptance criterion (NFRs: a numeric target and a measurement method).

**Defects found by the independent review and corrected in this version:**

1. *Contradiction — checkout race.* With "stock checked, then payment, then order", ten buyers of the last unit could all be charged
   while only one order was created. BR5 now holds the stock during the payment request, so the other nine are refused *before*
   payment; NFR3 and UC5 were changed to match.
2. *Contradiction — cart rule.* BR3 said a cart line is "never more than the stock", yet checkout must handle stock that ran out later.
   BR3 now applies the limit when a line is added or changed; BR5 handles the later shortage.
3. *Ambiguity.* FR3 did not say whether *all* search words must match, or from which stock level "Only n left" appears; FR1 did not say
   that the email check ignores letter case; BR2 did not define the subtotal, and its 10 % tax produced half-cents, against BR1. All are
   now stated (BR2 gives the tax as a whole-cent formula).
4. *Acceptance criteria that tested less or more than the statement.* FR3 did not test the category and price filters; FR5 did not test
   the 75.00 boundary or the rounding (74.95 → tax 7.50 is now a case); FR6 did not test cancelling a PACKED order; FR8 did not test a
   CANCELLED order and checked FR6's history instead; FR4 relied on an unstated "one line per variant" rule (now in BR3); FR7 did not
   test the unique SKU. Each is corrected.
5. *Gaps.* Admin accounts and categories had no way to be created (now AS6: set-up data); a deactivated product left in a cart is now
   refused at checkout (BR5); the old assumption about erasing data had no requirement behind it and now says account deletion is out
   of scope (AS5).
6. *Over-claims and inconsistencies.* This appendix claimed a group review that has not happened yet, and ticked FR3, FR6 and FR7 as
   fully singular; NFR6 and NFR7 named different page sets; NFR1 did not name the test machine; NFR8 did not say which code it measures;
   DC7 had no "shall". All corrected.

<!-- gen:validation-table -->

# Appendix C — Diagram critiques

The brief asks for a short critique of every AI-generated diagram: what was wrong or missing, what was corrected, and why the final
version is right. The diagrams were drafted with an AI assistant (Appendix A), then checked by rendering and inspecting every figure
and by an independent review against the brief, the requirements and UML 2.5.1. The findings below are the real ones from those
checks, including those from the earlier, larger draft that still apply; a finding that was not fixed says so.

## C.1 Figure 1 — System context diagram

| What was wrong or missing | Correction | Why the final version is right |
|---------------------------------------|---------------------------------------|---------------------------------------|
| An early version was captioned "UML component diagram" although it uses actors and labelled links and no interfaces (review of the larger draft). | Captioned "system context diagram drawn with UML actors and components"; §2.1 describes what is exchanged, not interfaces. | The caption claims no more than the notation shows; a context view only needs the boundary, the users and the external systems. |
| The customer and admin links did not mention logging in or finding products, so the figure under-stated what they do (review). | Labels completed. | Every use case of Figure 2 is reflected on the matching link. |
| The payment gateway is a component here but an actor in Figure 2, without explanation (review). | Explained in §6.2: here it is a system the shop exchanges data with, there it is a role in a use case. | Both views are valid UML for their purpose and the reader is told why they differ. |

**Group review:** ☐ reviewed by the group — our own comments: …

## C.2 Figure 2 — Use case diagram

| What was wrong or missing | Correction | Why the final version is right |
|---------------------------------------|---------------------------------------|---------------------------------------|
| The larger draft had 19 use cases and needed two diagram views; after the group cut the scope to eight requirements, those views were out of date (scope decision). | Redrawn as one diagram with eight use cases, one per functional requirement. | The diagram fits one page and has the same scope as Section 3. |
| UC2 and UC3 each had two primary actors, which in UML leaves open whether both take part (review). | Abstract actors *Shopper* (Guest, Customer) and *Registered user* (Customer, Admin) with generalisation. | Each use case now has one primary actor; inheritance shows who may use it. |
| Not fixed: the automatic layout does not show the use cases in numeric order. | — | The numbers identify the use cases; order on the page has no meaning in UML. |

**Group review:** ☐ reviewed by the group — our own comments: …

## C.3 Figure 3 — Domain model

| What was wrong or missing | Correction | Why the final version is right |
|---------------------------------------|---------------------------------------|---------------------------------------|
| In the larger draft, `{unique}` marked identifiers and `{1..10}` was used as a constraint — neither is valid UML for that purpose (review). | `{id}` for identifiers; limits written as Boolean constraints such as `{quantity >= 1 and quantity <= 10}`. | Valid UML 2.5.1 property notation. |
| *User* had no password attribute although FR1, FR2 and NFR4 depend on one (review). | *passwordHash* added. | The model holds the data the requirements need, and only the hash (NFR4). |
| Derived values (*status*, the amounts) were shown as ordinary attributes, and several rules were missing: one variant per size and colour, one cart line per variant, only customers own carts and orders, the payment amount equals the order total (review). | Derived attributes marked with `/` and their rules given in a note; the missing rules added as constraints. | The diagram shows what is stored, what is calculated and which combinations are allowed. |
| Role names crowded each other at *User* and *Variant* ("owner 1 customer 1", "variant 1 variant 1"), and five associations had no name (review); a link from *StatusChange* to *User* that no requirement needed made two labels overlap (rendering check). | Associations named (*owns*, *places*, *refers to*, *copied from*, *has history*, *paid by*); role names dropped; the unneeded link removed. | Every association can be read in words, no labels overlap, and nothing is modelled without a requirement. |
| At portrait page width the text would print at about 6 pt (rendering check). | Figure 3 is on a landscape page. | Readable on paper and zoomable in the PDF. |

**Group review:** ☐ reviewed by the group — our own comments: …

# Appendix D — Diagram source code

The diagrams are written in PlantUML (UML 2.5.1 notation) and rendered locally. `_style.iuml` sets the common look; `_project.iuml`
holds the shop name and is generated from the project settings.

<!-- gen:diagram-sources D01-context D02-use-cases D03-domain-model -->
