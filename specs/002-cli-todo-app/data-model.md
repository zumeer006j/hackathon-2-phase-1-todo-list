# Data Model: Command-Line Todo List Application

## TodoItem Entity

**Description**: Represents a single todo task with properties for tracking and management.

**Fields**:
- `id` (int): Unique numeric identifier assigned sequentially (FR-006)
- `description` (str): Text content of the todo item (FR-001)
- `completed` (bool): Completion status (default: False) (FR-002, FR-003)
- `created_at` (str): ISO timestamp of creation (for ordering and tracking)

**Validation Rules**:
- `id` must be unique within the TodoList
- `description` must not be empty or None
- `completed` must be boolean type

## TodoList Entity

**Description**: Collection of TodoItem objects with operations for management.

**Fields**:
- `items` (list[TodoItem]): List of TodoItem objects
- `next_id` (int): Next available ID for new items

**Operations**:
- `add_item(description: str)`: Creates and adds a new TodoItem with unique ID
- `get_item(id: int)`: Retrieves TodoItem by ID
- `update_item(id: int, completed: bool = None, description: str = None)`: Updates item properties
- `delete_item(id: int)`: Removes item by ID
- `get_all_items()`: Returns all items
- `get_completed_items()`: Returns only completed items
- `get_pending_items()`: Returns only pending items

**State Transitions**:
- New TodoItem: `completed = False`
- Complete TodoItem: `completed = True`
- Uncomplete TodoItem: `completed = False`
- Delete TodoItem: Remove from collection

## Persistence Model

**Description**: File-based storage using JSON format for data persistence.

**Structure**:
```json
{
  "items": [
    {
      "id": 1,
      "description": "Sample todo item",
      "completed": false,
      "created_at": "2026-01-02T16:00:00Z"
    }
  ],
  "next_id": 2
}
```

**Location**: Stored in user's home directory as `.todo-list.json` to ensure persistence between sessions (FR-005).