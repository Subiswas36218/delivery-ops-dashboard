CREATE TABLE IF NOT EXISTS delivery_events (
    order_id INT,
    city TEXT,
    status TEXT,
    distance FLOAT,
    traffic INT,
    weather INT,
    predicted_delay FLOAT,
    event_time TIMESTAMP
);

CREATE TABLE IF NOT EXISTS city_metrics (
    city TEXT PRIMARY KEY,
    total_deliveries INT,
    avg_predicted_delay FLOAT,
    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);