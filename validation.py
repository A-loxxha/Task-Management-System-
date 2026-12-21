from datetime import datetime

def validate_task_title(title):
    title = title.strip()
    if len(title) == 0:
        raise ValueError("Invalid title: the title cannot be empty.")
    return True


def validate_task_description(description):
    description = description.strip()
    if len(description) == 0:
        raise ValueError("Invalid description: the description cannot be empty.")
    if len(description) > 500:
        raise ValueError("Invalid description: the description cannot exceed 500 characters.")
    return True


def validate_due_date(due_date):
    if len(due_date) != 10:
        raise ValueError("Invalid due date: use the format YYYY-MM-DD, e.g. 2026-12-31.")
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Invalid due date: use the format YYYY-MM-DD, e.g. 2026-12-31.")
    return True