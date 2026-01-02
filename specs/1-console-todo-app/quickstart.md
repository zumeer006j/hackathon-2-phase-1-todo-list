# Quickstart Guide: Console Todo App

## Prerequisites
- Python 3.13+ installed
- No additional dependencies required

## Setup
1. Ensure Python 3.13+ is installed on your system
2. Clone or download the project files
3. Navigate to the project directory

## Running the Application
```bash
python main.py
```

## Basic Usage
Once the application starts, you'll see a prompt where you can enter commands:

### Adding a Todo
```
> add "Buy groceries"
Added todo: 1 "Buy groceries" (Incomplete)
```

### Viewing Todos
```
> view
Todos:
[1] [ ] "Buy groceries" (Incomplete)
[2] [x] "Walk the dog" (Complete)
```

### Marking Todo as Complete
```
> complete 1
Todo 1 marked as complete: "Buy groceries"
```

### Updating a Todo
```
> update 1 "Buy groceries and milk"
Updated todo 1: "Buy groceries and milk"
```

### Deleting a Todo
```
> delete 1
Deleted todo 1: "Buy groceries and milk"
```

### Getting Help
```
> help
Available commands: ...
```

### Exiting the Application
```
> quit
Goodbye!
```

## Error Handling
The application will display appropriate error messages for invalid commands or operations:
- Invalid todo ID: "Error: Todo with ID [ID] not found"
- Empty description: "Error: Description cannot be empty"
- Unknown command: "Unknown command: [command]. Type 'help' for available commands."

## In-Memory Storage Note
Todos are stored only in memory during the application session. When you exit the application, all todos will be lost and will not persist between sessions.