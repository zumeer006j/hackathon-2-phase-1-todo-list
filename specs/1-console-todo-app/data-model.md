# Data Model: Console Todo App

## Entity: Todo

### Fields
- **id**: Integer (unique identifier, auto-incrementing)
- **description**: String (text content of the todo)
- **completed**: Boolean (indicates completion status)

### Validation Rules
- **id**: Must be a positive integer, unique within the application session
- **description**: Must not be empty or contain only whitespace
- **completed**: Must be a boolean value (True/False)

### State Transitions
- **Initial State**: `completed = False` when created
- **Transition**: `completed = False` → `completed = True` when marked complete
- **No reverse transition**: Once completed, cannot be marked incomplete (based on requirements)

### Relationships
- No relationships with other entities (standalone entity)

### Constraints
- Description length: Minimum 1 character after trimming whitespace
- ID uniqueness: Each todo must have a unique ID within the current session
- Immutability: Only the completed status can be modified after creation (description cannot be changed to a different value without creating a new todo)