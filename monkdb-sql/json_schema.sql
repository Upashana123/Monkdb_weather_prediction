CREATE TABLE IF NOT EXISTS raw_weather_json (
    id SERIAL PRIMARY KEY,
    city TEXT,
    data JSONB
);