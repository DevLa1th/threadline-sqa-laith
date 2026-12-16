# Study notes — Document 01 (Analysis)

For Discussion 1 (week 7, individual: analysis and design) and the week-10 defense. These are **prepared answers to check your
understanding, not a script**: say them in your own words and open the section named in brackets when you answer.

## Scope and requirements

**1. What does the system do, in two sentences?** An online clothing shop where visitors find products and registered customers
keep a cart, check out with a demo payment and follow or cancel their orders. Admins maintain products and stock and move orders
through their statuses. [§1.2]

**2. Why only six functions and eight functional requirements?** The brief asks for at least six; we chose the smallest set that
still makes a complete shop (account → find → cart → pay → follow order, plus administration) so that we can design, build and test
it properly in one semester. Wishlist, reviews, discount codes and notifications are explicitly out of scope. [§1.2, §2.6]

**3. Why does each FR cover a whole capability, and is that still "singular"?** ISO/IEC/IEEE 29148 asks for one capability per
requirement. FR4 is the single capability "keep a cart"; add, change and remove are its operations, described in UC4. Each FR has one
"shall", one use case and one acceptance criterion. Be honest about the limit: FR3, FR6 and FR7 join two operations or objects, so
Appendix B marks them **(✓) partly singular** — a trade-off we accepted to stay at eight requirements. [§1.5, Appendix B]

**4. FR vs NFR — give one of each.** FR5: the customer can check out and pay (a behaviour). NFR2: shipping, tax and total are exact to
the cent in 100 % of ≥ 200 generated orders (a measurable quality of that behaviour). [§3.5, §4.1]

**5. Name the six 29148 characteristics.** Necessary, unambiguous, complete, singular, feasible, verifiable. Five are checked by a rule
each time we build; feasibility needs human judgement. [Appendix B]

**6. How is NFR1 measured?** A load test (k6) with 20 virtual users on a seeded catalogue of 1,000 products; 95 % of searches must
return within 2 s — the professor's own example of a measurable target. [§4.1]

**7. Why "Interaction capability" and "Flexibility"?** They are the ISO/IEC 25010:2023 names (Usability and Portability in 2011);
Safety is new in 2023. [§4]

**8. Why are Compatibility and Safety not covered?** Compatibility: the only external exchange is with the simulated payment gateway,
verified through FR5. Safety: the shop controls no physical equipment, so no failure can harm people or property. Both decisions are
written under the coverage table. [§4.2]

**9. Why is "Python" a constraint and not a requirement?** It is imposed on us by the course (the Phase 2 brief says the designs are
coded and tested in Python), not needed by users; it limits the design. [§5, DC1]

## Business rules worth knowing by heart

**10. Compute the totals.** Subtotal 60.00 → shipping 5.00, tax 6.00, total 71.00. Subtotal 74.95 → shipping 5.00 (below 75.00),
tax 7.495 rounded half-up to 7.50, total 87.45. Subtotal 75.00 → shipping 0.00, tax 7.50, total 82.50. In cents the tax is
(subtotal × 10 + 50) div 100, so no half-cent is ever stored (BR1). [BR2, FR5]

**11. When is an order created and stock decreased — and why hold the stock first?** Checkout holds the stock of every line while it
asks for payment; only if the payment is approved is the order created and the stock decreased, in one atomic step (BR5). Without the
hold, ten customers could each be charged for the last unit while only one gets an order — the review found exactly that race in our
draft. With it, the other nine are refused *before* payment (NFR3). [§3.1]

**12. Order lifecycle — who does what?** PAID → PACKED → SHIPPED → DELIVERED, moved only by an admin (BR6, FR8). The customer may
cancel while PAID or PACKED; that restores stock and marks the payment as refunded (FR6).

**13. Why a demo payment?** No budget, no legal basis for card data, and keeping card data out keeps us outside PCI DSS (DC6, BR7). The
gateway is behind an interface, so a real one could replace the simulator.

**14. Why can't guests use the cart?** To keep the scope small: no guest cart to store or merge at login (BR4). Guests can still find
and view every product.

## Use case model

**15. How do use cases relate to the FRs?** One use case per FR (UC1–UC8 ↔ FR1–FR8), so both have the same scope; this is checked
automatically. [§6.2, §6.4]

**16. Why is the Payment Gateway a secondary actor?** The system starts the interaction with it during checkout; it never starts a use
case itself. [§6.1, Figure 2]

**17. What are Shopper and Registered user?** Abstract actors (names in italics) — nobody is "just a Shopper". Guest and Customer
specialise Shopper, so both may find products (UC3); Customer and Admin specialise Registered user, so both log in (UC2). This gives
each use case one primary actor instead of two. [§6.2, Figure 2]

**17a. What do "/" and {id} mean in the domain model?** "/" marks a derived attribute (e.g. */total* is calculated by BR2, */status*
comes from the latest StatusChange); {id} marks the attribute that identifies an object (email, SKU, order number). [§7.1]

## Domain model

**18. Why is Variant a separate class?** Each size–colour combination has its own SKU and stock (BR3); the cart and orders must refer to
exactly what was bought. [§7.1, Figure 3]

**19. Why does every Order have exactly one Payment?** An order is created only when its payment is approved (BR5); cancelling marks
that payment as refunded (BR6).

**20. Why does OrderLine copy name, SKU and price?** So later catalogue changes never alter a past order. [Figure 3 note]

**21. Composition or association — one of each.** Order ◆— OrderLine is composition (a line cannot exist without its order).
Category — Product is a plain association (both exist independently).

**22. Why no operations and no arrowheads?** The brief asks for attributes and associations only; operations and navigability are
design decisions for Documents 02 and 03.

## Process and AI

**23. How does this connect to the quality-assurance course?** Same IDs: each NFR becomes a quality objective with a metric and a tool
setting (e.g. NFR8 → coverage ≥ 80 % in the SonarQube quality gate), and later every FR must have a passing test.

**24. What did the AI get wrong, and what did *you* change?** *Answer personally* from Appendices A–C, only with changes you actually made
or decided — including the decision to cut the first draft (94 requirements) down to eight.
