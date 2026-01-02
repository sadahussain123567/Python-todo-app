"""
In-memory storage implementation for the In-Memory Python Console Todo App.
"""
from datetime import datetime
from typing import Dict, List, Optional
from ..models.todo import Todo


class InMemoryTodoStore:
    """
    In-memory storage for Todo items using a dictionary for O(1) access.
    """
    def __init__(self):
        self.todos: Dict[int, Todo] = {}
        self.next_id: int = 1

    def add_todo(self, title: str) -> Todo:
        """
        Add a new todo with the given title.

        Args:
            title: The title/description of the todo

        Returns:
            The created Todo object with assigned ID and timestamp
        """
        todo_id = self.next_id
        self.next_id += 1

        todo = Todo(
            id=todo_id,
            title=title.strip(),
            completed=False,
            created_at=datetime.now()
        )

        self.todos[todo_id] = todo
        return todo

    def get_todo_by_id(self, todo_id: int) -> Optional[Todo]:
        """
        Retrieve a todo by its ID.

        Args:
            todo_id: The ID of the todo to retrieve

        Returns:
            The Todo object if found, None otherwise
        """
        return self.todos.get(todo_id)

    def get_all_todos(self) -> List[Todo]:
        """
        Retrieve all todos.

        Returns:
            A list of all Todo objects
        """
        return list(self.todos.values())

    def update_todo(self, todo_id: int, title: str = None, completed: bool = None) -> Optional[Todo]:
        """
        Update an existing todo.

        Args:
            todo_id: The ID of the todo to update
            title: New title (optional)
            completed: New completion status (optional)

        Returns:
            The updated Todo object if found, None otherwise
        """
        if todo_id not in self.todos:
            return None

        todo = self.todos[todo_id]

        if title is not None:
            todo.title = title.strip()
        if completed is not None:
            todo.completed = completed

        return todo

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo by its ID.

        Args:
            todo_id: The ID of the todo to delete

        Returns:
            True if the todo was deleted, False if it didn't exist
        """
        if todo_id not in self.todos:
            return False

        del self.todos[todo_id]
        return True