from datetime import datetime
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)

tasks = []


def add_task(title, description, due_date):
    if not (
        validate_task_title(title)
        and validate_task_description(description)
        and validate_due_date(due_date)
    ):
        return

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date,
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")


def mark_task_as_complete(index, tasks=tasks):
    if index < 0 or index >= len(tasks):
        print("Invalid task number.")
        return
    if tasks[index]["completed"]:
        print("That task is already complete.")
        return

    tasks[index]["completed"] = True
    print("Task marked as complete!")


def view_pending_tasks(tasks=tasks):
    pending = [(number, task) for number, task in enumerate(tasks, start=1)
               if not task["completed"]]

    if not pending:
        print("No pending tasks.")
        return

    for number, task in pending:
        print(f"{number}. {task['title']} - {task['description']} (due {task['due_date']})")


def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        return 0
    completed = len([task for task in tasks if task["completed"]])
    progress = completed / len(tasks) * 100
    return progress