import psycopg2
from psycopg2.extras import execute_values
from datetime import datetime

DB_CONFIG = {
    "dbname": "delivery",
    "user": "postgres",
    "password": "postgres",
    "host": "localhost"   # change to 'db' if using docker network
}


def get_connection():
    return psycopg2.connect(**DB_CONFIG)


# ✅ Insert raw streaming events
def insert_event(event):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO delivery_events (
            order_id, city, status, distance,
            traffic, weather, predicted_delay, event_time
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, to_timestamp(%s))
    """, (
        event["order_id"],
        event["city"],
        event["status"],
        event["distance"],
        event["traffic"],
        event["weather"],
        event.get("predicted_delay", 0),
        event["timestamp"]
    ))

    conn.commit()
    cur.close()
    conn.close()


# ✅ Update aggregated city metrics
def update_city_metrics(city_metrics):
    conn = get_connection()
    cur = conn.cursor()

    for city, data in city_metrics.items():
        cur.execute("""
            INSERT INTO city_metrics (city, total_deliveries, avg_predicted_delay)
            VALUES (%s, %s, %s)
            ON CONFLICT (city)
            DO UPDATE SET
                total_deliveries = EXCLUDED.total_deliveries,
                avg_predicted_delay = EXCLUDED.avg_predicted_delay,
                last_updated = CURRENT_TIMESTAMP;
        """, (
            city,
            data["deliveries"],
            data["avg_delay"]
        ))

    conn.commit()
    cur.close()
    conn.close()