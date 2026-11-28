import json
from .task import Task

DEFAULT_FILE = 'tasks.json'

class Storage:
    def __init__(self, file_name: str = DEFAULT_FILE):
        self.file_name = file_name

    def save_tasks(self, task_list: dict[str, Task]) -> None:
        data_to_save = {
            task_id: task_object.to_dict()
            for task_id, task_object in task_list.items()
        }
        with open(self.file_name, 'w', encoding='utf-8') as file:
            json.dump(data_to_save, file, indent=4)

    def load_task(self) -> dict[str, Task]:
        try:
            with open(self.file_name, 'r', encoding='utf-8') as file:
                raw_data = json.load(file)
                return {
                    task_id: Task.from_dict(task_data)
                    for task_id, task_data in raw_data.items()
                }
        except FileNotFoundError:
            return {}
        except (json.JSONDecodeError, ValueError, KeyError) as error:
            print(
                f"tasks file has invalid data ({error}), "
                f"starting with empty list')"
            )
            return {}
