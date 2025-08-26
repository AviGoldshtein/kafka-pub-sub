import datetime
from consumer import Consumer
from dal import MsgDal


class Manager:
    def __init__(self):
        self.dal = MsgDal()

    def consume(self):
        """
        handle the flow of consuming the events
        collecting them together and insert them to the db
        """
        events = Consumer.get_consumer_events()

        for event in events:
            document = {
                "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "messages": event.value
            }
            if document['messages']:
                print(f"inserting a new msg with {len(document['messages'])} msgs.")
                self.dal.insert_data(document)

    def get_collection_data(self) -> list:
        """return the hole collection data linked to the server"""
        return self.dal.get_collection_data()