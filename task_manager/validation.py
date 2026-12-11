from datetime import datetime


def validate_task_title(title):
    if len(title) == 0 or len(title.strip()) == 0:
        raise ValueError("Invalid title. Title cannot be empty.")
    return True


def validate_task_description(description):
    if len(description) == 0 or len(description.strip()) == 0:
        raise ValueError("Invalid description. Description cannot be empty.")
    if len(description) > 500:
        raise ValueError("Invalid description. Description cannot exceed 500 characters.")
    return True


def validate_due_date(due_date):
    if len(due_date) != 10:
        raise ValueError("Invalid due date. Please use YYYY-MM-DD format.")
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except ValueError:
        raise ValueError("Invalid due date. Please use YYYY-MM-DD format.")