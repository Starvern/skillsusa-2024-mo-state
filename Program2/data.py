import json
import math

from enum import Enum
from typing import IO

# Holds all fish and their adjustments
available_fish: dict[str, float] = {
    'flathead': 1.25,
    'blue': 1.1,
    'channel': 1.0
}


# Used to control input logic
class InputSignal(Enum):
    ADD = 1
    REMOVE = 2
    FINISH = 3


# Holds the fish data and calculates adjusted weight
class Fish:
    def __init__(self, name: str, weight: float):
        self.name: str = name
        self.weight: float = weight
        self.adjusted_weight: float = math.floor(self.weight * available_fish[self.name])

    def __str__(self):
        return Message.FISH_FORMAT.value.format(name=self.name, weight=self.weight, adjusted=self.adjusted_weight)


# Holds the data read from config files in /lang/
class MessageBase:
    config_file: IO = open('lang/config.json')
    lang: str = json.load(config_file)['lang']
    lang_file: IO = open(f'lang/{lang}.json')
    messages: dict[str, str] = json.load(lang_file)


# Handles and formats the messages from MessageBase
class Message(Enum):
    NAME = MessageBase.messages['name_input']
    FISH = MessageBase.messages['fish']
    TEAM_NAME = MessageBase.messages['team_name']
    ACTUAL_WEIGHT = MessageBase.messages["actual_weight"]
    ADJUSTED_WEIGHT = MessageBase.messages['adjusted_weight']
    FISH_HEADER = MessageBase.messages['fish_header']
    FISH_BODY = MessageBase.messages['fish_body']
    FISH_FORMAT = MessageBase.messages['fish_format']

    # Formats and requests user input, guaranteeing the returned value's type
    def request_input(self, value_type=None):
        value = input(f"{self.value} ")

        try:
            return value_type(value)
        except ValueError:
            return self.request_input(value_type)
