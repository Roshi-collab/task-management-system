from datetime import datetime


def validate_task_title(title):
    if not isinstance(title, str) or len(title.strip()) == 0:
        print("Enter a task title.")
        return False
    return True


def validate_task_description(description):
    if not isinstance(description, str) or len(description.strip()) == 0:
        print("Enter a task description.")
        return False
    return True


def validate_due_date(due_date):
    if isinstance(due_date, str) and len(due_date) == 10:
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
            return True
        except ValueError:
            pass
    print("Enter a valid date in YYYY-MM-DD format.")
    return False
