from task_manager import add_task, list_tasks
from scheduler import run_scheduler


def menu():

    while True:

        print("\nTask Scheduler")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Start Scheduler")
        print("4. Exit")

        choice = input("Choose option: ")

        if choice == "1":

            name = input("Task name: ")
            time = input("Time (HH:MM): ")

            add_task(name, time)

            print("Task added")

        elif choice == "2":

            list_tasks()

        elif choice == "3":

            run_scheduler()

        elif choice == "4":

            break


if __name__ == "__main__":
    menu()