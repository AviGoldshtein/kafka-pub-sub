from fastapi import FastAPI
from manager import Manager
from helpers import convert_bson_types


app = FastAPI()

manager = Manager()

@app.get("/consume")
def consume():
    """consume events from the kafka server"""
    return manager.consume()

@app.get("/all_data")
def get_collection_data():
    """return the hole collection data linked to the server"""
    return convert_bson_types(manager.get_collection_data())