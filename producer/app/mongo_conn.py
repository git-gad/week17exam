import pymongo
import os
from fastapi import HTTPException


MONGO_HOST = os.getenv("MONGO_HOST", "localhost")
MONGO_PORT = int(os.getenv("MONGO_PORT", 27017))
DATABASE = 'my_db'


client = pymongo.MongoClient(f"mongodb://{MONGO_HOST}:{MONGO_PORT}")


def get_db():
    return client[DATABASE]

def ping_db_health():
    try:
        client.admin.command("ping")
    except Exception as e:
        raise HTTPException(status_code=503, detail='db not available')
    
def retrieve_docs(coll):
    docs = coll.find()
    return docs