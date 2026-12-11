from datetime import datetime

# Import validation functions
from task_manager.validation import (
    validate_due_date,
    validate_task_description,
    validate_task_title,
)

# Define tasks list
tasks = []


# Implement add_task function
def add_task(title, description, due_date):
    try:
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)
    except ValueError as e:
        print(e)
        return

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")


# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if 1 <= index <= len(tasks):
        tasks[index - 1]["completed"] = True
        print("Task marked as complete!")
    else:
        print("Invalid task index.")


# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    has_pending = False
    for i in range(len(tasks)):
        if not tasks[i]["completed"]:
            print(
                f"{i + 1}. {tasks[i]['title']} - {tasks[i]['description']} (Due: {tasks[i]['due_date']})"
            )
            has_pending = True

    if not has_pending:
        print("No pending tasks.")


# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        return 0

    completed_count = 0
    for task in tasks:
        if task["completed"]:
            completed_count += 1

    progress = (completed_count / len(tasks)) * 100
    return progress