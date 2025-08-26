import random
import re


class Analyzer:

    @staticmethod
    def choose_random_messages(dataset: list, amount = 20):
        chosen_mags = []
        for i in range(amount):
            rnd = random.randrange(len(dataset))
            chosen_msg = dataset.pop(rnd)
            chosen_mags.append(chosen_msg)
        return chosen_mags

    @staticmethod
    def choose_random_message_for_category(dataset: dict) -> list:
        """
        choose one random msg for every category
        :param dataset: a dict where key = category, value = list(msgs)
        :return: the selected list of msgs
        """
        chosen_mags = []
        for _category, msgs in dataset.items():
            msg = msgs[random.randrange(len(msgs))]
            chosen_mags.append(msg)
        return chosen_mags

    @staticmethod
    def msgs_to_dicts(msgs: list) -> list:
        """
        convert str msgs to dictionaries
        :param msgs: a list of str msgs
        :return: a converted list of dictionaries
        """
        dicts = [Analyzer.create_dict(msg) for msg in msgs if msg]
        return dicts

    @staticmethod
    def create_dict(msg: str) -> dict:
        """
        convert msg to dictionary
        :param msg: str msg
        :return: converted dictionary
        """
        pattern = re.compile(r"^([A-Za-z-]+):\s*(.*)$")
        doc = {}
        last_key = None

        for line in msg.splitlines():
            m = pattern.match(line)
            if m:
                key, value = m.groups()
                key = key.lower().replace("-", "_").strip()
                doc[key] = value.strip()
                last_key = key
            elif last_key:
                doc[last_key] += " " + line.strip()

        return doc