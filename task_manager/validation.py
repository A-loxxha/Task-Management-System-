from datetime import datetime

def validate_task_title(title):
    if not isinstance(title, str) or title.strip() == "":
        print("Invalid title: the title cannot be empty.")
        return False
    return True


def validate_task_description(description):
    if not isinstance(description, str) or description.strip() == "":
        print("Invalid description: the description cannot be empty.")
        return False
    return True


def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except (ValueError, TypeError):
        print("Invalid due date: use the format YYYY-MM-DD, e.g. 2026-12-31.")
        return False