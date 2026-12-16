# Study notes — Document 02 (Design)

Short answers in your own words are better than these. Each answer names the place that proves it.
Discussion 1 is individual and covers analysis **and** design, so both members must be able to explain every figure.

**Laith's individual document** (`docs/sad/02-individual-laith.md`) is shorter and has its own numbers: style and components = Section 1,
sequences and order states = Section 2, screens = Section 3. Figures there: 1 components, 2 check access, 3 order states (here 6), 4 checkout
(also 4 here), 5 navigation (here 7).

| # | Question | Short answer | Where |
|---|---|---|---|
| 1 | What is your architectural style? | Client–server; the server is one program split into layers and components (layered modular monolith) | §4.1, AD1 |
| 2 | Why not microservices? | Checkout changes cart, stock, payment and order together. In one program that is one database transaction; across services it is not | AD1 |
| 3 | What does each layer do? | Web App shows, API receives and checks access, services hold the use cases, Pricing calculates, Payment simulates, Data Access stores | §4.2 |
| 4 | What is the circle in Figure 1? | An interface the component provides. The dashed arrow shows who requires it | Figure 1 |
| 5 | Why is there an interface in front of payment? | To replace the simulator later without changing checkout, and to force 'approve' or 'decline' in tests | AD7 |
| 6 | How can the last item not be sold twice? | Checkout locks the variant's row before the payment. The others wait, then see stock 0 and are refused before paying | §5.3, AD4 |
| 7 | What if the payment is declined? | Roll back: the lock is released and nothing has changed | Figure 4 |
| 8 | What if the customer clicks "Pay" twice? | The button is switched off; if a second request still arrives, the cart is locked, then empty, so there is no second payment | §5.3 |
| 9 | What is the weak point of locking during payment? | Other buyers of that variant wait. Fine for a simulator that answers at once; a slow real provider needs stock reservations with an expiry time | AD4 |
| 10 | What do `alt`, `opt` and `ref` mean? | `alt`: one of several branches; `opt`: happens only if the condition is true; `ref`: another diagram is used here (Figure 2) | Figures 2–5 |
| 11 | Solid and dashed arrows in a sequence diagram? | Solid = call, dashed = reply | §5 |
| 12 | Why a cache, and how do you avoid old results? | For search speed (NFR1). Results are stored under a catalogue version; saving a product raises it. If indexes alone are fast enough, we remove the cache | AD5 |
| 13 | Is search under 2 seconds? | Not measured yet. It is a target; the load test will show it | §1, AD5 |
| 14 | How do you stop a customer from using admin functions? | The server checks session and role for every protected request; hiding a button is not enough | Figure 2, AD6 |
| 15 | Why a cookie session and not a JWT? | Page scripts cannot read an HttpOnly cookie, and the role is read from the database on every request, so it is always current | AD6 |
| 16 | Why are PAID and PACKED inside one state? | Cancelling is allowed in both, so one arrow from the group is enough | Figure 6 |
| 17 | Why is there no "unpaid" or "pending" order? | BR5: an order is created only when the payment is approved | §6 |
| 18 | What happens on DELIVERED → PACKED? | There is no such arrow, so it is refused and nothing changes | Figure 6 |
| 19 | Difference between a viewpoint and a view? | The viewpoint is the rule (which concerns, which kind of model); the view is the result for our system | §3 |
| 20 | Stakeholder and concern: one example? | The shop owner (SH3) is concerned that the last item is not sold twice (CN2); the interaction view and AD4 answer it | §2 |
| 21 | Why does one component have no SQL rule, e.g. Cart? | Only Data Access contains SQL, so the rules can be tested without a database | AD3 |
| 22 | Two things change the stock: orders and the admin. How do they not collide? | Both lock the variant. The admin's form also sends the stock it showed; if an item was sold meanwhile, the save is refused | §5.5 |
| 23 | What would you change? | Give your own answer. Ideas: add logging out (Document 01 has no requirement for it), measure before adding the cache | — |

**Suggested split for explaining (change it if you worked differently).** Laith: §1–4 and §8 AD1–AD4. Waleed: §5–7 and §8 AD5–AD9.
Each still reads everything.
