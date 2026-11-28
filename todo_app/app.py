
from todo_app.constants import VALID_STATUSES
from todo_app import Manager, Storage
from ui import (
    show_menu, 
    show_task_status_options,
    get_task_name,
    get_task_description, 
    get_task_id_from_user, 
    get_user_choice
)


def run_todo_app():
    manager = Manager(Storage())
    while True:
        print(show_menu())
        choice = get_user_choice()
        if choice == '1':
            name = get_task_name()
            print(show_task_status_options())
            status = get_user_choice()
            status = VALID_STATUSES[int(status) - 1]
            description = get_task_description()
            try:
                tasks = manager.add_task(name, status, description)
                print(f"successfully created {tasks}")
            except ValueError:
                print('Invalid inputs')
        elif choice == '2':
            tasks = manager.get_all_tasks()
            if not tasks:
                print('No tasks found')
            else:
                for task_id, task in tasks.items():
                    print(f"{task_id}. {task.__str__()}")
        elif choice == '3':
            task_id = get_task_id_from_user()
            if manager.mark_as_done(task_id):
                print(f"Successfully {task_id} marked as done!")
            else:
                print('Task not found or invalid task id')
        elif choice == '4':
            task_id = get_task_id_from_user()
            if manager.delete_task(task_id):
                print(f"Successfully {task_id} deleted!")
            else:
                print('Task not found or invalid task id')
        elif choice == '5':
            break



