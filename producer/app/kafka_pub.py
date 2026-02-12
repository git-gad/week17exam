from confluent_kafka import Producer
from fastapi import HTTPException
import json


producer_conf = {
    'bootstrap.servers': 'kafka:9092'
}

producer = Producer(producer_conf)


def delivery_report(err, msg):
    if err:
        print(f'Delivery failed: {err}')
    
    else:
        print(f'Message delivered to {msg.topic}')


from bson import encode

def publish_order(orders):
    try:
        for doc in orders:
            producer.produce(
                topic='orders',
                value=encode(doc),
                callback=delivery_report
            )
            producer.poll(0)
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f'Kafka error: {str(e)}'
        )
        
    return {
        "status": "accepted",
        "message": "orders published to kafka"
    }
    