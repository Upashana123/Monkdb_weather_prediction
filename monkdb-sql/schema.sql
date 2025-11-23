CREATE TABLE IF NOT EXISTS weather_timeseries (
    ts TIMESTAMPTZ NOT NULL,
    temperature DOUBLE PRECISION,
    humidity DOUBLE PRECISION,
    wind_speed DOUBLE PRECISION
);

SELECT create_hypertable (
        'weather_timeseries', 'ts', if_not_exists => TRUE
    );