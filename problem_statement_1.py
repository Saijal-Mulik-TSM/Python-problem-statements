
import json
from pathlib import Path

FILE = Path("tasks.json")


def load_tasks():
    if FILE.exists():
        try:
            return json.loads(FILE.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            print("Could not read saved tasks.")
    return []


def save_tasks(tasks):
    FILE.write_text(
        json.dumps(tasks, indent=4),
        encoding="utf-8"
    )


def show_tasks(tasks):
    if not tasks:
        print("\nYour to-do list is empty.")
        return

    print("\n========== YOUR TO-DO LIST ==========")

    for task in tasks:
        status = "Done" if task["done"] else "Pending"
        print(f"{task['id']}. [{status}] {task['title']}")

    print("=====================================")


def add_task(tasks):
    title = input("Enter task: ").strip()

    if not title:
        print("Task cannot be empty.")
        return

    next_id = max(
        (task["id"] for task in tasks),
        default=0
    ) + 1

    tasks.append({
        "id": next_id,
        "title": title,
        "done": False
    })

    save_tasks(tasks)
    print("Task added successfully!")


def complete_task(tasks):
    show_tasks(tasks)

    try:
        task_id = int(input("Enter task ID to complete: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks)
            print("Task completed!")
            return

    print("Task not found.")


def delete_task(tasks):
    show_tasks(tasks)

    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print("Task deleted.")
            return

    print("Task not found.")


def edit_task(tasks):
    show_tasks(tasks)

    try:
        task_id = int(input("Enter task ID to edit: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    for task in tasks:
        if task["id"] == task_id:
            new_title = input("Enter the new task name: ").strip()

            if not new_title:
                print("Task name cannot be empty.")
                return

            task["title"] = new_title
            save_tasks(tasks)
            print("Task updated successfully!")
            return

    print("Task not found.")


def filter_tasks(tasks):
    print("\n1. Show all tasks")
    print("2. Show pending tasks")
    print("3. Show completed tasks")

    choice = input("Choose a filter: ").strip()

    if choice == "1":
        filtered = tasks
    elif choice == "2":
        filtered = [task for task in tasks if not task["done"]]
    elif choice == "3":
        filtered = [task for task in tasks if task["done"]]
    else:
        print("Invalid filter choice.")
        return

    show_tasks(filtered)


def main():
    tasks = load_tasks()

    while True:
        print("""
========== TO-DO MANAGER ==========
1. Add task
2. View all tasks
3. Complete task
4. Delete task
5. Edit task
6. Filter tasks
7. Exit
===================================
""")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            edit_task(tasks)
        elif choice == "6":
            filter_tasks(tasks)
        elif choice == "7":
            print("Your tasks are saved. See you next time!")
            break
        else:
            print("Invalid choice. Choose 1-7.")


if __name__ == "__main__":
    main()
