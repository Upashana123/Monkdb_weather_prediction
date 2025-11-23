import pandas as pd
from config.connection import get_connection
from statsmodels.tsa.arima.model import ARIMA

def predict_next_days(days=3):
    conn = get_connection()
    cur = conn.cursor()

    # fetch historical temperature
    cur.execute("""
        SELECT ts, temperature
        FROM weather_timeseries
        ORDER BY ts
    """)

    rows = cur.fetchall()
    cur.close()
    conn.close()

    df = pd.DataFrame(rows, columns=["ts", "temperature"])
    df.set_index("ts", inplace=True)

    # build ARIMA model
    model = ARIMA(df["temperature"], order=(5,1,0))
    model_fit = model.fit()

    forecast = model_fit.forecast(steps=days)
    print(f"Predicted next {days} days temperature (°C):\n")
    print(forecast)

if __name__ == "__main__":
    predict_next_days(days=3)
