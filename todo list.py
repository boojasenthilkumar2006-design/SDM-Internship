
import argparse
import json
import os
import shlex

FILE_NAME = "tasks.json"


def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return []
    return []


def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


def add_task(name):
    tasks = load_tasks()
    tasks.append({"task": name, "completed": False})
    save_tasks(tasks)
    print("Task added successfully!")


def list_tasks():
    tasks = load_tasks()

    if not tasks:
        print("No tasks found!")
        return

    print("\nYOUR TO-DO LIST")

    for i, task in enumerate(tasks, 1):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{i}. {task['task']} - {status}")


def complete_task(number):
    tasks = load_tasks()

    if 1 <= number <= len(tasks):
        tasks[number - 1]["completed"] = True
        save_tasks(tasks)
        print("Task completed successfully!")
    else:
        print("Invalid task number!")


def delete_task(number):
    tasks = load_tasks()

    if 1 <= number <= len(tasks):
        removed = tasks.pop(number - 1)
        save_tasks(tasks)
        print("Task deleted:", removed["task"])
    else:
        print("Invalid task number!")


# Argparse setup
parser = argparse.ArgumentParser(description="To-Do List Tool")

subparsers = parser.add_subparsers(dest="action")

add_parser = subparsers.add_parser("add")
add_parser.add_argument("name", nargs="+")

subparsers.add_parser("list")

complete_parser = subparsers.add_parser("complete")
complete_parser.add_argument("number", type=int)

delete_parser = subparsers.add_parser("delete")
delete_parser.add_argument("number", type=int)


# Main program
while True:
    print("\n===== TO-DO LIST =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "5":
        print("Thank you!")
        break

    try:
        if choice == "1":
            name = input("Enter task name: ")
            args = parser.parse_args(["add"] + shlex.split(name))
            add_task(" ".join(args.name))

        elif choice == "2":
            parser.parse_args(["list"])
            list_tasks()

        elif choice == "3":
            number = input("Enter task number: ")
            args = parser.parse_args(["complete", number])
            complete_task(args.number)

        elif choice == "4":
            number = input("Enter task number: ")
            args = parser.parse_args(["delete", number])
            delete_task(args.number)

        else:
            print("Invalid choice!")

    except (SystemExit, ValueError):
        print("Invalid input! Please try again.")
