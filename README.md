🌦️ MonkDB Weather Analytics & Prediction
Author: Upashana Chatterjee

This project demonstrates weather data ingestion, timeseries storage, daily analytics, and temperature prediction using MonkDB (PostgreSQL + Timescale extension) and Python — without any APIs.

It includes:

✔ Historical CSV loading
✔ Timeseries database schema
✔ Daily aggregated summaries
✔ ARIMA-based temperature forecasting
✔ Fully automated setup script

📁 Project Structure
monkdb-weather/
│
├── documentation/
│   ├── load_csv_to_timeseries.py
│   ├── weather_daily_summary.py
│   ├── weather_prediction.py
│
├── monkdb-sql/
│   ├── schema.sql
│   ├── vector_schema.sql
│   └── json_schema.sql
│
├── scripts/
│   └── get_started.sh
│
├── config/
│   └── connection.py
│
└── data/
    └── kolkata_weather.csv

⚙️ 1. Database Configuration

The connection file uses MonkDB’s PostgreSQL layer.

config/connection.py
import psycopg2
import os

def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", "5432"),
        database=os.getenv("DB_NAME", "monkdb"),
        user=os.getenv("DB_USER", "misti"),
        password=os.getenv("DB_PASSWORD", "misti@123")
    )

🗄️ 2. Timeseries Schema

Defines weather_timeseries as a hypertable in MonkDB.

monkdb-sql/schema.sql
CREATE TABLE IF NOT EXISTS weather_timeseries (
    ts TIMESTAMPTZ NOT NULL,
    temperature REAL,
    humidity REAL,
    pressure REAL,
    wind_speed REAL,
    rainfall REAL
);

SELECT create_hypertable('weather_timeseries', 'ts', if_not_exists => TRUE);

📥 3. Load CSV → Timeseries

Reads the CSV and inserts data into MonkDB.

documentation/load_csv_to_timeseries.py
import csv
from datetime import datetime
from config.connection import get_connection

CSV_FILE = "data/kolkata_weather.csv"

def load_csv():
    conn = get_connection()
    cur = conn.cursor()

    with open(CSV_FILE, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            cur.execute("""
                INSERT INTO weather_timeseries (ts, temperature, humidity, pressure, wind_speed, rainfall)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (
                datetime.fromisoformat(row["timestamp"]),
                float(row["temperature"]),
                float(row["humidity"]),
                float(row["pressure"]),
                float(row["wind_speed"]),
                float(row["rainfall"])
            ))

    conn.commit()
    cur.close()
    conn.close()
    print("CSV Loaded Successfully!")

if __name__ == "__main__":
    load_csv()

📊 4. Daily Summary Reporting

Generates daily averages, mins, max values.

documentation/weather_daily_summary.py
from config.connection import get_connection

def daily_summary():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 
            date(ts),
            AVG(temperature),
            MIN(temperature),
            MAX(temperature),
            AVG(humidity),
            AVG(pressure)
        FROM weather_timeseries
        GROUP BY date(ts)
        ORDER BY date(ts);
    """)

    rows = cur.fetchall()

    for r in rows:
        print(f"Date: {r[0]}, Avg Temp: {r[1]:.2f}, Min Temp: {r[2]:.2f}, Max Temp: {r[3]:.2f}")

    cur.close()
    conn.close()

if __name__ == "__main__":
    daily_summary()

🤖 5. Weather Prediction Using ARIMA

Predicts next 2–3 days temperature values.

documentation/weather_prediction.py
import pandas as pd
from config.connection import get_connection
from statsmodels.tsa.arima.model import ARIMA

def predict_next_days(days=3):
    conn = get_connection()
    cur = conn.cursor()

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

    model = ARIMA(df["temperature"], order=(5,1,0))
    model_fit = model.fit()

    forecast = model_fit.forecast(steps=days)
    print(f"Predicted next {days} days temperature (°C):\n")
    print(forecast)

if __name__ == "__main__":
    predict_next_days(days=3)

🚀 6. Auto-Run Script

Runs:
✔ CSV Load
✔ Summary
✔ Forecast

scripts/get_started.sh
#!/bin/bash

echo "Running MonkDB Weather Setup..."

python3 -m documentation.load_csv_to_timeseries
python3 -m documentation.weather_daily_summary
python3 -m documentation.weather_prediction

echo "All tasks completed!"


Make executable:

chmod +x scripts/get_started.sh

🧪 Running the Project
1. Navigate to project root
cd ~/monkdb_weather

2. Apply MonkDB SQL schema
psql -U misti -d monkdb -f monkdb-sql/schema.sql

3. Load data from CSV
python -m documentation.load_csv_to_timeseries

4. Get predictions
python -m documentation.weather_prediction

5. Run everything automatically
./scripts/get_started.sh

📄 Dataset (Kolkata Weather)

Sample CSV included in data/kolkata_weather.csv, containing:
timestamp, temperature, humidity, pressure, wind_speed, rainfall

👩‍💻 Author

Upashana Chatterjee
