import datetime
from consumer import Consumer
from dal import MsgDal


class Manager:
    def __init__(self):
        self.dal = MsgDal()

    def consume(self) -> dict:
        """
        handle the flow of consuming the events
        collecting them together and insert them to the db
        """
        events = Consumer.get_consumer_events()
        all_messages = []

        for event in events:
            all_messages += event.value

        result = {
            "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "messages": all_messages
        }

        if result['messages']:
            self.dal.insert_data(result)
            return {"msg": "data has been inserted"}
        return {"msg": "there is no data to insert"}

    def get_collection_data(self) -> list:
        """return the hole collection data linked to the server"""
        return self.dal.get_collection_data()