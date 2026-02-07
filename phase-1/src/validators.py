"""Input validation functions for the Todo Console Application.

This module provides validation for task titles, descriptions, and task IDs.
All validation functions return tuples of (is_valid, error_message).
"""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .models import TaskStorage


# Error message constants
ERROR_MESSAGES = {
    "title_empty": "Task title cannot be empty",
    "title_too_long": "Title must be between 1 and 200 characters (current: {length})",
    "description_too_long": "Description must be max 1000 characters (current: {length})",
    "id_not_numeric": "Task ID must be a number",
    "id_not_found": "Task with ID {id} not found",
    "no_updates": "Please provide at least one field to update",
}


def validate_title(title: str) -> tuple[bool, str]:
    """Validate task title.

    Args:
        title: Title string to validate

    Returns:
        Tuple of (is_valid, error_message)
        - (True, "") if valid
        - (False, error_message) if invalid

    Validation Rules:
        - Title is stripped of leading/trailing whitespace
        - After stripping, title must not be empty
        - After stripping, title must be 1-200 characters

    Error Messages:
        - "Task title cannot be empty" if empty after stripping
        - "Title must be between 1 and 200 characters (current: {len})" if too long
    """
    # Strip whitespace
    title = title.strip()

    # Check if empty
    if not title:
        return (False, ERROR_MESSAGES["title_empty"])

    # Check length
    if len(title) > 200:
        return (False, ERROR_MESSAGES["title_too_long"].format(length=len(title)))

    return (True, "")


def validate_description(description: str) -> tuple[bool, str]:
    """Validate task description.

    Args:
        description: Description string to validate

    Returns:
        Tuple of (is_valid, error_message)
        - (True, "") if valid
        - (False, error_message) if invalid

    Validation Rules:
        - Description is NOT stripped (whitespace preserved)
        - Empty description is valid
        - Description must be max 1000 characters

    Error Messages:
        - "Description must be max 1000 characters (current: {len})" if too long
    """
    # Check length (no stripping for description)
    if len(description) > 1000:
        return (False, ERROR_MESSAGES["description_too_long"].format(length=len(description)))

    return (True, "")


def validate_task_id(
    task_id_input: str,
    storage: "TaskStorage"
) -> tuple[bool, str, int]:
    """Validate task ID input.

    Args:
        task_id_input: String input from user
        storage: TaskStorage instance to check existence

    Returns:
        Tuple of (is_valid, error_message, task_id)
        - (True, "", task_id) if valid
        - (False, error_message, 0) if invalid format
        - (False, error_message, task_id) if not found

    Validation Rules:
        - Input must be convertible to integer
        - Task ID must exist in storage

    Error Messages:
        - "Task ID must be a number" if not numeric
        - "Task with ID {id} not found" if doesn't exist
    """
    # Check if numeric
    try:
        task_id = int(task_id_input)
    except ValueError:
        return (False, ERROR_MESSAGES["id_not_numeric"], 0)

    # Check if exists
    if task_id not in storage.tasks:
        return (False, ERROR_MESSAGES["id_not_found"].format(id=task_id), task_id)

    return (True, "", task_id)
