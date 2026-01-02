"""
Todo domain model for the In-Memory Python Console Todo App.
"""
from datetime import datetime
from dataclasses import dataclass


@dataclass
class Todo:
    """
    Represents a single todo item with ID, title, completion status, and creation timestamp.
    """
    id: int
    title: str
    completed: bool
    created_at: datetime

    def __post_init__(self):
        """Validate the todo after initialization."""
        if not isinstance(self.id, int) or self.id <= 0:
            raise ValueError("ID must be a positive integer")

        if not isinstance(self.title, str) or not self.title.strip():
            raise ValueError("Title must be a non-empty string")

        if not isinstance(self.completed, bool):
            raise ValueError("Completed must be a boolean value")

        if not isinstance(self.created_at, datetime):
            raise ValueError("Created_at must be a datetime object")