import requests
from dotenv import dotenv_values

class AchievementEngine():
    def __init__(self):
        self.env = dotenv_values(".env")
    def register_achievements(self, payload_add: dict):
        response = requests.post(self.env["API_URL"]+"/add")

        if response.status_code == "200":
            return True
        else:
            return False

    def gain_achievements(self, payload_gain: dict):
        response = requests.post(self.env["API_URL"]+"/gain")
        if response.status_code == "200":
            return True
        else:
            return False

