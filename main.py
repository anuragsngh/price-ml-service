from fastapi import FastAPI
from predict import predict_price

app = FastAPI()

@app.post("/predict")
def predict(data: dict):
    history = data.get("priceHistory", [])
    forecast = predict_price(history)

    return {
        "forecast": forecast
    }
