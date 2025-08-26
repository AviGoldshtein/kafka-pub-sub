from kafka import KafkaConsumer
import json
import os


class Consumer:
    @staticmethod
    def get_consumer_events(topic = "non_interesting"):
        """return an object with all the last events waiting in the kafka server for the specified topic"""
        bootstrap_server = os.getenv("KAFKA_BOOTSTRAP")
        return KafkaConsumer(topic,
                                         group_id='my-group',
                                         value_deserializer=lambda m: json.loads(m.decode('ascii')),
                                         bootstrap_servers=[bootstrap_server],
                                         consumer_timeout_ms=10000
                                      )