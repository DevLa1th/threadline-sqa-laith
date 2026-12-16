"""HTTP entry point. Routers only translate HTTP to domain calls (no business logic here)."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.domain import pricing

app = FastAPI(title="Threadline API", version="0.1.0")


class LineIn(BaseModel):
    unit_price_cents: int = Field(ge=0)
    quantity: int = Field(ge=1, le=10)


class QuoteIn(BaseModel):
    lines: list[LineIn]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/v1/quote")
def quote(body: QuoteIn) -> pricing.Totals:
    try:
        return pricing.totals([pricing.Line(**line.model_dump()) for line in body.lines])
    except ValueError as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
