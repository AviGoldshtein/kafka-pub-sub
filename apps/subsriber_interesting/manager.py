import time
from consumer import Consumer
from dal import MsgDal


class Manager:
    def __init__(self):
        self.dal = MsgDal()

    def consume(self):
        messages = Consumer.get_consumer_events()
        all_messages = []

        for message in messages:
            all_messages += message.value

        result = {
            "timestamp": time.ctime(),
            "messages": all_messages
        }

        if result['messages']:
            self.dal.insert_data(result)
            return {"msg": "data has been inserted"}
        return {"msg": "there is no data to insert"}

    def get_collection_data(self):
        return self.dal.get_collection_data()