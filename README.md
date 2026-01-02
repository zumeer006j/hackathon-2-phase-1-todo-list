# Command-Line Todo List Application

A simple command-line todo list application built with Python.

## Features

- Add new todo items
- View all todo items with their completion status
- Mark items as complete/incomplete
- Update todo item descriptions
- Delete todo items

## Prerequisites

- Python 3.8 or higher

## Installation

1. Clone or download the repository
2. Install dependencies: `pip install -r requirements.txt`

## Usage

Run the application with:

```bash
python cli.py
```

Or run directly:

```bash
python -m src.main
```

## Commands

- `add "description"` - Add a new todo item
- `list` or `view` - View all todo items
- `complete [ID]` or `done [ID]` - Mark a todo as complete
- `update [ID] "new description"` - Update a todo description
- `delete [ID]` - Delete a todo item
- `help` or `?` - Show available commands
- `quit` or `exit` - Exit the application