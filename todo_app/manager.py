import re
from .task import Task
from .storage import Storage
from todo_app.constants import VALID_STATUSES

class Manager:
    def __init__(self, storage: Storage | None) -> None:
        self.storage = storage if storage is not None else Storage()
        self.task_list: dict[str, Task] = self.storage.load_task()

# sample id = TSK-001
    def _task_id(self) -> int:
        next_id = 0
        if not self.task_list:
            return 1
        for tsk_id in self.task_list.keys():
            value = int(tsk_id.split('-')[1])
            if value > next_id:
                next_id = value
        return next_id + 1

    def add_task(self, name: str, status: str, description: str) -> str:
        new_task = Task(name, status, description)
        new_task_id = self._create_task_id()
        self.task_list[new_task_id] = new_task
        self.storage.save_tasks(self.task_list)
        return new_task_id

    def _create_task_id(self) -> str:
        return f'TSK-{self._task_id():03d}'

    def get_all_tasks(self) -> dict[str, Task]:
        return self.task_list

    def mark_as_done(self, task_id: str) -> bool:
        task_id = task_id.strip().upper()
        if task_id not in self.task_list:
            return False
        target_task = self.task_list[task_id]
        target_task.status = VALID_STATUSES[4]
        self.storage.save_tasks(self.task_list)
        return True

    @staticmethod
    def has_cleaned(task_id: str) -> str | None:
        if task_id.isdigit() or not task_id.replace('-', '').isalnum():
            return None
        return re.sub(r'[^a-zA-Z0-9]', '', task_id).lower()

    def delete_task(self, task_id: str) -> bool:
        task_id = task_id.strip().upper()
        if task_id not in self.task_list:
            return False
        del self.task_list[task_id]
        self.storage.save_tasks(self.task_list)
        return True

