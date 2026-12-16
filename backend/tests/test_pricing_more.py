import pytest

from app.domain.pricing import Line, totals


@pytest.mark.req("FR5")
def test_free_shipping_order_total() -> None:
    t = totals([Line(8000, 1)])
    assert (t.subtotal_cents, t.shipping_cents, t.tax_cents, t.total_cents) == (8000, 0, 800, 8800)


@pytest.mark.req("FR5")
def test_several_lines_add_up() -> None:
    t = totals([Line(1999, 3), Line(1, 1)])
    assert (t.subtotal_cents, t.tax_cents, t.total_cents) == (5998, 600, 7098)
