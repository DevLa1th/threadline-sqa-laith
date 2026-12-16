import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health() -> None:
    assert client.get("/health").json() == {"status": "ok"}


@pytest.mark.req("FR5")
def test_quote_returns_totals_in_cents() -> None:
    r = client.post("/api/v1/quote", json={"lines": [{"unit_price_cents": 8000, "quantity": 1}]})
    assert r.status_code == 200
    assert r.json() == {"subtotal_cents": 8000, "shipping_cents": 0, "tax_cents": 800, "total_cents": 8800}


@pytest.mark.req("FR4")
def test_quote_refuses_eleven_pieces() -> None:
    r = client.post("/api/v1/quote", json={"lines": [{"unit_price_cents": 100, "quantity": 11}]})
    assert r.status_code == 422


@pytest.mark.req("FR5")
def test_quote_refuses_empty_order() -> None:
    assert client.post("/api/v1/quote", json={"lines": []}).status_code == 422
