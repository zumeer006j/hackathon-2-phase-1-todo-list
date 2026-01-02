"""
Storage utility for the Todo List Application.

This module handles file-based persistence of todo items using JSON format.
"""
import json
import os
from pathlib import Path
from typing import Dict, Any, Optional
from ..models.todo_item import Todo


class Storage:
    """
    Handles file-based storage for todo items using JSON format.
    """

    def __init__(self, storage_file: str = None):
        """
        Initialize the storage with a file path.

        Args:
            storage_file (str): Path to the storage file. If None, uses default location.
        """
        if storage_file is None:
            # Use a default location in the user's home directory
            home_dir = Path.home()
            self.storage_file = home_dir / ".todo-list.json"
        else:
            self.storage_file = Path(storage_file)

    def save_data(self, data: Dict[str, Any]) -> bool:
        """
        Save data to the storage file.

        Args:
            data (Dict[str, Any]): Data to save in dictionary format

        Returns:
            bool: True if save was successful, False otherwise
        """
        try:
            # Create parent directories if they don't exist
            self.storage_file.parent.mkdir(parents=True, exist_ok=True)

            # Write data to file
            with open(self.storage_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error saving data: {e}")
            return False

    def load_data(self) -> Optional[Dict[str, Any]]:
        """
        Load data from the storage file.

        Returns:
            Optional[Dict[str, Any]]: Loaded data or None if file doesn't exist or error occurs
        """
        try:
            if not self.storage_file.exists():
                # Return default empty structure if file doesn't exist
                return {
                    "items": [],
                    "next_id": 1
                }

            with open(self.storage_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data
        except Exception as e:
            print(f"Error loading data: {e}")
            return None

    def file_exists(self) -> bool:
        """
        Check if the storage file exists.

        Returns:
            bool: True if file exists, False otherwise
        """
        return self.storage_file.exists()