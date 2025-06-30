# models/task.py

from datetime import datetime

def create_task_dict(username, title, description, due_date=None, location=None):
    return {
        "username": username,
        "title": title,
        "description": description,
        "due_date": due_date,
        "location": location,
        "completed": False
    }


