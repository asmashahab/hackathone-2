"""Data models for the Todo Console Application.

This module defines the Task data model and TaskStorage for managing tasks in memory.
"""

from datetime import datetime
from typing import Optional


class Task:
    """Represents a single todo task.

    Attributes:
        id: Unique task identifier (immutable)
        title: Task title (stripped of whitespace)
        description: Optional task description
        completed: Completion status (True = completed, False = pending)
        created_at: Timestamp of task creation
    """

    def __init__(
        self,
        id: int,
        title: str,
        description: str = "",
        completed: bool = False
    ) -> None:
        """Initialize a task.

        Args:
            id: Unique task identifier
            title: Task title (will be stripped of whitespace)
            description: Optional task description (default: empty string)
            completed: Completion status (default: False)
        """
        self.id = id
        self.title = title.strip()
        self.description = description
        self.completed = completed
        self.created_at = datetime.now()


class TaskStorage:
    """Manages in-memory task storage.

    Provides methods to add, retrieve, update, and delete tasks.
    Uses a dictionary for O(1) lookup by task ID.

    Attributes:
        tasks: Dictionary mapping task ID to Task object
        next_id: Counter for generating unique sequential IDs
    """

    def __init__(self) -> None:
        """Initialize empty task storage."""
        self.tasks: dict[int, Task] = {}
        self.next_id: int = 1

    def add_task(self, task: Task) -> None:
        """Add a task to storage.

        Args:
            task: Task object to add

        Postconditions:
            - Task is stored with task.id as key
            - Task can be retrieved with get_task(task.id)
        """
        self.tasks[task.id] = task

    def get_task(self, task_id: int) -> Optional[Task]:
        """Retrieve a task by ID.

        Args:
            task_id: ID of task to retrieve

        Returns:
            Task object if found, None otherwise

        Guarantees:
            - Returns None if task_id doesn't exist
            - Returns same Task object that was added
        """
        return self.tasks.get(task_id)

    def get_all_tasks(self) -> list[Task]:
        """Retrieve all tasks.

        Returns:
            List of all Task objects

        Guarantees:
            - Returns empty list if no tasks
            - Returns list (not dict) for easy iteration
            - Order is not guaranteed (caller should sort)
        """
        return list(self.tasks.values())

    def update_task(self, task_id: int, task: Task) -> bool:
        """Update a task in storage.

        Args:
            task_id: ID of task to update
            task: Updated Task object

        Returns:
            True if task was updated, False if task_id not found

        Guarantees:
            - Returns False if task_id doesn't exist
            - Returns True if update successful
            - Original task is replaced with new task
        """
        if task_id not in self.tasks:
            return False
        self.tasks[task_id] = task
        return True

    def delete_task(self, task_id: int) -> bool:
        """Delete a task from storage.

        Args:
            task_id: ID of task to delete

        Returns:
            True if task was deleted, False if task_id not found

        Guarantees:
            - Returns False if task_id doesn't exist
            - Returns True if deletion successful
            - Task is permanently removed
            - Deleted IDs are never reused
        """
        if task_id not in self.tasks:
            return False
        del self.tasks[task_id]
        return True

    def get_next_id(self) -> int:
        """Get next available task ID.

        Returns:
            Next sequential ID

        Guarantees:
            - Returns sequential integers starting from 1
            - Each call increments the counter
            - IDs are never reused, even after deletion
        """
        current_id = self.next_id
        self.next_id += 1
        return current_id
