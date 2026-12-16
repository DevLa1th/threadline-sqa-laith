"""Cart line rule (BR3): quantity 1 to 10 and never more than the stock."""

MIN_QUANTITY = 1
MAX_QUANTITY = 10


def check_quantity(quantity: int, stock: int) -> None:
    """Raise ValueError when a line with this quantity may not be added or changed."""
    if quantity < MIN_QUANTITY or quantity > MAX_QUANTITY:
        raise ValueError(f"quantity must be {MIN_QUANTITY} to {MAX_QUANTITY}")
    if quantity > stock:
        raise ValueError("not enough stock")
