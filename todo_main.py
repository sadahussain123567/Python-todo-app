#!/usr/bin/env python3
"""
Main entry point for the In-Memory Python Console Todo App.
"""

from src.todo_app.cli.main import TodoAppCLI

def main():
    """Main application entry point."""
    app = TodoAppCLI()
    app.run()

if __name__ == "__main__":
    main()