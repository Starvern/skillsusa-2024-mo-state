from data import pay_rates, Message, Employee, Calculator
from utils import clear


# Prints all required fields to the screen
def display_stats(employee: Employee, calculator: Calculator):
    clear()
    print(Message.EMPLOYEE_GREETING.value.format(employee=employee))
    print(Message.REGULAR_HOURS.value.format(hours=calculator.regular_hours))
    print(Message.OVERTIME_HOURS.value.format(hours=calculator.overtime_hours))
    print(Message.GROSS_PAY.value.format(amt=calculator.gross_pay))
    print(Message.INSURANCE.value.format(amt=calculator.insurance))
    print(Message.TAXES.value.format(amt=calculator.taxes))
    print(Message.NET_PAY.value.format(amt=calculator.net_pay))


# Requests all required data from the user
def build_employee() -> Employee:
    full_name: str = Message.NAME.request_input(str).split(" ")
    # Ensure the name contains a first and last name separated by a space
    while len(full_name) != 2 or len(full_name[0]) == 0 or len(full_name[1]) == 0:
        full_name = Message.NAME.request_input(str).split(" ")

    first_name, last_name = full_name

    ssn: int = Message.SSN.request_input(int)
    # Ensure the SSN is 9 digits long
    while 999999999 < ssn or ssn < 100000000:
        ssn: int = Message.SSN.request_input(int)

    pay_code_raw: int = Message.PAY_CODE.request_input(int)
    while pay_code_raw not in pay_rates.keys():
        pay_code_raw: int = Message.PAY_CODE.request_input(int)

    pay_code: (int, float) = pay_code_raw, pay_rates[pay_code_raw]

    return Employee(first_name, last_name, ssn, pay_code)


def main():
    clear()

    employee: Employee = build_employee()
    hours: int = Message.HOURS_WORKED.request_input(int)
    calculator: Calculator = Calculator(employee, hours)

    display_stats(employee, calculator)


if __name__ == "__main__":
    main()
