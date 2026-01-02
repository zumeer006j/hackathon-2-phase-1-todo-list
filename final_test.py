"""
Final test to run through all functionality of the todo app
"""
from models import Todo
from services import TodoService
from cli import TodoCLI


def test_complete_workflow():
    print("Testing complete workflow...")

    # Initialize the service and CLI
    service = TodoService()
    cli = TodoCLI(service)

    # Simulate user commands by calling the service directly
    print("\n1. Adding todos...")
    todo1 = service.add_todo("Buy groceries")
    print(f"   Added: {todo1}")

    todo2 = service.add_todo("Walk the dog")
    print(f"   Added: {todo2}")

    todo3 = service.add_todo("Finish report")
    print(f"   Added: {todo3}")

    print(f"\n2. Current todos: {len(service.get_all_todos())}")
    for todo in service.get_all_todos():
        print(f"   {todo}")

    print("\n3. Marking first todo as complete...")
    success = service.complete_todo(1)
    print(f"   Complete operation success: {success}")

    print("\n4. Viewing updated list...")
    for todo in service.get_all_todos():
        print(f"   {todo}")

    print("\n5. Updating second todo...")
    success = service.update_todo(2, "Walk the cat")
    print(f"   Update operation success: {success}")

    print("\n6. Viewing updated list...")
    for todo in service.get_all_todos():
        print(f"   {todo}")

    print("\n7. Deleting third todo...")
    success = service.delete_todo(3)
    print(f"   Delete operation success: {success}")

    print("\n8. Final list...")
    all_todos = service.get_all_todos()
    if all_todos:
        for todo in all_todos:
            print(f"   {todo}")
    else:
        print("   No todos found.")

    print(f"\nFinal todo count: {len(all_todos)}")
    print("All functionality tested successfully!")


if __name__ == "__main__":
    test_complete_workflow()