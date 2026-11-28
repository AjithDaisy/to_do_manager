

from .input_utils import get_input

def get_task_name():
    print('Enter Task Name: ')
    while True:
        user_response = get_input()
        if user_response.strip():
            break
        print('Invalid Input!')
    return user_response.strip()

def get_task_description():
    print('Enter Task Description: ')
    while True:
        user_response = get_input()
        if user_response.strip():
            break
        print('Invalid Input!')
    return user_response.strip()

def get_task_id_from_user():
    print('Please enter the valid task id')
    while True:
        user_response = get_input()
        if user_response.strip():
            break
        print('Invalid input')
    return user_response

