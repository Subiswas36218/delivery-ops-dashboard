import json
import redis
from kafka import KafkaConsumer
from ml.inference import predict_delay
from database.db_writer import insert_event, update_city_metrics

# Redis connection
r = redis.Redis(host='localhost', port=6379, decode_responses=True)

# Kafka consumer
consumer = KafkaConsumer(
    'delivery_events',
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda m: json.loads(m.decode('utf-8'))
)

# Store metrics
city_metrics = {}

print("🚀 Streaming started...")

for message in consumer:
    event = message.value

    # 🤖 ML Prediction
    event = predict_delay(event)

    city = event["city"]

    if city not in city_metrics:
        city_metrics[city] = {
            "deliveries": 0,
            "total_delay": 0,
            "avg_delay": 0
        }

    # ✅ Update metrics
    if event["status"] == "DELIVERED":
        city_metrics[city]["deliveries"] += 1

    city_metrics[city]["total_delay"] += event["predicted_delay"]

    city_metrics[city]["avg_delay"] = (
        city_metrics[city]["total_delay"] /
        max(city_metrics[city]["deliveries"], 1)
    )

    # 💾 Store in PostgreSQL
    try:
        insert_event(event)
        update_city_metrics(city_metrics)
    except Exception as e:
        print("DB Error:", e)

    # ⚡ Store in Redis (real-time dashboard)
    r.set("latest_metrics", json.dumps(city_metrics))

    print("✅ Processed:", event)