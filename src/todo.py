#!/usr/bin/env python3

import argparse
import json
import os
from typing import List, Dict

TASKS_FILE = "tasks.json"

class TodoApp:
    def __init__(self, tasks_file: str = TASKS_FILE):
        self.tasks_file = tasks_file
        self.tasks = self._load_tasks()

    def _load_tasks(self) -> List[Dict]:
        """Load tasks from JSON file or return empty list if file doesn't exist."""
        if os.path.exists(self.tasks_file):
            with open(self.tasks_file, 'r') as f:
                return json.load(f)
        return []

    def _save_tasks(self) -> None:
        """Save tasks to JSON file."""
        with open(self.tasks_file, 'w') as f:
            json.dump(self.tasks, f, indent=2)

    def add_task(self, title: str, description: str = "") -> None:
        """Add a new task to the list."""
        task = {
            "id": len(self.tasks) + 1,
            "title": title,
            "description": description,
            "completed": False
        }
        self.tasks.append(task)
        self._save_tasks()
        print(f"Added task: {title}")

    def list_tasks(self) -> None:
        """Display all tasks."""
        if not self.tasks:
            print("No tasks found.")
            return

        for task in self.tasks:
            status = "✓" if task["completed"] else " "
            print(f"[{status}] {task['id']}. {task['title']}")
            if task["description"]:
                print(f"   {task['description']}")

def main():
    parser = argparse.ArgumentParser(description="Simple TODO list CLI application")
    subparsers = parser.add_subparsers(dest="command", help="Commands")

    # Add task command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", help="Task title")
    add_parser.add_argument("-d", "--description", help="Task description", default="")

    # List tasks command
    subparsers.add_parser("list", help="List all tasks")

    args = parser.parse_args()
    app = TodoApp()

    if args.command == "add":
        app.add_task(args.title, args.description)
    elif args.command == "list":
        app.list_tasks()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()