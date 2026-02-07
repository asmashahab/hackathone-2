"""Business logic layer for the Todo Console Application.

This module provides the TaskManager class that coordinates task operations
and enforces business rules.
"""

from .models import Task, TaskStorage
from .validators import validate_title, validate_description


class TaskManager:
    """Manages all task operations.

    Coordinates between storage and validation layers to implement
    business logic for task operations.

    Attributes:
        storage: TaskStorage instance for managing tasks
    """

    def __init__(self) -> None:
        """Initialize TaskManager with storage.

        Postconditions:
            - TaskStorage instance created
            - Ready to handle operations
        """
        self.storage = TaskStorage()

    def add_task(
        self,
        title: str,
        description: str = ""
    ) -> tuple[bool, str, int]:
        """Add a new task.

        Args:
            title: Task title (required)
            description: Task description (optional)

        Returns:
            Tuple of (success, message, task_id)
            - (True, success_message, task_id) if successful
            - (False, error_message, 0) if validation fails

        Business Rules:
            - Title is validated before processing
            - Description is validated before processing
            - New task gets next sequential ID
            - New task starts with completed = False

        Success Message Format:
            "✓ Task added successfully! (ID: {id})"

        Guarantees:
            - Validation happens before any state changes
            - Task is stored if and only if validation passes
            - Returns task ID on success
        """
        # Validate title
        is_valid, error = validate_title(title)
        if not is_valid:
            return (False, f"[ERROR] {error}", 0)

        # Validate description
        is_valid, error = validate_description(description)
        if not is_valid:
            return (False, f"[ERROR] {error}", 0)

        # Get next ID
        task_id = self.storage.get_next_id()

        # Create task
        task = Task(id=task_id, title=title, description=description)

        # Add to storage
        self.storage.add_task(task)

        # Return success
        return (True, f"[OK] Task added successfully! (ID: {task_id})", task_id)

    def view_tasks(self) -> list[Task]:
        """Retrieve all tasks sorted by ID.

        Returns:
            List of Task objects sorted by ID (ascending)

        Guarantees:
            - Returns empty list if no tasks
            - Tasks are sorted by ID
            - Returns copy of tasks (not references)
        """
        # Get all tasks
        tasks = self.storage.get_all_tasks()

        # Sort by ID (ascending)
        tasks.sort(key=lambda t: t.id)

        return tasks

    def update_task(
        self,
        task_id: int,
        new_title: str | None = None,
        new_description: str | None = None
    ) -> tuple[bool, str]:
        """Update task title and/or description.

        Args:
            task_id: ID of task to update
            new_title: New title (None = keep current)
            new_description: New description (None = keep current)

        Returns:
            Tuple of (success, message)
            - (True, success_message) if successful
            - (False, error_message) if validation fails or task not found

        Business Rules:
            - Task must exist
            - At least one field must be updated
            - New values are validated before applying
            - Update is atomic (all or nothing)
            - Task ID and completed status remain unchanged

        Success Message Format:
            "✓ Task {id} updated successfully! Updated: {fields}"
            where {fields} is comma-separated list of updated fields

        Guarantees:
            - Validation happens before any state changes
            - Original values preserved if validation fails
            - Returns list of updated fields on success
        """
        # Get task
        task = self.storage.get_task(task_id)
        if task is None:
            return (False, f"[ERROR] Task with ID {task_id} not found")

        # Track which fields are being updated
        updated_fields = []

        # Validate and prepare new title if provided
        if new_title is not None and new_title != "":
            is_valid, error = validate_title(new_title)
            if not is_valid:
                return (False, f"[ERROR] {error}")
            updated_fields.append("title")

        # Validate and prepare new description if provided
        if new_description is not None and new_description != "":
            is_valid, error = validate_description(new_description)
            if not is_valid:
                return (False, f"[ERROR] {error}")
            updated_fields.append("description")

        # Check if at least one field is being updated
        if not updated_fields:
            return (False, "[ERROR] Please provide at least one field to update")

        # Apply updates
        if new_title is not None and new_title != "":
            task.title = new_title.strip()

        if new_description is not None and new_description != "":
            task.description = new_description

        # Save changes to file
        self.storage.save_to_file()

        # Return success
        fields_str = ", ".join(updated_fields)
        return (True, f"[OK] Task {task_id} updated successfully! Updated: {fields_str}")

    def delete_task(self, task_id: int) -> tuple[bool, str, str]:
        """Delete a task.

        Args:
            task_id: ID of task to delete

        Returns:
            Tuple of (success, message, deleted_title)
            - (True, success_message, title) if successful
            - (False, error_message, "") if task not found

        Business Rules:
            - Task must exist
            - Deletion is permanent (no undo)
            - Deleted IDs are never reused

        Success Message Format:
            "✓ Task {id} deleted successfully! Deleted: \"{title}\""

        Guarantees:
            - Task is removed from storage on success
            - Returns deleted task title for confirmation
        """
        # Get task to retrieve title
        task = self.storage.get_task(task_id)
        if task is None:
            return (False, f"[ERROR] Task with ID {task_id} not found", "")

        # Store title for confirmation
        deleted_title = task.title

        # Delete task
        self.storage.delete_task(task_id)

        # Return success
        return (True, f"[OK] Task {task_id} deleted successfully! Deleted: \"{deleted_title}\"", deleted_title)

    def mark_complete(self, task_id: int) -> tuple[bool, str, bool]:
        """Toggle task completion status.

        Args:
            task_id: ID of task to mark

        Returns:
            Tuple of (success, message, new_status)
            - (True, success_message, new_status) if successful
            - (False, error_message, False) if task not found

        Business Rules:
            - Task must exist
            - Status toggles: pending ↔ completed
            - Other task attributes remain unchanged
            - Can toggle multiple times

        Success Message Format:
            "✓ Task {id} marked as {status}!"
            where {status} is "complete" or "incomplete"

        Guarantees:
            - Status is toggled on success
            - Returns new status value
        """
        # Get task
        task = self.storage.get_task(task_id)
        if task is None:
            return (False, f"[ERROR] Task with ID {task_id} not found", False)

        # Toggle status
        task.completed = not task.completed

        # Save changes to file
        self.storage.save_to_file()

        # Determine status string
        status_str = "complete" if task.completed else "incomplete"

        # Return success
        return (True, f"[OK] Task {task_id} marked as {status_str}!", task.completed)
