# To-Do Manager

A command-line to-do list app written in Python. Add tasks with a status and description, mark them as done, delete them, and keep them saved in a JSON file between runs.

## Features

- Add a task with a name, status, and description
- View all tasks with their done status (`[x]` done, `[ ]` not done)
- Mark a task as done
- Delete a task
- Tasks are saved to `tasks.json`, so they are still there next time you run the app
- Handles invalid menu choices, empty input, unknown task IDs, and a corrupted data file

## Requirements

- Python 3.10 or newer
- No external libraries (uses only the standard library)

## How to run

```bash
git clone https://github.com/AjithDaisy/to_do_manager.git
cd to_do_manager
python main.py
```

## Usage

```
TO DO SERVICES
1. Add Task
2. View Tasks
3. Mark as Done
4. Delete Task
5. Exit
```

Type the number of the option you want and press Enter. Task IDs look like `TSK-001`.

Available statuses: `Initiated`, `In-Progress`, `In-Queue`, `Pending`, `Done`.

## Project structure

```
ToDoManager/
├── main.py              # entry point
├── todo_app/
│   ├── app.py           # main program loop
│   ├── constants.py     # menu options and valid statuses
│   ├── task.py          # Task class (data + validation)
│   ├── manager.py       # Manager class (add, mark done, delete logic)
│   └── storage.py       # saves and loads tasks from JSON
└── ui/
    ├── menu.py          # menu display and choice handling
    ├── prompts.py       # asks the user for task name, description, ID
    └── input_utils.py   # basic input helper
```

## What I learned

- Splitting a program into small modules, each with one responsibility
- Using classes with properties and validation
- Saving and loading data with JSON
- Handling invalid and corrupted input without crashing