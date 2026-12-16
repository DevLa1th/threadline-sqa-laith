"""DEMO for SQA Phase 2 (IM5): a copy-paste of pricing.py, so the duplicated-lines condition of the gate fails."""

from dataclasses import dataclass

SHIPPING_FEE_CENTS = 500
FREE_SHIPPING_FROM_CENTS = 7500
TAX_PERCENT = 10


@dataclass(frozen=True)
class Line:
    unit_price_cents: int
    quantity: int


@dataclass(frozen=True)
class Totals:
    subtotal_cents: int
    shipping_cents: int
    tax_cents: int
    total_cents: int


def subtotal(lines: list[Line]) -> int:
    return sum(line.unit_price_cents * line.quantity for line in lines)


def shipping(subtotal_cents: int) -> int:
    return 0 if subtotal_cents >= FREE_SHIPPING_FROM_CENTS else SHIPPING_FEE_CENTS


def tax(subtotal_cents: int) -> int:
    # 10 % rounded half-up to the cent, in integers: (s * 10 + 50) // 100
    return (subtotal_cents * TAX_PERCENT + 50) // 100


def totals(lines: list[Line]) -> Totals:
    if not lines:
        raise ValueError("an order needs at least one line")
    for line in lines:
        if line.unit_price_cents < 0 or line.quantity < 1:
            raise ValueError("price must be >= 0 and quantity >= 1")
    s = subtotal(lines)
    ship = shipping(s)
    t = tax(s)
    return Totals(s, ship, t, s + ship + t)
