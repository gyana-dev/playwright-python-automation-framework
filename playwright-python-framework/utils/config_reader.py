import json

def read_config():
    with open("config/config.json") as file:
        return json.load(file)