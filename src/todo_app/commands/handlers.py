"""
Command handlers for the In-Memory Python Console Todo App.
"""
from typing import Optional, Dict, Any
from src.todo_app.storage.in_memory_store import InMemoryTodoStore


class CommandHandlers:
    """
    Handles all command operations for the todo app.
    """
    def __init__(self, store: InMemoryTodoStore):
        self.store = store

    def handle_add(self, title: str) -> Dict[str, Any]:
        """
        Handle the 'add' command to create a new todo.

        Args:
            title: The title of the new todo

        Returns:
            Dictionary with result information
        """
        if not title or not title.strip():
            return {
                "success": False,
                "message": "Error: Todo title cannot be empty"
            }

        todo = self.store.add_todo(title)
        return {
            "success": True,
            "message": f"Added todo #{todo.id}: {todo.title} (incomplete)",
            "todo": todo
        }

    def handle_view(self, todo_id: Optional[int] = None) -> Dict[str, Any]:
        """
        Handle the 'view' command to display todos.

        Args:
            todo_id: Optional ID of specific todo to view (None for all todos)

        Returns:
            Dictionary with result information
        """
        if todo_id is not None:
            # View specific todo
            todo = self.store.get_todo_by_id(todo_id)
            if todo is None:
                return {
                    "success": False,
                    "message": f"Error: Todo with ID {todo_id} not found"
                }

            status = "x" if todo.completed else " "
            return {
                "success": True,
                "message": f"{todo.id}. [{status}] {todo.title}",
                "todo": todo
            }
        else:
            # View all todos
            todos = self.store.get_all_todos()
            if not todos:
                return {
                    "success": True,
                    "message": "No todos found",
                    "todos": []
                }

            todo_list = []
            for todo in todos:
                status = "x" if todo.completed else " "
                todo_list.append(f"{todo.id}. [{status}] {todo.title}")

            return {
                "success": True,
                "message": "Todos:\n" + "\n".join(todo_list),
                "todos": todos
            }

    def handle_update(self, todo_id: int, new_title: str) -> Dict[str, Any]:
        """
        Handle the 'update' command to change a todo's title.

        Args:
            todo_id: ID of the todo to update
            new_title: New title for the todo

        Returns:
            Dictionary with result information
        """
        if not new_title or not new_title.strip():
            return {
                "success": False,
                "message": "Error: Todo title cannot be empty"
            }

        result = self.store.update_todo(todo_id, title=new_title)
        if result is None:
            return {
                "success": False,
                "message": f"Error: Todo with ID {todo_id} not found"
            }

        return {
            "success": True,
            "message": f"Todo #{result.id} updated: {result.title}"
        }

    def handle_complete(self, todo_id: int) -> Dict[str, Any]:
        """
        Handle the 'complete' command to mark a todo as complete.

        Args:
            todo_id: ID of the todo to mark as complete

        Returns:
            Dictionary with result information
        """
        result = self.store.update_todo(todo_id, completed=True)
        if result is None:
            return {
                "success": False,
                "message": f"Error: Todo with ID {todo_id} not found"
            }

        return {
            "success": True,
            "message": f"Todo #{result.id} marked as complete"
        }

    def handle_incomplete(self, todo_id: int) -> Dict[str, Any]:
        """
        Handle the 'incomplete' command to mark a todo as incomplete.

        Args:
            todo_id: ID of the todo to mark as incomplete

        Returns:
            Dictionary with result information
        """
        result = self.store.update_todo(todo_id, completed=False)
        if result is None:
            return {
                "success": False,
                "message": f"Error: Todo with ID {todo_id} not found"
            }

        return {
            "success": True,
            "message": f"Todo #{result.id} marked as incomplete"
        }

    def handle_delete(self, todo_id: int) -> Dict[str, Any]:
        """
        Handle the 'delete' command to remove a todo.

        Args:
            todo_id: ID of the todo to delete

        Returns:
            Dictionary with result information
        """
        success = self.store.delete_todo(todo_id)
        if not success:
            return {
                "success": False,
                "message": f"Error: Todo with ID {todo_id} not found"
            }

        return {
            "success": True,
            "message": f"Todo #{todo_id} deleted"
        }