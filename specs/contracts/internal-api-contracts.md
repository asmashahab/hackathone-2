# Phase I: Internal API Contracts

**Project:** Todo Console Application
**Phase:** Phase I - In-Memory Python Console App
**Version:** 1.0.0
**Created:** 2026-02-08
**Last Updated:** 2026-02-08

---

## Overview

This document defines the internal API contracts between the four layers of the application. These contracts ensure that each layer can be developed and tested independently.

**Layers:**
1. **Data Layer** (models.py) - Task and TaskStorage
2. **Validation Layer** (validators.py) - Input validation functions
3. **Business Logic Layer** (task_manager.py) - TaskManager
4. **UI Layer** (main.py) - User interface handlers

---

## Data Layer Contracts

### Contract: Task Class

**Purpose:** Represent a single todo task

**Interface:**
```python
class Task:
    """Represents a single todo task."""

    def __init__(
        self,
        id: int,
        title: str,
        description: str = "",
        completed: bool = False
    ) -> None:
        """
        Initialize a task.

        Args:
            id: Unique task identifier
            title: Task title (will be stripped of whitespace)
            description: Optional task description
            completed: Completion status (default: False)
        """
        pass

    # Public attributes
    id: int
    title: str
    description: str
    completed: bool
    created_at: datetime  # Optional for Phase I
```

**Guarantees:**
- `id` is immutable after creation
- `title` is stripped of leading/trailing whitespace
- `description` defaults to empty string
- `completed` defaults to False
- All attributes are publicly accessible

**Invariants:**
- `id` is always a positive integer
- `title` is never empty (validation happens before Task creation)
- `completed` is always a boolean

---

### Contract: TaskStorage Class

**Purpose:** Manage in-memory task storage

**Interface:**
```python
class TaskStorage:
    """Manages in-memory task storage."""

    def __init__(self) -> None:
        """Initialize empty task storage."""
        pass

    def add_task(self, task: Task) -> None:
        """
        Add a task to storage.

        Args:
            task: Task object to add

        Postconditions:
            - Task is stored with task.id as key
            - Task can be retrieved with get_task(task.id)
        """
        pass

    def get_task(self, task_id: int) -> Task | None:
        """
        Retrieve a task by ID.

        Args:
            task_id: ID of task to retrieve

        Returns:
            Task object if found, None otherwise

        Guarantees:
            - Returns None if task_id doesn't exist
            - Returns same Task object that was added
        """
        pass

    def get_all_tasks(self) -> list[Task]:
        """
        Retrieve all tasks.

        Returns:
            List of all Task objects

        Guarantees:
            - Returns empty list if no tasks
            - Returns list (not dict) for easy iteration
            - Order is not guaranteed (caller should sort)
        """
        pass

    def update_task(self, task_id: int, task: Task) -> bool:
        """
        Update a task in storage.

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
        pass

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task from storage.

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
        pass

    def get_next_id(self) -> int:
        """
        Get next available task ID.

        Returns:
            Next sequential ID

        Guarantees:
            - Returns sequential integers starting from 1
            - Each call increments the counter
            - IDs are never reused, even after deletion
        """
        pass
```

**Guarantees:**
- O(1) lookup by ID (dictionary-based)
- O(1) insertion and deletion
- IDs are sequential and never reused
- Thread-safe not required (single-user, single-threaded)

**Invariants:**
- `next_id` counter only increments, never decrements
- Task IDs in storage match Task.id attribute
- No duplicate IDs in storage

---

## Validation Layer Contracts

### Contract: validate_title

**Purpose:** Validate task title input

**Interface:**
```python
def validate_title(title: str) -> tuple[bool, str]:
    """
    Validate task title.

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
    pass
```

**Guarantees:**
- Always returns tuple of (bool, str)
- Error message is empty string if valid
- Error message is descriptive if invalid
- Whitespace is stripped before validation

---

### Contract: validate_description

**Purpose:** Validate task description input

**Interface:**
```python
def validate_description(description: str) -> tuple[bool, str]:
    """
    Validate task description.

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
    pass
```

**Guarantees:**
- Always returns tuple of (bool, str)
- Error message is empty string if valid
- Whitespace is NOT stripped (preserved)
- Empty description is valid

---

### Contract: validate_task_id

**Purpose:** Validate task ID input and existence

**Interface:**
```python
def validate_task_id(
    task_id_input: str,
    storage: TaskStorage
) -> tuple[bool, str, int]:
    """
    Validate task ID input.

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
    pass
```

**Guarantees:**
- Always returns tuple of (bool, str, int)
- Checks both format and existence
- Returns parsed integer even if not found (for error message)

---

## Business Logic Layer Contracts

### Contract: TaskManager Class

**Purpose:** Coordinate task operations and enforce business rules

