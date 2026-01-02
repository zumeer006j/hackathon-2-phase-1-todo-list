"""
Todo App - Services Module

This module contains the business logic for managing todos.
"""
import json
from datetime import datetime
from typing import List, Optional
from ..models.todo_item import Todo
from ..utils.storage import Storage


class TodoService:
    """
    Service class for managing todos with persistent storage.
    """
    def __init__(self, storage: Storage = None):
        """
        Initialize the TodoService with storage and load existing data.

        Args:
            storage (Storage): Storage instance for persistence. If None, creates default.
        """
        self.storage = storage if storage is not None else Storage()
        self.todos: List[Todo] = []
        self._next_id = 1
        self._load_from_storage()

    def _load_from_storage(self):
        """
        Load todos from storage.
        """
        data = self.storage.load_data()
        if data is None:
            # If no data exists, initialize with empty values
            self.todos = []
            self._next_id = 1
        else:
            # Create Todo objects from loaded data
            self.todos = []
            for item_data in data.get("items", []):
                todo = Todo(
                    id=item_data["id"],
                    description=item_data["description"],
                    completed=item_data.get("completed", False)
                )
                # If there's a created_at field, we could handle it here if needed
                self.todos.append(todo)

            # Set the next ID based on the highest ID in storage
            self._next_id = data.get("next_id", 1)

    def _save_to_storage(self) -> bool:
        """
        Save todos to storage.

        Returns:
            bool: True if save was successful, False otherwise
        """
        # Prepare data for storage
        items_data = []
        for todo in self.todos:
            item_data = {
                "id": todo.id,
                "description": todo.description,
                "completed": todo.completed
            }
            items_data.append(item_data)

        data = {
            "items": items_data,
            "next_id": self._next_id
        }

        return self.storage.save_data(data)

    def _generate_id(self) -> int:
        """
        Generate a unique ID for a new todo.

        Returns:
            int: The next available ID
        """
        new_id = self._next_id
        self._next_id += 1
        return new_id

    def add_todo(self, description: str) -> Optional[Todo]:
        """
        Add a new todo with the given description.

        Args:
            description (str): The description of the new todo

        Returns:
            Todo: The newly created todo if successful, None if invalid description
        """
        if not Todo.validate_description(None, description):
            return None

        new_id = self._generate_id()
        new_todo = Todo(id=new_id, description=description.strip(), completed=False)
        self.todos.append(new_todo)
        self._save_to_storage()
        return new_todo

    def get_all_todos(self) -> List[Todo]:
        """
        Get all todos.

        Returns:
            List[Todo]: A list of all todos
        """
        return self.todos

    def complete_todo(self, todo_id: int) -> bool:
        """
        Mark a todo as complete.

        Args:
            todo_id (int): The ID of the todo to mark as complete

        Returns:
            bool: True if the todo was found and updated, False otherwise
        """
        todo = self.find_todo_by_id(todo_id)
        if todo is None:
            return False
        todo.completed = True
        self._save_to_storage()
        return True

    def uncomplete_todo(self, todo_id: int) -> bool:
        """
        Mark a todo as incomplete.

        Args:
            todo_id (int): The ID of the todo to mark as incomplete

        Returns:
            bool: True if the todo was found and updated, False otherwise
        """
        todo = self.find_todo_by_id(todo_id)
        if todo is None:
            return False
        todo.completed = False
        self._save_to_storage()
        return True

    def find_todo_by_id(self, todo_id: int) -> Optional[Todo]:
        """
        Find a todo by its ID.

        Args:
            todo_id (int): The ID of the todo to find

        Returns:
            Todo: The todo with the given ID, or None if not found
        """
        for todo in self.todos:
            if todo.id == todo_id:
                return todo
        return None

    def complete_todo(self, todo_id: int) -> bool:
        """
        Mark a todo as complete.

        Args:
            todo_id (int): The ID of the todo to mark as complete

        Returns:
            bool: True if the todo was found and updated, False otherwise
        """
        todo = self.find_todo_by_id(todo_id)
        if todo is None:
            return False
        todo.completed = True
        self._save_to_storage()
        return True

    def update_todo(self, todo_id: int, new_description: str) -> bool:
        """
        Update the description of a todo.

        Args:
            todo_id (int): The ID of the todo to update
            new_description (str): The new description

        Returns:
            bool: True if the todo was found and updated, False otherwise
        """
        if not Todo.validate_description(None, new_description):
            return False

        todo = self.find_todo_by_id(todo_id)
        if todo is None:
            return False

        todo.description = new_description.strip()
        self._save_to_storage()
        return True

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo by its ID.

        Args:
            todo_id (int): The ID of the todo to delete

        Returns:
            bool: True if the todo was found and deleted, False otherwise
        """
        todo = self.find_todo_by_id(todo_id)
        if todo is None:
            return False

        self.todos.remove(todo)
        self._save_to_storage()
        return True