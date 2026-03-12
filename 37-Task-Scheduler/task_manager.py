import json

TASK_FILE = "data/tasks.json"


def load_tasks():

    try:
        with open(TASK_FILE) as f:
            return json.load(f)
    except:
        return []


def save_tasks(tasks):

    with open(TASK_FILE, "w") as f:
        json.dump(tasks, f, indent=4)


def add_task(name, time):

    tasks = load_tasks()

    tasks.append({
        "name": name,
        "time": time,
        "done": False
    })

    save_tasks(tasks)


def list_tasks():

    tasks = load_tasks()

    if not tasks:
        print("No tasks scheduled\n")
        return

    for i, task in enumerate(tasks):

        status = "Done" if task["done"] else "Pending"

        print(f"{i+1}. {task['name']} - {task['time']} ({status})")