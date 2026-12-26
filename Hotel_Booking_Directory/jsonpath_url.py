
import json
from pathlib import Path

def open_url():

    config_path = Path(__file__).resolve().parent.parent / "config" / "urllinks.json"

    with open(config_path) as f:
        link = json.load(f)
        env_variable = link["environment"]["env"]

        return link[env_variable]["base_url"]

# import json
# def open_url():
#     with open("..//Hotel_Booking_API_Automation/config/urllinks.json") as f:
#         link = json.load(f)
#         env_variable = link["environment"]["env"]
#         return link[env_variable]["base_url"]
