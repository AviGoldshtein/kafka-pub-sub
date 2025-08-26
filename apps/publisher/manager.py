from loader import Loader
from analyzer import Analyzer
from producer import Producer


class Manager:
    def __init__(self):
        self.producer = Producer()

    def publish(self) -> dict:
        interesting_data = Loader.load_interesting_data()
        chosen_interesting = Analyzer.choose_random_message_for_category(interesting_data)
        chosen_interesting_to_dicts = Analyzer.msgs_to_dicts(chosen_interesting)

        non_interesting_data = Loader.load_non_interesting_data()
        chosen_non_interesting = Analyzer.choose_random_message_for_category(non_interesting_data)
        chosen_non_interesting_to_dicts = Analyzer.msgs_to_dicts(chosen_non_interesting)

        self.producer.publish_messages("interesting", chosen_interesting_to_dicts)
        self.producer.publish_messages("non_interesting", chosen_non_interesting_to_dicts)
        return {"msg": "data has benn published successfully"}


