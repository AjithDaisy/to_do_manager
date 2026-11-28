

from todo_app.constants import VALID_STATUSES, SERVICES
from .input_utils import get_input

def show_menu():
    result = ''
    print('To Do Services'.upper())
    for i, service in enumerate(SERVICES, start=1):
        result += f"{i}. {service}\n"
    return result.rstrip()

def show_task_status_options():
    result = ''
    print('Choose the status options below!')
    for i, status in enumerate(VALID_STATUSES, start=1):
        result += f"{i}. {status}\n"
    return result.rstrip()

def get_user_choice() -> str:
    choices = ['1', '2', '3', '4', '5']
    while True:
        choice = get_input()
        if choice in choices:
            break
        print("Invalid Choice")
    return choice.strip()

