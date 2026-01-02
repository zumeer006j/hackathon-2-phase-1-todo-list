# Quickstart Guide: Command-Line Todo List Application

## Prerequisites
- Python 3.8 or higher
- pip package manager

## Installation
1. Clone or download the repository
2. Navigate to the project directory
3. Install dependencies: `pip install -r requirements.txt`

## Usage Examples

### Add a new todo item
```bash
python cli.py add "Buy groceries"
```

### List all todo items
```bash
python cli.py list
```

### Mark an item as complete
```bash
python cli.py complete 1
```

### Mark an item as incomplete
```bash
python cli.py uncomplete 1
```

### Delete a todo item
```bash
python cli.py delete 1
```

## Project Structure
- `src/cli/main.py` - Main CLI entry point
- `src/models/todo_item.py` - TodoItem and TodoList data models
- `src/services/todo_service.py` - Business logic for todo operations
- `src/utils/storage.py` - File-based persistence utilities
- `tests/` - Unit and integration tests

## Development
- Run tests: `pytest tests/`
- Run specific test: `pytest tests/test_todo_service.py`