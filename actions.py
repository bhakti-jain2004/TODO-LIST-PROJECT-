# actions.py

def display_tasks(tasks):
    if not tasks:
        print("\n📭 No tasks yet.")
        return
    print("\n📝 Your Tasks:")
    for i, t in enumerate(tasks, 1):
        status = "✅ Done" if t["done"] else "🕓 Pending"
        print(f"{i}. {t['task']} — {status}")

def create_task(tasks, description):
    if not description:
        print("⚠️ Task cannot be empty.")
        return
    tasks.append({"task": description, "done": False})
    print(f"✅ Task added: {description}")

def edit_task(tasks):
    if not tasks:
        print("⚠️ No tasks to update.")
        return
    display_tasks(tasks)
    try:
        i = int(input("Enter task number to update: ")) - 1
        if 0 <= i < len(tasks):
            new_desc = input("Enter new description: ").strip()
            if new_desc:
                tasks[i]["task"] = new_desc
                print("✏️ Task updated successfully.")
            else:
                print("⚠️ Empty description ignored.")
        else:
            print("❌ Invalid task number.")
    except ValueError:
        print("❌ Please enter a valid number.")

def complete_task(tasks):
    if not tasks:
        print("⚠️ No tasks to mark.")
        return
    display_tasks(tasks)
    try:
        i = int(input("Enter task number to mark done: ")) - 1
        if 0 <= i < len(tasks):
            tasks[i]["done"] = True
            print("🎉 Task marked as done!")
        else:
            print("❌ Invalid task number.")
    except ValueError:
        print("❌ Please enter a valid number.")

def remove_task(tasks):
    if not tasks:
        print("⚠️ No tasks to delete.")
        return
    display_tasks(tasks)
    try:
        i = int(input("Enter task number to delete: ")) - 1
        if 0 <= i < len(tasks):
            deleted = tasks.pop(i)
            print(f"🗑️ Deleted: {deleted['task']}")
        else:
            print("❌ Invalid number.")
    except ValueError:
        print("❌ Please enter a valid number.")
