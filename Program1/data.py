import json

from enum import Enum
from typing import IO

# Holds the pay codes and their corresponding pay rates
pay_rates: dict[int, float] = {
    1: 10.0,
    2: 12.5,
    3: 15.0,
    4: 17.5,
    5: 20.0
}


# Holds the data for each employee
class Employee:
    def __init__(self, first_name: str, last_name: str, ssn: int, pay_code: (int, float)):
        self.first_name: str = first_name
        self.last_name: str = last_name
        self.ssn: int = ssn
        self.pay_code, self.pay_rate = pay_code

    def __str__(self):
        raw_str: str = Message.EMPLOYEE_NAME.value

        return raw_str.format(
            first_name=self.first_name,
            last_name=self.last_name,
            code=self.pay_code,
            rate=self.pay_rate,
            ssn=self.ssn
        )


# Calculates money based on the employee's benefits and hours
class Calculator:
    def __init__(self, employee: Employee, hours: int):
        self.employee: Employee = employee
        self.hours: int = max(hours, 0)

        self.regular_hours: int = min(self.hours, 40)
        self.overtime_hours: int = max(self.hours - 40, 0)
        self.overtime_rate: float = 1.5

        self.regular_pay: float = self.regular_hours * self.employee.pay_rate
        self.overtime_pay: float = self.overtime_hours * self.employee.pay_rate * self.overtime_rate
        self.gross_pay: float = self.regular_pay + self.overtime_pay
        self.insurance: float = self.gross_pay * 0.05
        self.taxes: float = self.gross_pay * 0.10

        self.net_pay: float = self.gross_pay - self.taxes - self.insurance


# Holds the data read from config files in /lang/
class MessageBase:
    config_file: IO = open('lang/config.json')
    lang: str = json.load(config_file)['lang']
    lang_file: IO = open(f'lang/{lang}.json')
    messages: dict[str, str] = json.load(lang_file)


# Handles and formats the messages from MessageBase
class Message(Enum):
    NAME = MessageBase.messages['name_input']
    SSN = MessageBase.messages['ssn']
    PAY_CODE = MessageBase.messages['pay_code']
    EMPLOYEE_NAME = MessageBase.messages['employee_name']
    HOURS_WORKED = MessageBase.messages['hours_worked']
    EMPLOYEE_GREETING = MessageBase.messages['employee_greeting']
    GROSS_PAY = MessageBase.messages['gross_pay']
    INSURANCE = MessageBase.messages['insurance']
    TAXES = MessageBase.messages['taxes']
    NET_PAY = MessageBase.messages['net_pay']
    REGULAR_HOURS = MessageBase.messages['regular_hours']
    OVERTIME_HOURS = MessageBase.messages['overtime_hours']

    # Formats and requests user input, guaranteeing the returned value's type
    def request_input(self, value_type=None):
        value = input(f"{self.value} ")

        try:
            return value_type(value)
        except ValueError:
            return self.request_input(value_type)
