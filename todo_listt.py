# todo_list.py

# Initialize empty task list
tasks = []
task_id_counter = 1  # unique ID for each task

# 1. Add Task
def add_task():
    global task_id_counter
    if len(tasks) >= 8:
        print("❌ Cannot add more tasks. Maximum 8 tasks reached.")
        return
    task_desc = input("Enter task description: ").strip()
    if not task_desc:
        print("❌ Task description cannot be empty.")
        return
    task = {"id": task_id_counter, "task": task_desc, "status": "Pending"}
    tasks.append(task)
    print(f"✅ Task added with ID {task_id_counter}.")
    task_id_counter += 1

# 2. View Tasks
def view_tasks():
    if not tasks:
        print("No tasks available.")
        return
    print("\nID | Task | Status")
    print("---------------------")
    for t in tasks:
        print(f"{t['id']} | {t['task']} | {t['status']}")

# 3. Update Task
def update_task():
    if not tasks:
        print("No tasks to update.")
        return
    try:
        tid = int(input("Enter Task ID to update: "))
    except ValueError:
        print("❌ Invalid ID.")
        return
    for t in tasks:
        if t['id'] == tid:
            new_desc = input("Enter new task description: ").strip()
            if new_desc:
                t['task'] = new_desc
                print("✅ Task updated.")
            else:
                print("❌ Task description cannot be empty.")
            return
    print("❌ Task ID not found.")

# 4. Mark Task as Done
def mark_done():
    if not tasks:
        print("No tasks to mark as done.")
        return
    try:
        tid = int(input("Enter Task ID to mark as Done: "))
    except ValueError:
        print("❌ Invalid ID.")
        return
    for t in tasks:
        if t['id'] == tid:
            if t['status'] == "Done":
                print("⚠️ Task is already marked as Done.")
            else:
                t['status'] = "Done"
                print("✅ Task marked as Done.")
            return
    print("❌ Task ID not found.")

# 5. Delete Task
def delete_task():
    if not tasks:
        print("No tasks to delete.")
        return
    try:
        tid = int(input("Enter Task ID to delete: "))
    except ValueError:
        print("❌ Invalid ID.")
        return
    for t in tasks:
        if t['id'] == tid:
            tasks.remove(t)
            print("✅ Task deleted.")
            return
    print("❌ Task ID not found.")

# 6. Menu
def menu():
    while True:
        print("\n===== To-Do List Application =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Mark Task as Done")
        print("5. Delete Task")
        print("6. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            update_task()
        elif choice == "4":
            mark_done()
        elif choice == "5":
            delete_task()
        elif choice == "6":
            print("Exiting program. Goodbye! 👋")
            break
        else:
            print("❌ Invalid choice. Enter 1-6.")

# Run the program
if __name__ == "__main__":
    menu()