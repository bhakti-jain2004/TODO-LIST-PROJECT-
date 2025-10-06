# main.py
from todo_app.tasks import show_tasks, add_task, update_task, mark_done, delete_task, load_data, save_data

def main():
    load_data()  # load saved tasks from file

    while True:
        print("\n--- ✅ TO-DO LIST MENU ---")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Update Task")
        print("4. Mark Task as Done")
        print("5. Delete Task")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            show_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            update_task()
        elif choice == "4":
            mark_done()
        elif choice == "5":
            delete_task()
        elif choice == "6":
            save_data()  # save before exiting
            print("👋 Goodbye! Tasks saved successfully.")
            break
        else:
            print("❌ Invalid option. Try again!")

if __name__ == "__main__":
    main()
