import pytest

from app.domain.pricing_copy import Line, totals


@pytest.mark.req("FR5")
def test_copy_gives_the_same_totals() -> None:
    t = totals([Line(8000, 1)])
    assert (t.subtotal_cents, t.shipping_cents, t.tax_cents, t.total_cents) == (8000, 0, 800, 8800)


@pytest.mark.req("FR5")
def test_copy_refuses_empty_order() -> None:
    with pytest.raises(ValueError):
        totals([])
