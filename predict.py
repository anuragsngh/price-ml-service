import pandas as pd
from prophet import Prophet

def predict_price(price_history):
    if len(price_history) < 5:
        return None

    df = pd.DataFrame(price_history)
    df.rename(columns={"date": "ds", "price": "y"}, inplace=True)

    model = Prophet()
    model.fit(df)

    future = model.make_future_dataframe(periods=7)
    forecast = model.predict(future)

    result = forecast.tail(7)[["ds", "yhat"]]
    return result.to_dict(orient="records")
