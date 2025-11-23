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
