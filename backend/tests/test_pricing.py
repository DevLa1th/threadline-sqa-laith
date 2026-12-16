import pytest

from app.domain.pricing import Line, shipping, tax, totals


@pytest.mark.req("FR5")
def test_total_is_subtotal_plus_shipping_plus_tax() -> None:
    t = totals([Line(2000, 2), Line(1500, 1)])  # 55.00
    assert (t.subtotal_cents, t.shipping_cents, t.tax_cents, t.total_cents) == (5500, 500, 550, 6550)


@pytest.mark.req("FR5")
@pytest.mark.parametrize(("subtotal", "fee"), [(7499, 500), (7500, 0), (7501, 0)])
def test_free_shipping_boundary(subtotal: int, fee: int) -> None:
    assert shipping(subtotal) == fee


@pytest.mark.req("FR5")
@pytest.mark.parametrize(("subtotal", "expected"), [(4, 0), (5, 1), (14, 1), (15, 2), (1999, 200)])
def test_tax_rounds_half_up_to_the_cent(subtotal: int, expected: int) -> None:
    assert tax(subtotal) == expected


@pytest.mark.req("FR5")
@pytest.mark.parametrize("lines", [[], [Line(100, 0)], [Line(-1, 1)]])
def test_invalid_orders_are_refused(lines: list[Line]) -> None:
    with pytest.raises(ValueError):
        totals(lines)
