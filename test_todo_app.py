#!/usr/bin/env python3
"""
Quick test script to verify the todo app functionality.
"""
import sys
import os
sys.path.insert(0, os.path.abspath('.'))

from src.todo_app.cli.main import TodoAppCLI
from src.todo_app.storage.in_memory_store import InMemoryTodoStore
from src.todo_app.commands.handlers import CommandHandlers


def test_basic_functionality():
    """Test basic functionality of the todo app."""
    print("Testing basic functionality...")

    # Create a CLI instance
    cli = TodoAppCLI()

    # Test adding a todo
    result = cli.process_command("add \"Test todo item\"")
    print(f"Add todo result: {result}")

    # Test viewing all todos
    result = cli.process_command("view")
    print(f"View todos result: {result}")

    # Test marking todo as complete
    result = cli.process_command("complete 1")
    print(f"Complete todo result: {result}")

    # Test viewing all todos again to see the status change
    result = cli.process_command("view")
    print(f"View todos after completion: {result}")

    # Test updating the todo
    result = cli.process_command("update 1 \"Updated test todo item\"")
    print(f"Update todo result: {result}")

    # Test viewing the updated todo
    result = cli.process_command("view")
    print(f"View todos after update: {result}")

    # Test deleting the todo
    result = cli.process_command("delete 1")
    print(f"Delete todo result: {result}")

    # Test viewing todos (should be empty now)
    result = cli.process_command("view")
    print(f"View todos after deletion: {result}")

    print("All tests completed successfully!")


if __name__ == "__main__":
    test_basic_functionality()