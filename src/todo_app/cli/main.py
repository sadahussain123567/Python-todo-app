"""
CLI main application structure for the In-Memory Python Console Todo App.
"""
from typing import List
import sys
import logging
from src.todo_app.storage.in_memory_store import InMemoryTodoStore
from src.todo_app.commands.handlers import CommandHandlers


# Configure basic logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class TodoAppCLI:
    """
    Main CLI application class for the Todo app.
    """
    def __init__(self):
        self.store = InMemoryTodoStore()
        self.handlers = CommandHandlers(self.store)
        self.running = True

    def run(self):
        """
        Main application loop that processes user commands.
        """
        logger.info("Todo App started")
        print("Welcome to the Todo App! Type 'help' for available commands or 'quit' to exit.")

        while self.running:
            try:
                command_input = input("Todo App> ").strip()
                if not command_input:
                    continue

                logger.info(f"Processing command: {command_input}")
                result = self.process_command(command_input)
                if result:
                    print(result)

            except KeyboardInterrupt:
                logger.info("Application interrupted by user")
                print("\nGoodbye!")
                break
            except EOFError:
                logger.info("Application ended by EOF")
                print("\nGoodbye!")
                break

    def process_command(self, command_input: str) -> str:
        """
        Process a single command input from the user.

        Args:
            command_input: The raw command string from user input

        Returns:
            String response to display to the user
        """
        parts = command_input.split()
        if not parts:
            return ""

        command = parts[0].lower()

        if command in ["quit", "exit"]:
            self.running = False
            return "Goodbye!"
        elif command == "help":
            return self.show_help()
        elif command == "add":
            return self.handle_add(parts)
        elif command in ["view", "list"]:
            return self.handle_view(parts)
        elif command == "update":
            return self.handle_update(parts)
        elif command == "delete":
            return self.handle_delete(parts)
        elif command == "complete":
            return self.handle_complete(parts)
        elif command == "incomplete":
            return self.handle_incomplete(parts)
        else:
            return f"Unknown command: {command}. Type 'help' for available commands."

    def handle_add(self, parts: List[str]) -> str:
        """
        Handle the 'add' command.

        Args:
            parts: List of command parts [command, title]

        Returns:
            String response to display to the user
        """
        if len(parts) < 2:
            return "Usage: add \"todo title\""

        # Reconstruct the title from the remaining parts
        title = " ".join(parts[1:]).strip('"\'')
        result = self.handlers.handle_add(title)
        return result["message"]

    def handle_view(self, parts: List[str]) -> str:
        """
        Handle the 'view' command.

        Args:
            parts: List of command parts [command, optional_id]

        Returns:
            String response to display to the user
        """
        if len(parts) == 1:
            # View all todos
            result = self.handlers.handle_view()
        elif len(parts) == 2:
            # View specific todo
            try:
                todo_id = int(parts[1])
                result = self.handlers.handle_view(todo_id)
            except ValueError:
                return "Error: Invalid ID format"
        else:
            return "Usage: view [id] (optional id to view specific todo)"

        return result["message"]

    def handle_update(self, parts: List[str]) -> str:
        """
        Handle the 'update' command.

        Args:
            parts: List of command parts [command, id, new_title]

        Returns:
            String response to display to the user
        """
        if len(parts) < 3:
            return "Usage: update id \"new title\""

        try:
            todo_id = int(parts[1])
        except ValueError:
            return "Error: Invalid ID format"

        # Reconstruct the new title from the remaining parts
        new_title = " ".join(parts[2:]).strip('"\'')
        result = self.handlers.handle_update(todo_id, new_title)
        return result["message"]

    def handle_delete(self, parts: List[str]) -> str:
        """
        Handle the 'delete' command.

        Args:
            parts: List of command parts [command, id]

        Returns:
            String response to display to the user
        """
        if len(parts) != 2:
            return "Usage: delete id"

        try:
            todo_id = int(parts[1])
            result = self.handlers.handle_delete(todo_id)
            return result["message"]
        except ValueError:
            return "Error: Invalid ID format"

    def handle_complete(self, parts: List[str]) -> str:
        """
        Handle the 'complete' command.

        Args:
            parts: List of command parts [command, id]

        Returns:
            String response to display to the user
        """
        if len(parts) != 2:
            return "Usage: complete id"

        try:
            todo_id = int(parts[1])
            result = self.handlers.handle_complete(todo_id)
            return result["message"]
        except ValueError:
            return "Error: Invalid ID format"

    def handle_incomplete(self, parts: List[str]) -> str:
        """
        Handle the 'incomplete' command.

        Args:
            parts: List of command parts [command, id]

        Returns:
            String response to display to the user
        """
        if len(parts) != 2:
            return "Usage: incomplete id"

        try:
            todo_id = int(parts[1])
            result = self.handlers.handle_incomplete(todo_id)
            return result["message"]
        except ValueError:
            return "Error: Invalid ID format"

    def show_help(self) -> str:
        """
        Show help information with available commands.

        Returns:
            Help text to display to the user
        """
        help_text = """
Available commands:
  add "title"          - Add a new todo
  view [id]            - View all todos or a specific todo by ID
  update id "title"    - Update a todo's title
  delete id            - Delete a todo by ID
  complete id          - Mark a todo as complete
  incomplete id        - Mark a todo as incomplete
  help                 - Show this help message
  quit/exit            - Exit the application
        """.strip()
        return help_text