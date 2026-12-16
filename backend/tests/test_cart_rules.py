import pytest

from app.domain.cart_rules import check_quantity


@pytest.mark.req("FR4")
@pytest.mark.parametrize("quantity", [1, 10])
def test_quantity_inside_limits_is_accepted(quantity: int) -> None:
    check_quantity(quantity, stock=10)


@pytest.mark.req("FR4")
@pytest.mark.parametrize(("quantity", "stock"), [(0, 5), (11, 20), (3, 2)])
def test_quantity_outside_limits_or_above_stock_is_refused(quantity: int, stock: int) -> None:
    with pytest.raises(ValueError):
        check_quantity(quantity, stock)