**Interface:**
```python
class TaskManager:
    """Manages all task operations."""

    def __init__(self) -> None:
        """
        Initialize TaskManager with storage.

        Postconditions:
            - TaskStorage instance created
            - Ready to handle operations
        """
        pass

    def add_task(
        self,
        title: str,
        description: str = ""
    ) -> tuple[bool, str, int]:
        """
        Add a new task.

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
        pass

    def view_tasks(self) -> list[Task]:
        """
        Retrieve all tasks sorted by ID.

        Returns:
            List of Task objects sorted by ID (ascending)

        Guarantees:
            - Returns empty list if no tasks
            - Tasks are sorted by ID
            - Returns copy of tasks (not references)
        """
        pass

    def update_task(
        self,
        task_id: int,
        new_title: str | None = None,
        new_description: str | None = None
    ) -> tuple[bool, str]:
        """
        Update task title and/or description.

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
        pass

    def delete_task(self, task_id: int) -> tuple[bool, str, str]:
        """
        Delete a task.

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
        pass

    def mark_complete(self, task_id: int) -> tuple[bool, str, bool]:
        """
        Toggle task completion status.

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
        pass
```

**Guarantees:**
- All operations validate inputs before processing
- All operations return success/failure indication
- Error messages are descriptive and actionable
- No partial state changes (atomic operations)
- Business rules are enforced consistently

---

## UI Layer Contracts

### Contract: Command Handlers

**Purpose:** Handle user interaction for each command

**Interface:**
```python
def handle_add_task(manager: TaskManager) -> None:
    """
    Handle add task command.

    Behavior:
        1. Prompt user for title
        2. Prompt user for description (optional)
        3. Call manager.add_task()
        4. Display success or error message

    User Interaction:
        - "Enter task title:" prompt
        - "Enter task description (press Enter to skip):" prompt
        - Display result message
    """
    pass

def handle_view_tasks(manager: TaskManager) -> None:
    """
    Handle view tasks command.

    Behavior:
        1. Call manager.view_tasks()
        2. If empty, display friendly message
        3. If not empty, display formatted task list
        4. Display summary statistics

    Display Format:
        - Header with "Your Tasks"
        - Each task: "[{id}] {icon} {title}\n    Description: {desc}"
        - Summary: "Total: {total} tasks ({completed} completed, {pending} pending)"
    """
    pass

def handle_update_task(manager: TaskManager) -> None:
    """
    Handle update task command.

    Behavior:
        1. Prompt user for task ID
        2. Validate ID (show error if invalid)
        3. Show current task values
        4. Prompt for new title (Enter = keep current)
        5. Prompt for new description (Enter = keep current)
        6. Call manager.update_task()
        7. Display success or error message

    User Interaction:
        - "Enter task ID:" prompt
        - "Current task: {title}" display
        - "Enter new title (press Enter to keep current):" prompt
        - "Enter new description (press Enter to keep current):" prompt
        - Display result message
    """
    pass

def handle_delete_task(manager: TaskManager) -> None:
    """
    Handle delete task command.

    Behavior:
        1. Prompt user for task ID
        2. Validate ID (show error if invalid)
        3. Call manager.delete_task()
        4. Display success or error message

    User Interaction:
        - "Enter task ID:" prompt
        - Display result message
    """
    pass

def handle_mark_complete(manager: TaskManager) -> None:
    """
    Handle mark complete command.

    Behavior:
        1. Prompt user for task ID
        2. Validate ID (show error if invalid)
        3. Call manager.mark_complete()
        4. Display success or error message

    User Interaction:
        - "Enter task ID:" prompt
        - Display result message
    """
    pass
```

**Guarantees:**
- All handlers prompt for required inputs
- All handlers display clear feedback
- All handlers handle errors gracefully
- No handler crashes on invalid input

---

## Contract Verification

### How to Verify Contracts

**Data Layer:**
- Create Task with valid inputs → all attributes set correctly
- TaskStorage.add_task() → task retrievable with get_task()
- TaskStorage.get_next_id() → returns sequential IDs

**Validation Layer:**
- validate_title("valid") → (True, "")
- validate_title("") → (False, error_message)
- validate_description("x" * 1001) → (False, error_message)

**Business Logic Layer:**
- add_task with valid inputs → (True, message, task_id)
- add_task with invalid title → (False, error_message, 0)
- update_task with no changes → (False, error_message)

**UI Layer:**
- handle_add_task prompts for inputs → calls manager.add_task()
- handle_view_tasks displays all tasks → formatted correctly

---

## Contract Evolution

### Phase II Changes (Web Application)

**New Contracts:**
- REST API endpoints (external contracts)
- Database models (SQLModel)
- Authentication contracts (Better Auth)

**Modified Contracts:**
- TaskStorage → Database repository
- Add user_id to all operations
- Add pagination to view_tasks

### Phase III Changes (AI Chatbot)

**New Contracts:**
- MCP tool interfaces
- Conversation state management
- Natural language processing

**Modified Contracts:**
- Add conversational responses
- Add intent recognition
- Add context management

---

## References

- Specification: `specs/specs.md`
- Technical Plan: `specs/plan.md`
- Task Breakdown: `specs/tasks.md`

---

**Status:** Complete
**Last Updated:** 2026-02-08
**Next Review:** Before implementation starts
