CREATE TABLE IF NOT EXISTS weather_vectors (
    id SERIAL PRIMARY KEY,
    city TEXT,
    vector VECTOR (3)
);