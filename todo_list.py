import json
FILE_NAME = "tasks.json"


def load_tasks():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


tasks = load_tasks()

while True:
    print("\n--- TO-DO LIST ---")
    print("1. Add task")
    print("2. View tasks")
    print("3. Complete task")
    print("4. Delete task")
    print("5. Edit task")
    print("6. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append({"task": task, "completed": False})
        save_tasks()
        print("Task added!")

    elif choice == "2":
        if not tasks:
            print("No tasks yet.")
        else:
            for i, task in enumerate(tasks, 1):
                status = "✓" if task["completed"] else " "
                print(f"{i}. [{status}] {task['task']}")

    elif choice == "3":
        if not tasks:
            print("No tasks to complete.")
        else:
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task['task']}")

            try:
                number = int(input("Enter task number to complete: "))
            except ValueError:
                print("Please enter a valid number.")
                continue

            if 1 <= number <= len(tasks):
                tasks[number - 1]["completed"] = True
                save_tasks()
                print("Task completed!")
            else:
                print("Invalid task number.")

    elif choice == "4":
        if not tasks:
            print("No tasks to delete.")
        else:
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task['task']}")

            try:
                number = int(input("Enter task number to delete: "))
            except ValueError:
                print("Please enter a valid number.")
                continue

            if 1 <= number <= len(tasks):
                deleted = tasks.pop(number - 1)
                save_tasks()
                print(f"Deleted: {deleted['task']}")
            else:
                print("Invalid task number.")

    elif choice == "5":
        if not tasks:
            print("No tasks to edit.")
        else:
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task['task']}")

            try:
                number = int(input("Enter task number to edit: "))
            except ValueError:
                print("Please enter a valid number.")
                continue

            if 1 <= number <= len(tasks):
                new_task = input("Enter the new task: ")
                tasks[number - 1]["task"] = new_task
                save_tasks()
                print("Task edited!")
            else:
                print("Invalid task number.")

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Invalid option. Try again.")