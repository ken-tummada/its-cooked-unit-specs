import json


def load_units():
    with open("units.json") as f:
        units = json.load(f)
    return units
