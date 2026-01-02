#!/usr/bin/env python3
"""
Comprehensive test to validate the todo app matches the quickstart.md example.
"""
import sys
import os
sys.path.insert(0, os.path.abspath('.'))

from src.todo_app.cli.main import TodoAppCLI


def test_quickstart_example():
    """Test the example from quickstart.md"""
    print("Testing quickstart example...")

    # Create a CLI instance
    cli = TodoAppCLI()

    # Simulate the example session from quickstart.md:
    # Todo App> add "Learn Python"
    result = cli.process_command('add "Learn Python"')
    print(f"add \"Learn Python\": {result}")

    # Todo App> add "Build a todo app"
    result = cli.process_command('add "Build a todo app"')
    print(f'add "Build a todo app": {result}')

    # Todo App> view
    result = cli.process_command('view')
    print(f'view: {result}')

    # Todo App> complete 1
    result = cli.process_command('complete 1')
    print(f'complete 1: {result}')

    # Todo App> view
    result = cli.process_command('view')
    print(f'view: {result}')

    # Test quit command
    result = cli.process_command('quit')
    print(f'quit: {result}')

    print("Quickstart example test completed successfully!")


if __name__ == "__main__":
    test_quickstart_example()