from pymongo import MongoClient
import os

class MsgDal:
    def __init__(self, collection_name="non_interesting"):
        self.db = None
        self.host = os.getenv("MONGO_HOST", "localhost")
        self.port = os.getenv("MONGO_PORT", 27017)
        self.user = os.getenv("MONGO_USER", "")
        self.password = os.getenv("MONGO_PASSWORD", "")
        self.database = os.getenv("MONGO_DATABASE", "mydb")
        self.collection_name = collection_name

    def get_collection_data(self):
        # uri = f"mongodb://{self.user}:{self.password}@{self.host}:{self.port}/{self.database}?authSource=admin"
        uri = f"mongodb://{self.host}:{self.port}"
        with MongoClient(uri) as client:
            self.db = client[self.database]
            collection = self.db[self.collection_name]
            result = list(collection.find({}))
            return result

    def insert_data(self, data):
        uri = f"mongodb://{self.host}:{self.port}"
        with MongoClient(uri) as client:
            self.db = client[self.database]
            collection = self.db[self.collection_name]
            result = collection.insert_one(data)
            if result.inserted_id:
                return {"msg": f"inserted successfully. _id: {result.inserted_id}"}
            return {"msg": "there is is a problem inserting the data"}