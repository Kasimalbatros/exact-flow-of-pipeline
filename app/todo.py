# Simple in-memory TODO app
todos = []

def add_todo(item):
    todos.append(item)
    return item

def get_todos():
    return todos

