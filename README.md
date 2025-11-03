# Python CLI Todo App

A simple command-line todo list application built with Python. This application allows you to manage your tasks through a CLI interface, storing tasks in a JSON file.

## Features

- Add new tasks with titles and optional descriptions
- List all tasks with their completion status
- Data persistence using JSON storage

## Installation

1. Clone the repository:
```bash
git clone https://github.com/deuspaul/ado-ai-2511.git
cd ado-ai-2511
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

The application supports the following commands:

### Add a new task
```bash
python src/todo.py add "Task title" -d "Optional task description"
```

### List all tasks
```bash
python src/todo.py list
```

### Show help
```bash
python src/todo.py --help
```

## File Structure

- `src/todo.py`: Main application file containing the CLI logic
- `tasks.json`: JSON file storing the tasks
- `requirements.txt`: Python dependencies