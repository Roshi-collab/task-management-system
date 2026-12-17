from task_manager.task_utils import (
    add_task,
    mark_task_as_complete,
    view_pending_tasks,
    calculate_progress,
)


def main():
    while True:
        print("Task Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            title = input("Title: ")
            description = input("Description: ")
            due_date = input("Due date (YYYY-MM-DD): ").strip()
            add_task(title, description, due_date)
        elif choice == "2":
            if not view_pending_tasks():
                continue
            try:
                number = int(input("Enter task number: "))
            except ValueError:
                print("Invalid task number.")
                continue
            # The menu starts at 1 and Python lists start at 0.
            mark_task_as_complete(number - 1)
        elif choice == "3":
            view_pending_tasks()
        elif choice == "4":
            print(f"Progress: {calculate_progress():.2f}%")
        elif choice == "5":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
