from datetime import datetime


def validate_task_title(title):
    if len(title) == 0 or len(title.strip()) == 0:
        print("Invalid title. Title cannot be empty.")
        return False
    return True


def validate_task_description(description):
    if len(description) == 0 or len(description.strip()) == 0:
        print("Invalid description. Description cannot be empty.")
        return False
    return True


def validate_due_date(due_date):
    if len(due_date) != 10:
        print("Invalid due date. Please use YYYY-MM-DD format.")
        return False
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except ValueError:
        print("Invalid due date. Please use YYYY-MM-DD format.")
        return False