---
title: "Document 01 — Analysis"
subtitle: "{{shop_name}} online clothing shop — {{sad_name}} ({{sad_code}}), Project Phase 1"
author: "Group: {{team_list}}"
date: "{{doc01_status_line}}"
lang: en-GB
---

# 1 Introduction

**Purpose.** This document specifies *what* {{shop_name}} must do: its requirements, quality properties, constraints, use cases and
domain model. How it is built is the subject of Document 02.

**Scope.** {{shop_name}} is a web-based online shop for clothing. To fit one semester, the first release has six functions and eight
functional requirements. Real payments, guest checkout, wishlist, reviews, discount codes, notifications and mobile apps are out of scope.

**Definitions.** *Variant* — one size–colour combination of a product, with its own SKU (stock-keeping unit) and stock. *Shopper* — a
guest or a customer who finds products. *Order status* — PAID, PACKED, SHIPPED, DELIVERED or CANCELLED. *BR / DC / UC* — business rule,
design constraint, use case. *Priority* — MoSCoW (Must, Should, Could). *p95* — 95 % of measured values are at or below the target.

**References.** ISO/IEC/IEEE 29148:2018 (requirements engineering); ISO/IEC 25010:2023 (product quality model); OMG UML 2.5.1;
W3C WCAG 2.2; course brief "Software Design Project — Phase 1: Analysis" ({{sad_code}}). The outline is adapted from ISO/IEC/IEEE 29148
for teaching and does not claim formal compliance.

# 2 System overview

**Product perspective.** A new, self-contained web system used through a browser. Its only external system is a payment gateway,
which is simulated in this project (BR7).

**Users.** *Guest* — finds and views products, registers. *Customer* — uses the cart, checks out, follows and cancels orders.
*Admin* — maintains the catalogue and stock and updates order status.

**Main features.**

<!-- gen:features -->

# 3 Functional requirements

Each requirement has one "shall", is verifiable by test (T) and is realised by one use case (Section 6). Business rules (BR) state the
shop's policies once. The check of each requirement against the ISO/IEC/IEEE 29148 characteristics is in Appendix B.

<!-- gen:business-rules -->

<!-- gen:fr-compact -->

# 4 Non-functional properties

<!-- gen:nfr-compact -->

# 5 Design constraints

<!-- gen:dc-compact -->

# 6 Use case model

![Figure 1 — Use case diagram (UML 2.5.1). *Shopper* and *Registered user* are abstract actors.](../diagrams/out/D02-use-cases.png){width=10cm}

<!-- gen:uc-short -->

# 7 Domain model

Figure 2 shows the classes with their attributes and associations (no operations). `{id}` marks an identifying attribute and `/` a
derived one.

[[LANDSCAPE-START]]

![Figure 2 — Domain class diagram (UML 2.5.1)](../diagrams/out/D03-domain-model.png){width=100%}

[[LANDSCAPE-END]]

# Appendix A — AI-use log

We used an AI assistant (Claude) to help prepare this document, as the course allows. Every prompt is recorded below in the course
template; *pending* means the group had not yet recorded its decision when this version was built.

<!-- gen:ailog sad -->

# Appendix B — Validation table

Each requirement checked against the six ISO/IEC/IEEE 29148 characteristics: **Nec.** necessary · **Unamb.** unambiguous · **Compl.**
complete · **Sing.** singular · **Feas.** feasible · **Verif.** verifiable. **(✓)** = partly singular: two operations of one capability
kept together because we limited the scope to eight requirements.

<!-- gen:validation-table -->

# Appendix C — Diagram critiques

| Figure | What was wrong or missing | What we corrected | Why the final version is right |
|---------|-------------------------------|-------------------------------|-------------------------------|
| 1 Use cases | The first draft had 19 use cases in two diagram views; after we cut the scope to eight requirements it no longer matched. | Redrawn as one diagram with one use case per requirement. | Same scope as Section 3; fits one page. |
| 1 Use cases | "Find products" and "Log in" each had two primary actors, which is ambiguous in UML. | Abstract actors *Shopper* (Guest, Customer) and *Registered user* (Customer, Admin) with generalisation. | Each use case has one primary actor; inheritance shows who may use it. |
| 1 Use cases | Not fixed: the automatic layout does not order the use cases by number. | — | Order on the page has no meaning in UML; the IDs identify them. |
| 2 Domain | `{unique}` was used for identifiers and `{1..10}` as a constraint — not valid UML for that purpose. | `{id}` and Boolean constraints such as `{quantity >= 1 and quantity <= 10}`. | Valid UML 2.5.1 property notation. |
| 2 Domain | *User* had no password attribute, although FR1, FR2 and NFR4 need one. | *passwordHash* added. | The model holds the data the requirements need, and only the hash. |
| 2 Domain | Derived values were shown as normal attributes, and some rules were missing (one variant per size and colour, one cart line per variant, payment amount = order total). | Derived attributes marked with `/`; the rules added as constraints. | It is clear what is stored, what is calculated and what is allowed. |
| 2 Domain | Crowded role labels and an unneeded *StatusChange–User* link made labels overlap. | Associations named; the link removed. | Every association reads in words and nothing is modelled without a requirement. |

Table: Diagram critiques
