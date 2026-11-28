
from todo_app.constants import VALID_STATUSES


class Task:
    def __init__(self, name: str, status: str, description: str) -> None:
        self.name = name
        self.status = status
        self.description = description

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, new_name: str) -> None:
        if new_name.isdigit():
            raise ValueError('Name is must be strings')
        self._name = new_name

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, new_status: str):
        if new_status not in VALID_STATUSES:
            raise ValueError(f"Invalid status: {new_status}")
        self._status = new_status

    @property
    def description(self) -> str:
        return self._description

    @description.setter
    def description(self, new_description: str) -> None:
        if new_description.isdigit():
            raise ValueError('description must be strings')
        self._description = new_description

    def __str__(self) -> str:
        mark_down = 'x' if self.status == VALID_STATUSES[4] else ' '
        return f'{self.name}: [{mark_down}]'

    def to_dict(self):
        return {
            'name': self.name,
            'status': self.status,
            'description': self.description
        }
    @classmethod
    def from_dict(cls, data: dict[str, str]) -> 'Task':
        return cls(data['name'], data['status'], data['description'])

