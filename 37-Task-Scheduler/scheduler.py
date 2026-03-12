import time
from datetime import datetime
from task_manager import load_tasks, save_tasks


def run_scheduler():

    print("Scheduler running...\n")

    while True:

        tasks = load_tasks()
        updated = False

        now = datetime.now().strftime("%H:%M")

        for task in tasks:

            if not task["done"] and task["time"] == now:

                print(f"\n🔔 Task Time: {task['name']}")

                task["done"] = True
                updated = True

        if updated:
            save_tasks(tasks)

        time.sleep(60)