import json
import os

TASK_FILE = "tasks.json"

# ---------- File Handling ----------
def load_tasks():
    """Load tasks from a JSON file; return empty list if file not found."""
    if not os.path.exists(TASK_FILE):
        return []
    try:
        with open(TASK_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("Error reading file! Starting with an empty task list.")
        return []

def save_tasks(tasks):
    """Save tasks to a JSON file."""
    with open(TASK_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

# ---------- Core Logic ----------
def add_task(tasks):
    title = input("Enter task name: ").strip()
    if title:
        tasks.append({"title": title, "done": False})
        print(f"Task '{title}' added.")
    else:
        print("Task name cannot be empty.")

def view_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
        return
    print("\nYour Tasks:")
    for i, task in enumerate(tasks, 1):
        status = "✅ Done" if task["done"] else "❌ Not Done"
        print(f"{i}. {task['title']} — {status}")

def delete_task(tasks):
    view_tasks(tasks)
    try:
        num = int(input("Enter task number to delete: "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            print(f"Deleted task: {removed['title']}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def mark_done(tasks):
    view_tasks(tasks)
    try:
        num = int(input("Enter task number to mark done: "))
        if 1 <= num <= len(tasks):
            tasks[num - 1]["done"] = True
            print(f"Marked '{tasks[num - 1]['title']}' as done!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

# ---------- Menu ----------
def main():
    tasks = load_tasks()
    while True:
        print("\n=== TO-DO LIST MANAGER ===")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Mark Task as Done")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            view_tasks(tasks)
        elif choice == '3':
            delete_task(tasks)
        elif choice == '4':
            mark_done(tasks)
        elif choice == '5':
            save_tasks(tasks)
            print("Tasks saved! Goodbye 👋")
            break
        else:
            print("Invalid option. Please choose between 1 and 5.")

if __name__ == "__main__":
    main()

