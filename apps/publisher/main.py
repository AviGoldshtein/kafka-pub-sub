from fastapi import FastAPI
from manager import Manager


app = FastAPI()

manager = Manager()

@app.get("/publish")
def publish():
    """publish data to a kafka server"""
    return manager.publish()