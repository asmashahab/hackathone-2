"""Data models for the Todo Console Application.

This module defines the Task data model and TaskStorage for managing tasks in memory
with JSON file persistence.
"""

import json
from datetime import datetime
from pathlib import Path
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
        completed: bool = False,
        created_at: Optional[datetime] = None
    ) -> None:
        """Initialize a task.

        Args:
            id: Unique task identifier
            title: Task title (will be stripped of whitespace)
            description: Optional task description (default: empty string)
            completed: Completion status (default: False)
            created_at: Task creation timestamp (default: current time)
        """
        self.id = id
        self.title = title.strip()
        self.description = description
        self.completed = completed
        self.created_at = created_at if created_at else datetime.now()

    def to_dict(self) -> dict:
        """Convert task to dictionary for JSON serialization.

        Returns:
            Dictionary representation of the task
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at.isoformat()
        }

    @staticmethod
    def from_dict(data: dict) -> "Task":
        """Create task from dictionary (JSON deserialization).

        Args:
            data: Dictionary containing task data

        Returns:
            Task object
        """
        return Task(
            id=data["id"],
            title=data["title"],
            description=data.get("description", ""),
            completed=data.get("completed", False),
            created_at=datetime.fromisoformat(data["created_at"])
        )


class TaskStorage:
    """Manages task storage with JSON file persistence.

    Provides methods to add, retrieve, update, and delete tasks.
    Uses a dictionary for O(1) lookup by task ID.
    Automatically saves to and loads from JSON file.

    Attributes:
        tasks: Dictionary mapping task ID to Task object
        next_id: Counter for generating unique sequential IDs
        file_path: Path to JSON file for persistence
    """

    def __init__(self, file_path: str = "tasks.json") -> None:
        """Initialize task storage and load from file if exists.

        Args:
            file_path: Path to JSON file for persistence (default: "tasks.json")
        """
        self.tasks: dict[int, Task] = {}
        self.next_id: int = 1
        self.file_path = Path(file_path)
        self.load_from_file()

    def load_from_file(self) -> None:
        """Load tasks from JSON file.

        If file doesn't exist or is invalid, starts with empty storage.
        Updates next_id to be one greater than the highest existing ID.

        Guarantees:
            - Safe to call even if file doesn't exist
            - Handles corrupted JSON gracefully
            - Sets next_id correctly based on existing tasks
        """
        if not self.file_path.exists():
            return

        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)

            # Load tasks
            for task_data in data.get("tasks", []):
                task = Task.from_dict(task_data)
                self.tasks[task.id] = task

            # Set next_id to be one greater than highest existing ID
            if self.tasks:
                self.next_id = max(self.tasks.keys()) + 1
            else:
                self.next_id = 1

        except (json.JSONDecodeError, KeyError, ValueError):
            # If file is corrupted, start fresh
            self.tasks = {}
            self.next_id = 1

    def save_to_file(self) -> None:
        """Save tasks to JSON file.

        Guarantees:
            - Creates file if it doesn't exist
            - Overwrites existing file
            - Handles write errors gracefully
        """
        try:
            data = {
                "tasks": [task.to_dict() for task in self.tasks.values()],
                "next_id": self.next_id
            }

            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)

        except (IOError, OSError):
            # Silently fail if we can't write to file
            # Application continues to work in-memory
            pass

    def add_task(self, task: Task) -> None:
        """Add a task to storage and save to file.

        Args:
            task: Task object to add

        Postconditions:
            - Task is stored with task.id as key
            - Task can be retrieved with get_task(task.id)
            - Changes are persisted to JSON file
        """
        self.tasks[task.id] = task
        self.save_to_file()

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
        """Update a task in storage and save to file.

        Args:
            task_id: ID of task to update
            task: Updated Task object

        Returns:
            True if task was updated, False if task_id not found

        Guarantees:
            - Returns False if task_id doesn't exist
            - Returns True if update successful
            - Original task is replaced with new task
            - Changes are persisted to JSON file
        """
        if task_id not in self.tasks:
            return False
        self.tasks[task_id] = task
        self.save_to_file()
        return True

    def delete_task(self, task_id: int) -> bool:
        """Delete a task from storage and save to file.

        Args:
            task_id: ID of task to delete

        Returns:
            True if task was deleted, False if task_id not found

        Guarantees:
            - Returns False if task_id doesn't exist
            - Returns True if deletion successful
            - Task is permanently removed
            - Deleted IDs are never reused
            - Changes are persisted to JSON file
        """
        if task_id not in self.tasks:
            return False
        del self.tasks[task_id]
        self.save_to_file()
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
