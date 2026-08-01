import json
import os
import threading
import time
from datetime import datetime

FILE_NAME = "task.json"


class TaskManager:
    def __init__(self):
        self.tasks = []
        self.load_tasks()

    def load_tasks(self):
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r") as file:
                try:
                    self.tasks = json.load(file)
                except:
                    self.tasks = []

    def save_tasks(self):
        with open(FILE_NAME, "w") as file:
            json.dump(self.tasks, file, indent=4)

    def add_task(self):
        title = input("Enter task title: ")
        description = input("Enter description: ")

        reminder = input(
            "Reminder (YYYY-MM-DD HH:MM) or press Enter to skip: "
        )

        task = {
            "title": title,
            "description": description,
            "completed": False,
            "reminder": reminder,
            "notified": False
        }

        self.tasks.append(task)
        self.save_tasks()

        print("\nTask Added Successfully!")

    def view_tasks(self):
        if not self.tasks:
            print("\nNo tasks found.")
            return

        print("\n========== TASK LIST ==========\n")

        for i, task in enumerate(self.tasks, start=1):
            status = "✔ Completed" if task["completed"] else "✘ Pending"

            print(f"Task #{i}")
            print("Title      :", task["title"])
            print("Description:", task["description"])
            print("Status     :", status)

            if task["reminder"]:
                print("Reminder   :", task["reminder"])

            print("-" * 40)

    def complete_task(self):
        self.view_tasks()

        if not self.tasks:
            return

        try:
            index = int(input("Enter task number: ")) - 1

            if 0 <= index < len(self.tasks):
                self.tasks[index]["completed"] = True
                self.save_tasks()
                print("Task marked as completed.")
            else:
                print("Invalid task.")
        except:
            print("Invalid input.")

    def delete_task(self):
        self.view_tasks()

        if not self.tasks:
            return

        try:
            index = int(input("Enter task number: ")) - 1

            if 0 <= index < len(self.tasks):
                deleted = self.tasks.pop(index)
                self.save_tasks()
                print(f"Deleted: {deleted['title']}")
            else:
                print("Invalid task.")
        except:
            print("Invalid input.")

    def reminder_checker(self):
        while True:
            now = datetime.now()

            for task in self.tasks:
                if (
                    task["reminder"] != ""
                    and not task["notified"]
                ):
                    try:
                        reminder_time = datetime.strptime(
                            task["reminder"],
                            "%Y-%m-%d %H:%M"
                        )

                        if now >= reminder_time:
                            print("\n")
                            print("=" * 50)
                            print(" REMINDER ")
                            print("=" * 50)
                            print("Task:", task["title"])
                            print("Description:", task["description"])
                            print("=" * 50)

                            task["notified"] = True
                            self.save_tasks()

                    except:
                        pass

            time.sleep(30)


def menu():
    manager = TaskManager()

    reminder_thread = threading.Thread(
        target=manager.reminder_checker,
        daemon=True
    )
    reminder_thread.start()

    while True:
        print("\n")
        print("=" * 40)
        print(" PERSONAL TASK MANAGER ")
        print("=" * 40)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            manager.add_task()

        elif choice == "2":
            manager.view_tasks()

        elif choice == "3":
            manager.complete_task()

        elif choice == "4":
            manager.delete_task()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    menu()