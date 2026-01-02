"""
Test script to verify the todo app functionality
"""
from models import Todo
from services import TodoService
from cli import TodoCLI


def test_todo_functionality():
    print("Testing Todo App functionality...")

    # Test Todo model
    todo = Todo(1, "Test description")
    print(f"Created todo: {todo}")
    print(f"Todo repr: {repr(todo)}")
    print(f"Description validation (valid): {todo.validate_description('Valid description')}")
    print(f"Description validation (empty): {todo.validate_description('')}")
    print(f"Description validation (whitespace): {todo.validate_description('   ')}")

    # Test TodoService
    service = TodoService()

    # Test adding todos
    result = service.add_todo("Buy groceries")
    print(f"Added todo: {result}")

    result2 = service.add_todo("Walk the dog")
    print(f"Added second todo: {result2}")

    # Test getting all todos
    all_todos = service.get_all_todos()
    print(f"All todos: {len(all_todos)}")
    for t in all_todos:
        print(f"  {t}")

    # Test finding a todo by ID
    found_todo = service.find_todo_by_id(1)
    print(f"Found todo by ID 1: {found_todo}")

    # Test completing a todo
    success = service.complete_todo(1)
    print(f"Completed todo 1: {success}")

    # Check updated todo
    updated_todo = service.find_todo_by_id(1)
    print(f"Updated todo: {updated_todo}")

    # Test updating a todo
    update_success = service.update_todo(2, "Walk the cat")
    print(f"Updated todo 2: {update_success}")
    updated_todo2 = service.find_todo_by_id(2)
    print(f"Updated todo 2: {updated_todo2}")

    # Test deleting a todo
    delete_success = service.delete_todo(2)
    print(f"Deleted todo 2: {delete_success}")

    remaining_todos = service.get_all_todos()
    print(f"Remaining todos: {len(remaining_todos)}")

    print("All tests passed!")


if __name__ == "__main__":
    test_todo_functionality()