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
        chosen_mags = []
        for _category, msgs in dataset.items():
            msg = msgs[random.randrange(len(msgs))]
            chosen_mags.append(msg)
        return chosen_mags

    @staticmethod
    def msgs_to_dicts(msgs: list) -> list:
        dicts = [Analyzer.create_dict(msg) for msg in msgs if msg]
        return dicts

    @staticmethod
    def create_dict(msg: str) -> dict:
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



    # @staticmethod
    # def create_dict(msg:str) -> dict:
    #     dic = {}
    #     last_key = None
    #     for line in msg.splitlines():
    #         if ": " in line:
    #             key, value = line.split(": ", 1)
    #             key = key.lower().replace("-", "_")
    #             dic[key] = value
    #             last_key = key
    #         else:
    #             if last_key:
    #                 dic[last_key] += "\n" + line.strip()
    #     return dic
