from pymongo import MongoClient
import os

class MsgDal:
    def __init__(self, collection_name="non_interesting"):
        """
        initialize with the database name from env variable
        and the name of the collection to work with
        """
        self.db = None
        self.database = os.getenv("MONGO_DB")
        self.collection_name = collection_name

    def get_collection_data(self) -> list:
        """return the hole collection data linked to the server"""
        uri = os.getenv("MONGO_URI")
        with MongoClient(uri) as client:
            self.db = client[self.database]
            collection = self.db[self.collection_name]
            result = list(collection.find({}))
            return result

    def insert_data(self, document) -> dict:
        """
        insert a new document into the collection
        :param document: the last consumption
        :return: an indication mag if inserted successfully
        """
        uri = os.getenv("MONGO_URI")
        with MongoClient(uri) as client:
            self.db = client[self.database]
            collection = self.db[self.collection_name]
            result = collection.insert_one(document)
            if result.inserted_id:
                return {"msg": f"inserted successfully. _id: {result.inserted_id}"}
            return {"msg": "there is is a problem inserting the data"}