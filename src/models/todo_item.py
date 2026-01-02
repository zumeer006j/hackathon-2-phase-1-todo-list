"""
Todo App - Models Module

This module defines the data models for the todo application.
"""
from typing import Optional


class Todo:
    """
    Represents a todo item with an ID, description, and completion status.
    """
    def __init__(self, id: int, description: str, completed: bool = False):
        """
        Initialize a Todo instance.

        Args:
            id (int): Unique identifier for the todo
            description (str): Description of the todo
            completed (bool): Completion status, defaults to False
        """
        self.id = id
        self.description = description
        self.completed = completed

    def __str__(self) -> str:
        """
        String representation of the todo for display purposes.

        Returns:
            str: Formatted string showing the todo status and description
        """
        status = "x" if self.completed else " "
        return f"[{self.id}] [{status}] \"{self.description}\" ({'Complete' if self.completed else 'Incomplete'})"

    def __repr__(self) -> str:
        """
        Detailed string representation of the todo.

        Returns:
            str: Detailed representation for debugging purposes
        """
        return f"Todo(id={self.id}, description='{self.description}', completed={self.completed})"

    def validate_description(self, description: str) -> bool:
        """
        Validate that the description is not empty or just whitespace.

        Args:
            description (str): The description to validate

        Returns:
            bool: True if the description is valid, False otherwise
        """
        return bool(description) and bool(description.strip())