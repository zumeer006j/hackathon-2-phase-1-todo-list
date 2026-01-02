"""
Test script to verify the module structure works correctly
"""
import sys
import os

# Add the current directory to the path to import from src
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from src.main import main
    from src.models import Todo
    from src.services import TodoService
    from src.cli import TodoCLI

    print("✓ All modules imported successfully!")
    print("✓ Package structure is correct")

    # Test basic functionality
    service = TodoService()
    todo = service.add_todo("Test task")
    if todo:
        print(f"✓ Todo creation works: {todo}")
    else:
        print("✗ Todo creation failed")

    print("✓ Module structure verification completed successfully!")

except ImportError as e:
    print(f"✗ Import error: {e}")
except Exception as e:
    print(f"✗ Error: {e}")