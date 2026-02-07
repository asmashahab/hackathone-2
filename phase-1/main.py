"""Main entry point for the Todo Console Application.

This module provides the command-line interface for managing todo tasks.
"""

from src.task_manager import TaskManager
from src.models import Task
from src.validators import validate_task_id


def display_welcome() -> None:
    """Display welcome message and available commands."""
    print("=" * 44)
    print("     Welcome to Todo Console App!       ")
    print("=" * 44)
    print()
    print("Available Commands:")
    print("  1. add      - Add a new task")
    print("  2. list     - View all tasks")
    print("  3. update   - Update a task")
    print("  4. delete   - Delete a task")
    print("  5. complete - Mark task as complete")
    print("  6. exit     - Exit application")
    print()


def get_command() -> str:
    """Get command input from user.

    Returns:
        Lowercase command string
    """
    return input("Enter command: ").strip().lower()


def display_success(message: str) -> None:
    """Display success message.

    Args:
        message: Success message to display
    """
    print(message)
    print()


def display_error(message: str) -> None:
    """Display error message.

    Args:
        message: Error message to display
    """
    print(message)
    print()


def handle_add_task(manager: TaskManager) -> None:
    """Handle add task command.

    Args:
        manager: TaskManager instance
    """
    print()
    title = input("Enter task title: ").strip()
    description = input("Enter task description (press Enter to skip): ").strip()

    success, message, task_id = manager.add_task(title, description)

    if success:
        display_success(message)
    else:
        display_error(message)


def format_task_display(task: Task) -> str:
    """Format a single task for display.

    Args:
        task: Task object to format

    Returns:
        Formatted string for display
    """
    status_icon = "[X]" if task.completed else "[ ]"
    output = f"[{task.id}] {status_icon} {task.title}\n"

    if task.description:
        output += f"    Description: {task.description}\n"
    else:
        output += f"    Description: (none)\n"

    return output


def calculate_statistics(tasks: list[Task]) -> tuple[int, int, int]:
    """Calculate task statistics.

    Args:
        tasks: List of task objects

    Returns:
        Tuple of (total_count, completed_count, pending_count)
    """
    total = len(tasks)
    completed = sum(1 for task in tasks if task.completed)
    pending = total - completed

    return (total, completed, pending)


def handle_view_tasks(manager: TaskManager) -> None:
    """Handle view tasks command.

    Args:
        manager: TaskManager instance
    """
    print()
    tasks = manager.view_tasks()

    if not tasks:
        print("=" * 44)
        print("            Your Tasks                  ")
        print("=" * 44)
        print()
        print("No tasks yet! Add your first task to get started.")
        print()
        print("Tip: Use 'add' command to create a new task.")
        print()
        return

    # Display header
    print("=" * 44)
    print("            Your Tasks                  ")
    print("=" * 44)
    print()

    # Display each task
    for task in tasks:
        print(format_task_display(task))

    # Display summary
    total, completed, pending = calculate_statistics(tasks)
    task_word = "task" if total == 1 else "tasks"
    print(f"Total: {total} {task_word} ({completed} completed, {pending} pending)")
    print()


def handle_update_task(manager: TaskManager) -> None:
    """Handle update task command.

    Args:
        manager: TaskManager instance
    """
    print()
    task_id_input = input("Enter task ID: ").strip()

    # Validate task ID
    is_valid, error, task_id = validate_task_id(task_id_input, manager.storage)
    if not is_valid:
        display_error(f"[ERROR] {error}")
        print("Tip: Use 'list' command to see available tasks.")
        print()
        return

    # Get task to show current values
    task = manager.storage.get_task(task_id)
    if task:
        print(f"Current task: {task.title}")
        print()

    # Prompt for new values
    new_title = input("Enter new title (press Enter to keep current): ").strip()
    new_description = input("Enter new description (press Enter to keep current): ").strip()

    # Convert empty strings to None (keep current)
    new_title = new_title if new_title else None
    new_description = new_description if new_description else None

    # Call update
    success, message = manager.update_task(task_id, new_title, new_description)

    if success:
        display_success(message)
    else:
        display_error(message)


def handle_delete_task(manager: TaskManager) -> None:
    """Handle delete task command.

    Args:
        manager: TaskManager instance
    """
    print()
    task_id_input = input("Enter task ID: ").strip()

    # Validate task ID
    is_valid, error, task_id = validate_task_id(task_id_input, manager.storage)
    if not is_valid:
        display_error(f"[ERROR] {error}")
        print("Tip: Use 'list' command to see available tasks.")
        print()
        return

    # Call delete
    success, message, deleted_title = manager.delete_task(task_id)

    if success:
        display_success(message)
    else:
        display_error(message)


def handle_mark_complete(manager: TaskManager) -> None:
    """Handle mark complete command.

    Args:
        manager: TaskManager instance
    """
    print()
    task_id_input = input("Enter task ID: ").strip()

    # Validate task ID
    is_valid, error, task_id = validate_task_id(task_id_input, manager.storage)
    if not is_valid:
        display_error(f"[ERROR] {error}")
        print("Tip: Use 'list' command to see available tasks.")
        print()
        return

    # Call mark complete
    success, message, new_status = manager.mark_complete(task_id)

    if success:
        display_success(message)
    else:
        display_error(message)


def main() -> None:
    """Main application entry point."""
    # Initialize TaskManager
    manager = TaskManager()

    # Display welcome screen
    display_welcome()

    # Command loop
    while True:
        command = get_command()

        if command == "add":
            handle_add_task(manager)
        elif command == "list" or command == "view":
            handle_view_tasks(manager)
        elif command == "update":
            handle_update_task(manager)
        elif command == "delete":
            handle_delete_task(manager)
        elif command == "complete":
            handle_mark_complete(manager)
        elif command == "exit":
            print("Goodbye!")
            break
        else:
            print(f"[ERROR] Unknown command '{command}'")
            print("Available commands: add, list, update, delete, complete, exit")
            print()


if __name__ == "__main__":
    main()
