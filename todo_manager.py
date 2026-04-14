# To-Do List Manager

FILE_NAME = "tasks.txt"


def load_tasks():
    tasks = []
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                tasks.append(line.strip())
    except FileNotFoundError:
        pass
    return tasks


def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")


def add_task(tasks):
    task = input("Enter new task: ")
    tasks.append("[ ] " + task)
    save_tasks(tasks)
    print("Task added!")


def view_tasks(tasks):
    if len(tasks) == 0:
        print("No tasks yet.")
        return

    print("\nYour Tasks:")
    for i, task in enumerate(tasks, start=1):
        print(i, "-", task)


def complete_task(tasks):
    view_tasks(tasks)

    if len(tasks) == 0:
        return

    try:
        task_num = int(input("Enter task number to mark complete: "))
        tasks[task_num - 1] = tasks[task_num - 1].replace("[ ]", "[✔]")
        save_tasks(tasks)
        print("Task marked as completed!")
    except:
        print("Invalid task number")


# Main Program
tasks = load_tasks()

while True:

    print("\nTo-Do List Manager")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        add_task(tasks)

    elif choice == "2":
        view_tasks(tasks)

    elif choice == "3":
        complete_task(tasks)

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid option")
