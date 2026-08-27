from fastapi import APIRouter
from app.schemas.prediction import PredictionRequest, PredictionResponse
from app.services.preprocessing import prepare_data
from app.services.inference import predict_price

router = APIRouter()

@router.get("/health")
def health_check():
    return {"status": "ok"}

@router.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest):
    df = prepare_data(request)
    price = predict_price(df)
    return PredictionResponse(predicted_price=price)