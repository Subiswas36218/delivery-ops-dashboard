from kafka import KafkaProducer
import json, time, random
from faker import Faker

producer = KafkaProducer(
    bootstrap_servers='127.0.0.1:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

fake = Faker()

while True:
    event = {
        "order_id": random.randint(1000, 9999),
        "city": fake.city(),
        "status": random.choice(["PLACED","SHIPPED","DELIVERED","DELAYED"]),
        "distance": random.uniform(1, 20),
        "traffic": random.randint(1, 5),
        "weather": random.randint(1, 3),
        "timestamp": time.time()
    }

    producer.send("delivery_events", event)
    print(event)
    time.sleep(1)