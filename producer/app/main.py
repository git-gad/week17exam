from fastapi import FastAPI, Depends, status
from app.mongo_conn import get_db, ping_db_health, retrieve_docs
import json
import os
from app.kafka_pub import publish_order


COLLECTION = 'my_coll'
FILE_PATH = './app/suspicious_customers_orders.json'

app = FastAPI()


async def lifespan(app: FastAPI):

    ping_db_health()
    db = get_db()

    if db[COLLECTION].count_documents({}) == 0:
        if os.path.exists(FILE_PATH):
            with open(FILE_PATH) as file:
                data = json.load(file)
                db[COLLECTION].insert_many(data)
        else:
            print('Data file not found')

    yield


app = FastAPI(lifespan=lifespan)


@app.get('/')
def root():
    return {
        'mess': 'ok'
    }
    
@app.post('/publish', status_code=status.HTTP_201_CREATED)
def publish_orders_from_mongo(db=Depends(get_db)):
    docs = retrieve_docs(db[COLLECTION])
    response = publish_order(docs)
    return response
    