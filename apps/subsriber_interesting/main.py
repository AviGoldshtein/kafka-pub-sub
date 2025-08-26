from fastapi import FastAPI
from manager import Manager
from helpers import convert_bson_types
import threading


app = FastAPI()

manager = Manager()

@app.get("/consume")
def consume():
    """start consuming events from the kafka server"""
    t = threading.Thread(target=manager.consume, daemon=True)
    t.start()
    return {"msg": "started listening"}

@app.get("/all_data")
def get_collection_data():
    """return the hole collection data linked to the server"""
    return convert_bson_types(manager.get_collection_data())