# tasks.py
from todo_app.actions import display_tasks, create_task, edit_task, complete_task, remove_task
from todo_app.storage import save_tasks, load_tasks

tasks = []  # list of dictionaries

def load_data():
    global tasks
    tasks = load_tasks()

def save_data():
    save_tasks(tasks)

def show_tasks():
    display_tasks(tasks)

def add_task():
    description = input("Enter task description: ").strip()
    create_task(tasks, description)

def update_task():
    edit_task(tasks)

def mark_done():
    complete_task(tasks)

def delete_task():
    remove_task(tasks)
