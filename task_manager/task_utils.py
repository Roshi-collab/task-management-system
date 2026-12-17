from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)


tasks = []


def add_task(title, description, due_date):
    try:
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)

    except ValueError as error:
        print(error)
        return

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    }

    tasks.append(task)
    print("Task added successfully!")


def mark_task_as_complete(index, tasks=tasks):
    if type(index) is not int or not 0 <= index < len(tasks):
        print("Invalid task number.")
        return

    if tasks[index]["completed"]:
        print("Task already completed.")
        return

    tasks[index]["completed"] = True
    print("Task marked as complete!")


def view_pending_tasks(tasks=tasks):
    pending = []

    for number, task in enumerate(tasks, start=1):
        if not task["completed"]:
            pending.append(task)
            print(f"{number}. {task['title']} - {task['description']} (Due: {task['due_date']})")

    if not pending:
        print("No pending tasks.")

    return pending


def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        return 0

    completed = sum(1 for task in tasks if task["completed"])
    progress = completed / len(tasks) * 100

    return progress