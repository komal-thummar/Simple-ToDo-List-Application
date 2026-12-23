# Simple To-Do List Application

A beginner-friendly command-line task manager built with Python. It lets a user add, view, complete, and delete tasks. Tasks are saved in a JSON file so they remain available after the program is closed and started again.

## Features
- Add a task
- View all tasks and their status
- Mark a task as complete
- Delete a task
- Save tasks automatically in `tasks.json`
- Load saved tasks when the program starts
- Validate empty task descriptions and invalid menu/task numbers
- Unit tests for core functionality

## Requirements
- Python 3.11 or newer
- No third-party packages are required

## How to run
Open a terminal in this project folder and run:

```bash
python main.py
```

## Menu
1. Add Task
2. View Tasks
3. Mark Task as Complete
4. Delete Task
5. Exit

## Run tests
```bash
python -m unittest discover -s tests -v
```

## File persistence
The application stores tasks in `tasks.json` in the project folder. This file is created automatically when a task is added.

## Project structure
```text
Simple_ToDo_List_Project/
├── main.py
├── todo_app.py
├── tasks.json       # created automatically
├── README.md
├── .gitignore
└── tests/
    └── test_todo_app.py
```

## Concepts practised
Python lists, dictionaries, functions, classes and objects, JSON file handling, input validation, exception handling, and unit testing.

## Author
Komal Thummar

## Screenshots
Add genuine screenshots of the running application here before submitting the project to the internship portal.
