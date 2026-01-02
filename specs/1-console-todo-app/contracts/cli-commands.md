# API Contracts: Console Todo App CLI Commands

## Command: ADD_TODO
**Purpose**: Add a new todo to the list
**Input**: `add "description text"`
**Parameters**:
- description: String (required, non-empty)
**Output**: Success message with new todo details
**Success Response**:
```
Added todo: [ID] "description text" (Incomplete)
```
**Error Response**:
```
Error: Description cannot be empty
```

## Command: VIEW_TODOS
**Purpose**: View all todos with their status
**Input**: `view` or `list`
**Parameters**: None
**Output**: List of all todos with ID, description, and completion status
**Success Response**:
```
Todos:
[1] [ ] "Buy groceries" (Incomplete)
[2] [x] "Walk the dog" (Complete)
No todos found.
```
**Error Response**: None (handles empty list gracefully)

## Command: COMPLETE_TODO
**Purpose**: Mark a todo as complete
**Input**: `complete [ID]` or `done [ID]`
**Parameters**:
- id: Integer (required, valid existing todo ID)
**Output**: Success message confirming completion
**Success Response**:
```
Todo [ID] marked as complete: "description"
```
**Error Response**:
```
Error: Todo with ID [ID] not found
```

## Command: UPDATE_TODO
**Purpose**: Update the description of an existing todo
**Input**: `update [ID] "new description"`
**Parameters**:
- id: Integer (required, valid existing todo ID)
- description: String (required, non-empty)
**Output**: Success message with updated todo details
**Success Response**:
```
Updated todo [ID]: "new description"
```
**Error Response**:
```
Error: Todo with ID [ID] not found
Error: Description cannot be empty
```

## Command: DELETE_TODO
**Purpose**: Remove a todo from the list
**Input**: `delete [ID]`
**Parameters**:
- id: Integer (required, valid existing todo ID)
**Output**: Success message confirming deletion
**Success Response**:
```
Deleted todo [ID]: "description"
```
**Error Response**:
```
Error: Todo with ID [ID] not found
```

## Command: HELP
**Purpose**: Display help information
**Input**: `help` or `?`
**Parameters**: None
**Output**: List of available commands and their usage
**Success Response**:
```
Available commands:
- add "description": Add a new todo
- view/list: View all todos
- complete [ID]/done [ID]: Mark todo as complete
- update [ID] "description": Update todo description
- delete [ID]: Delete a todo
- help/?: Show this help
- quit/exit: Exit the application
```

## Command: QUIT
**Purpose**: Exit the application
**Input**: `quit` or `exit`
**Parameters**: None
**Output**: Exit message
**Success Response**:
```
Goodbye!
```