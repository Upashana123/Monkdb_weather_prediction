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
