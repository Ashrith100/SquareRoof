from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "SquareRoof backend is running"}


class EstimateRequest(BaseModel):
    address: str
    roof_area_sqft: float


class EstimateResponse(BaseModel):
    address: str
    roof_area_sqft: float
    estimated_value: float
    price_per_sqft: float


@app.post("/estimate", response_model=EstimateResponse)
def estimate_value(req: EstimateRequest):
    # Temporary fake model: value = area * $200/sqft
    price_per_sqft = 200.0
    estimated_value = req.roof_area_sqft * price_per_sqft

    return EstimateResponse(
        address=req.address,
        roof_area_sqft=req.roof_area_sqft,
        estimated_value=estimated_value,
        price_per_sqft=price_per_sqft,
    )
@app.get("/estimate_simple")
def estimate_simple(roof_area_sqft: float):
    """
    Quick test endpoint using a query parameter.
    Example:
    http://127.0.0.1:8000/estimate_simple?roof_area_sqft=1500
    """
    price_per_sqft = 200.0
    estimated_value = roof_area_sqft * price_per_sqft

    return {
        "roof_area_sqft": roof_area_sqft,
        "price_per_sqft": price_per_sqft,
        "estimated_value": estimated_value,
    }
