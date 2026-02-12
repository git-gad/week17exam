from confluent_kafka import Consumer


KAFKA_BOOTSTRAP = 'kafka:9092'
TOPIC = 'orders'


conf = {
    'bootstrap.servers': KAFKA_BOOTSTRAP,
    'group.id': 'user-service',
    'auto.offset.reset': 'earliest'
}

consumer = Consumer(conf)

consumer.subscribe([TOPIC])
