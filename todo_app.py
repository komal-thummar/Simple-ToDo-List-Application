import json
from pathlib import Path


class TodoApp:
    """Simple command-line To-Do List with JSON file persistence."""

    def __init__(self, data_file="tasks.json"):
        self.data_file = Path(data_file)
        self.tasks = []
        self.load_tasks()

    def load_tasks(self):
        """Load saved tasks. Start with an empty list if the file is missing."""
        if not self.data_file.exists():
            self.tasks = []
            return

        try:
            with self.data_file.open("r", encoding="utf-8") as file:
                data = json.load(file)
            if isinstance(data, list):
                self.tasks = data
            else:
                print("Warning: task file format is invalid. Starting with an empty list.")
                self.tasks = []
        except (json.JSONDecodeError, OSError) as error:
            print(f"Could not load tasks: {error}")
            self.tasks = []

    def save_tasks(self):
        """Save all tasks to a JSON file."""
        try:
            with self.data_file.open("w", encoding="utf-8") as file:
                json.dump(self.tasks, file, indent=4, ensure_ascii=False)
        except OSError as error:
            print(f"Could not save tasks: {error}")

    def add_task(self, title):
        title = title.strip()
        if not title:
            return False
        self.tasks.append({"title": title, "completed": False})
        self.save_tasks()
        return True

    def view_tasks(self):
        if not self.tasks:
            print("\nYour task list is empty.")
            return

        print("\n--- Your Tasks ---")
        for index, task in enumerate(self.tasks, start=1):
            status = "Done" if task["completed"] else "Pending"
            print(f"{index}. [{status}] {task['title']}")

    def complete_task(self, task_number):
        if task_number < 1 or task_number > len(self.tasks):
            return False
        self.tasks[task_number - 1]["completed"] = True
        self.save_tasks()
        return True

    def delete_task(self, task_number):
        if task_number < 1 or task_number > len(self.tasks):
            return False
        self.tasks.pop(task_number - 1)
        self.save_tasks()
        return True

    def run(self):
        while True:
            print("\n===== SIMPLE TO-DO LIST =====")
            print("1. Add Task")
            print("2. View Tasks")
            print("3. Mark Task as Complete")
            print("4. Delete Task")
            print("5. Exit")

            choice = input("Enter your choice (1-5): ").strip()

            if choice == "1":
                title = input("Enter task description: ")
                if self.add_task(title):
                    print("Task added successfully.")
                else:
                    print("Task cannot be empty.")

            elif choice == "2":
                self.view_tasks()

            elif choice == "3":
                self.view_tasks()
                if self.tasks:
                    try:
                        number = int(input("Enter task number to complete: "))
                        if self.complete_task(number):
                            print("Task marked as complete.")
                        else:
                            print("Invalid task number.")
                    except ValueError:
                        print("Please enter a valid number.")

            elif choice == "4":
                self.view_tasks()
                if self.tasks:
                    try:
                        number = int(input("Enter task number to delete: "))
                        if self.delete_task(number):
                            print("Task deleted successfully.")
                        else:
                            print("Invalid task number.")
                    except ValueError:
                        print("Please enter a valid number.")

            elif choice == "5":
                print("Thank you for using Simple To-Do List!")
                break

            else:
                print("Invalid choice. Please select from 1 to 5.")
