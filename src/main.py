"""
Todo App - Main Entry Point

This is the main entry point for the todo application.
"""
from .services.todo_service import TodoService
from .cli.main import TodoCLI
from .utils.storage import Storage


def main():
    """
    Main function to start the todo application.
    """
    # Initialize storage and service
    storage = Storage()
    todo_service = TodoService(storage=storage)
    cli = TodoCLI(todo_service)

    # Run the application
    cli.run()


if __name__ == "__main__":
    main()