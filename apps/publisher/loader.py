import os
import json


class Loader:
   @staticmethod
   def load_interesting_data() -> dict:
       """
       load data from the interesting json file
       :return: a dict where key = category, value = list(msgs)
       """
       root_path = os.path.dirname(os.path.abspath(__file__))
       path = os.path.join(root_path, "data", "interesting_category_dict.json")

       with open(path, mode="r", encoding="utf-8") as f:
           data = json.load(f)
       return data



   @staticmethod
   def load_non_interesting_data() -> dict:
       """
       load data from the non-interesting json file
       :return: a dict where key = category, value = list(msgs)
       """

       root_path = os.path.dirname(os.path.abspath(__file__))
       path = os.path.join(root_path, "data", "not_intersting_category_dict.json")

       with open(path, mode="r", encoding="utf-8") as f:
           data = json.load(f)
       return data
