#!/usr/bin/env python3
"""
Test edge cases and error handling for the todo app.
"""
import sys
import os
sys.path.insert(0, os.path.abspath('.'))

from src.todo_app.cli.main import TodoAppCLI


def test_edge_cases():
    """Test edge cases and error handling."""
    print("Testing edge cases and error handling...")

    # Create a CLI instance
    cli = TodoAppCLI()

    # Test empty title error
    result = cli.process_command('add ""')
    print(f'add empty title: {result}')

    # Test invalid ID error
    result = cli.process_command('complete 999')
    print(f'complete invalid ID: {result}')

    # Test invalid ID format error
    result = cli.process_command('complete abc')
    print(f'complete invalid format: {result}')

    # Test update with empty title
    result = cli.process_command('update 1 ""')
    print(f'update with empty title: {result}')

    # Test delete non-existent ID
    result = cli.process_command('delete 999')
    print(f'delete non-existent ID: {result}')

    # Test view non-existent ID
    result = cli.process_command('view 999')
    print(f'view non-existent ID: {result}')

    # Test help command
    result = cli.process_command('help')
    print(f'help command works (output truncated): {result[:50]}...')

    # Test unknown command
    result = cli.process_command('unknowncommand')
    print(f'unknown command: {result}')

    print("Edge cases test completed successfully!")


if __name__ == "__main__":
    test_edge_cases()