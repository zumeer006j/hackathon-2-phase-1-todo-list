"""
Test script to verify the CLI functionality
"""
from services import TodoService
from cli import TodoCLI


def test_cli_functionality():
    print("Testing CLI functionality...")

    # Create a mock service to test CLI parsing
    service = TodoService()
    cli = TodoCLI(service)

    # Test the command parsing
    test_commands = [
        'add "Buy groceries"',
        'view',
        'complete 1',
        'update 1 "Buy groceries and milk"',
        'delete 1',
        'help',
        'quit'
    ]

    for cmd in test_commands:
        print(f"Parsing command: {cmd}")
        parsed = cli._parse_command(cmd)
        print(f"  Parsed as: {parsed}")

    print("CLI parsing tests completed!")


if __name__ == "__main__":
    test_cli_functionality()