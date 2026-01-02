"""
Todo App - CLI Module

This module handles command line interface and user interaction.
"""
import re
from typing import Optional
from ..services.todo_service import TodoService


class TodoCLI:
    """
    Command Line Interface for the Todo application.
    """
    def __init__(self, todo_service: TodoService):
        """
        Initialize the CLI with a TodoService instance.

        Args:
            todo_service (TodoService): The service to handle todo operations
        """
        self.todo_service = todo_service
        self.running = True

    def run(self):
        """
        Run the main application loop.
        """
        print("Welcome to the Todo App!")
        print("Type 'help' for available commands or 'quit' to exit.")

        while self.running:
            try:
                user_input = input("\n> ").strip()
                if not user_input:
                    continue

                self.process_command(user_input)
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except EOFError:
                print("\nGoodbye!")
                break

    def process_command(self, command: str):
        """
        Process a user command.

        Args:
            command (str): The command string entered by the user
        """
        # Split command and arguments, handling quoted strings
        parts = self._parse_command(command)
        if not parts:
            return

        cmd = parts[0].lower()

        if cmd in ['add']:
            self._handle_add(parts[1:])
        elif cmd in ['view', 'list']:
            self._handle_view()
        elif cmd in ['complete', 'done']:
            self._handle_complete(parts[1:])
        elif cmd in ['update']:
            self._handle_update(parts[1:])
        elif cmd in ['delete']:
            self._handle_delete(parts[1:])
        elif cmd in ['help', '?']:
            self._handle_help()
        elif cmd in ['quit', 'exit']:
            self._handle_quit()
        else:
            print(f"Unknown command: {cmd}. Type 'help' for available commands.")

    def _parse_command(self, command: str) -> list:
        """
        Parse a command string, handling quoted arguments.

        Args:
            command (str): The command string to parse

        Returns:
            list: A list of command parts
        """
        # This regex finds quoted strings or individual words
        pattern = r'"([^"]*)"|\'([^\']*)\'|(\S+)'
        matches = re.findall(pattern, command)
        # Each match is a tuple, we take the first non-empty group
        parts = [match[0] or match[1] or match[2] for match in matches]
        return parts

    def _handle_add(self, args: list):
        """
        Handle the add command.

        Args:
            args (list): Arguments for the add command
        """
        if not args:
            print("Error: Description cannot be empty")
            print('Usage: add "description text"')
            return

        description = " ".join(args)
        if '"' in args and '"' in args:
            # If args were split by spaces but originally quoted, rejoin them
            description = " ".join(args)

        # If the original command had quotes, parse them properly
        original_parts = self._parse_command("add " + " ".join(args))
        if len(original_parts) > 1:
            description = original_parts[1]

        result = self.todo_service.add_todo(description)
        if result:
            print(f'Added todo: [{result.id}] "{result.description}" (Incomplete)')
        else:
            print("Error: Description cannot be empty")

    def _handle_view(self):
        """
        Handle the view/list command.
        """
        todos = self.todo_service.get_all_todos()
        if not todos:
            print("No todos found.")
        else:
            print("Todos:")
            for todo in todos:
                print(todo)

    def _handle_complete(self, args: list):
        """
        Handle the complete/done command.

        Args:
            args (list): Arguments for the complete command
        """
        if not args:
            print("Error: Please provide a todo ID")
            print("Usage: complete [ID]")
            return

        try:
            todo_id = int(args[0])
            success = self.todo_service.complete_todo(todo_id)
            if success:
                todo = self.todo_service.find_todo_by_id(todo_id)
                if todo:
                    print(f'Todo [{todo.id}] marked as complete: "{todo.description}"')
            else:
                print(f"Error: Todo with ID {todo_id} not found")
        except ValueError:
            print("Error: ID must be a number")

    def _handle_update(self, args: list):
        """
        Handle the update command.

        Args:
            args (list): Arguments for the update command
        """
        if len(args) < 2:
            print("Error: Please provide both ID and new description")
            print('Usage: update [ID] "new description"')
            return

        try:
            todo_id = int(args[0])
            # Join the remaining args to form the new description
            new_description = " ".join(args[1:])

            # Handle quoted descriptions properly
            original_parts = self._parse_command("update " + " ".join(args))
            if len(original_parts) >= 2:
                new_description = original_parts[1]

            success = self.todo_service.update_todo(todo_id, new_description)
            if success:
                print(f'Updated todo [{todo_id}]: "{new_description}"')
            else:
                print(f"Error: Todo with ID {todo_id} not found or description is empty")
        except ValueError:
            print("Error: ID must be a number")

    def _handle_delete(self, args: list):
        """
        Handle the delete command.

        Args:
            args (list): Arguments for the delete command
        """
        if not args:
            print("Error: Please provide a todo ID")
            print("Usage: delete [ID]")
            return

        try:
            todo_id = int(args[0])
            success = self.todo_service.delete_todo(todo_id)
            if success:
                todo = self.todo_service.find_todo_by_id(todo_id)
                if todo:
                    print(f'Deleted todo [{todo.id}]: "{todo.description}"')
            else:
                print(f"Error: Todo with ID {todo_id} not found")
        except ValueError:
            print("Error: ID must be a number")

    def _handle_help(self):
        """
        Handle the help/? command.
        """
        print("Available commands:")
        print('- add "description": Add a new todo')
        print('- view/list: View all todos')
        print('- complete [ID]/done [ID]: Mark todo as complete')
        print('- update [ID] "description": Update todo description')
        print('- delete [ID]: Delete a todo')
        print('- help/?: Show this help')
        print('- quit/exit: Exit the application')

    def _handle_quit(self):
        """
        Handle the quit/exit command.
        """
        print("Goodbye!")
        self.running = False