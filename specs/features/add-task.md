# Feature Specification: Add Task

**Feature ID:** F-001
**Feature Name:** Add Task
**Priority:** Critical (P0)
**Status:** Draft → Ready for Implementation
**Created:** 2026-02-08
**Last Updated:** 2026-02-08

---

## Overview

Enable users to create new todo tasks with a title and optional description. Each task is assigned a unique ID and initialized with "pending" status.

---

## User Stories

### US-001: Add Task with Title Only
**As a** user
**I want to** add a task with just a title
**So that** I can quickly capture tasks without writing detailed descriptions

**Acceptance Criteria:**
- User can add a task by providing only a title
- Task is created with unique ID
- Task status is set to "pending" by default
- User receives confirmation with the task ID

### US-002: Add Task with Title and Description
**As a** user
**I want to** add a task with both title and description
**So that** I can provide context and details for complex tasks

**Acceptance Criteria:**
- User can add a task with both title and description
- Description is optional
- Both title and description are stored correctly
- User receives confirmation with the task ID

### US-003: Validation Feedback
**As a** user
**I want to** receive clear error messages for invalid inputs
**So that** I know how to correct my mistakes

**Acceptance Criteria:**
- Empty title shows error message
- Title exceeding 200 characters shows error message
- Description exceeding 1000 characters shows error message
- Error messages are clear and actionable

---

## Functional Requirements

### Input Specifications

| Field | Type | Required | Constraints | Default |
|-------|------|----------|-------------|---------|
| **title** | string | Yes | 1-200 characters, non-empty after strip | N/A |
| **description** | string | No | Max 1000 characters | Empty string |

### Output Specifications

**Success Response:**
```
✓ Task added successfully! (ID: {task_id})
```

**Error Responses:**
```
✗ Error: Task title cannot be empty
✗ Error: Title must be between 1 and 200 characters (current: {length})
✗ Error: Description must be max 1000 characters (current: {length})
```

### Task Object Structure

When a task is created, it must contain:
```python
{
    "id": int,              # Unique, auto-generated, sequential
    "title": str,           # User-provided, validated
    "description": str,     # User-provided or empty string
    "completed": bool,      # Always False for new tasks
    "created_at": datetime  # Timestamp of creation (optional for Phase I)
}
```

---

## Business Rules

### BR-001: Unique ID Generation
- Each task must have a unique integer ID
- IDs are sequential starting from 1
- IDs are never reused, even after deletion
- ID generation is automatic (user cannot specify ID)

### BR-002: Title Validation
- Title is mandatory
- Whitespace-only titles are invalid
- Leading and trailing whitespace should be stripped
- Title length is checked after stripping whitespace
- Minimum length: 1 character
- Maximum length: 200 characters

### BR-003: Description Validation
- Description is optional
- Empty description is allowed
- Description length: 0-1000 characters
- Leading and trailing whitespace should be preserved (user intent)

### BR-004: Initial Status
- All new tasks start with status = "pending" (completed = False)
- User cannot set initial status during creation
- Status can only be changed via "Mark Complete" feature

---

## User Interaction Flow

### Happy Path: Add Task with Title and Description

```
1. User selects "add" command
   → System: "Enter task title:"

2. User enters: "Buy groceries"
   → System: "Enter task description (press Enter to skip):"

3. User enters: "Milk, eggs, bread"
   → System validates inputs
   → System generates ID (e.g., 1)
   → System creates task object
   → System stores task in memory
   → System: "✓ Task added successfully! (ID: 1)"

4. User returns to main menu
```

### Alternative Path: Add Task with Title Only

```
1. User selects "add" command
   → System: "Enter task title:"

2. User enters: "Call dentist"
   → System: "Enter task description (press Enter to skip):"

3. User presses Enter (empty description)
   → System validates inputs
   → System generates ID (e.g., 2)
   → System creates task with empty description
   → System stores task in memory
   → System: "✓ Task added successfully! (ID: 2)"

4. User returns to main menu
```

### Error Path: Empty Title

```
1. User selects "add" command
   → System: "Enter task title:"

2. User presses Enter (empty input)
   → System: "✗ Error: Task title cannot be empty"
   → System: "Enter task title:"

3. User enters valid title
   → System continues with description prompt
```

### Error Path: Title Too Long

```
1. User selects "add" command
   → System: "Enter task title:"

2. User enters 250-character title
   → System: "✗ Error: Title must be between 1 and 200 characters (current: 250)"
   → System: "Enter task title:"

3. User enters shorter title
   → System continues with description prompt
```

---

## Edge Cases

### EC-001: Whitespace-Only Title
**Input:** "   " (spaces only)
**Expected:** After stripping, title is empty → Error message
**Handling:** Strip whitespace before validation

### EC-002: Title with Leading/Trailing Whitespace
**Input:** "  Buy groceries  "
**Expected:** Strip to "Buy groceries" and accept
**Handling:** Strip whitespace before storing

### EC-003: Description with Special Characters
**Input:** Description contains newlines, tabs, emojis, unicode
**Expected:** Accept as-is (within length limit)
**Handling:** No special character restrictions

### EC-004: Very Long Description
**Input:** 1500-character description
**Expected:** Error message with character count
**Handling:** Validate length before storing

### EC-005: Multiple Tasks with Same Title
**Input:** Two tasks both titled "Buy groceries"
**Expected:** Both accepted with different IDs
**Handling:** No uniqueness constraint on titles

### EC-006: First Task in Empty System
**Input:** Adding first task when no tasks exist
**Expected:** ID = 1, task stored successfully
**Handling:** Initialize ID counter at 1

### EC-007: Task After Deletions
**Input:** Tasks 1, 2, 3 exist. Delete task 2. Add new task.
**Expected:** New task gets ID = 4 (not reusing ID 2)
**Handling:** ID counter only increments, never decrements

---

## Validation Rules

### Title Validation Algorithm
```python
def validate_title(title: str) -> tuple[bool, str]:
    """
    Validate task title.

    Returns:
        (is_valid, error_message)
    """
    # Strip whitespace
    title = title.strip()

    # Check if empty
    if not title:
        return (False, "Task title cannot be empty")

    # Check length
    if len(title) > 200:
        return (False, f"Title must be between 1 and 200 characters (current: {len(title)})")

    return (True, "")
```

### Description Validation Algorithm
```python
def validate_description(description: str) -> tuple[bool, str]:
    """
    Validate task description.

    Returns:
        (is_valid, error_message)
    """
    # Check length (no stripping for description)
    if len(description) > 1000:
        return (False, f"Description must be max 1000 characters (current: {len(description)})")

    return (True, "")
```

---

## Data Storage

### In-Memory Storage Structure

**Option 1: List of Dictionaries**
```python
tasks = [
    {"id": 1, "title": "Buy groceries", "description": "Milk, eggs, bread", "completed": False},
    {"id": 2, "title": "Call dentist", "description": "", "completed": False},
]
```

**Option 2: Dictionary with ID as Key (Recommended)**
```python
tasks = {
    1: {"id": 1, "title": "Buy groceries", "description": "Milk, eggs, bread", "completed": False},
    2: {"id": 2, "title": "Call dentist", "description": "", "completed": False},
}
```

**Rationale for Option 2:**
- O(1) lookup by ID (faster for update, delete, mark complete)
- Easier to check if ID exists
- More efficient for large task lists

### ID Counter Management
```python
next_task_id = 1  # Global counter, increments after each task creation
```

---

## Error Handling

### Error Categories

| Error Type | Cause | User Message | Recovery |
|------------|-------|--------------|----------|
| **Empty Title** | User provides empty or whitespace-only title | "Task title cannot be empty" | Re-prompt for title |
| **Title Too Long** | Title exceeds 200 characters | "Title must be between 1 and 200 characters (current: {len})" | Re-prompt for title |
| **Description Too Long** | Description exceeds 1000 characters | "Description must be max 1000 characters (current: {len})" | Re-prompt for description |
| **System Error** | Unexpected exception during task creation | "An error occurred. Please try again." | Return to main menu |

### Error Handling Strategy
- Validate inputs before processing
- Provide specific, actionable error messages
- Allow user to retry without losing context
- Never crash the application
- Log errors for debugging (optional in Phase I)

---

## Performance Requirements

### Response Time
- Input validation: < 1ms
- Task creation: < 5ms
- Total operation time: < 10ms

### Memory Usage
- Per task: ~200 bytes (estimated)
- 1000 tasks: ~200KB
- Acceptable for in-memory storage

### Scalability
- Should handle 10,000+ tasks without performance degradation
- ID generation remains O(1)
- Task storage remains O(1) with dictionary structure

---

## Testing Scenarios

### Test Case 1: Valid Task with Title Only
**Input:**
- Title: "Buy groceries"
- Description: "" (empty)

**Expected Output:**
- Task created with ID 1
- Title: "Buy groceries"
- Description: ""
- Completed: False
- Confirmation message displayed

### Test Case 2: Valid Task with Title and Description
**Input:**
- Title: "Call dentist"
- Description: "Schedule cleaning appointment"

**Expected Output:**
- Task created with ID 2
- Title: "Call dentist"
- Description: "Schedule cleaning appointment"
- Completed: False
- Confirmation message displayed

### Test Case 3: Empty Title
**Input:**
- Title: ""

**Expected Output:**
- Error message: "Task title cannot be empty"
- Task not created
- User prompted to enter title again

### Test Case 4: Whitespace-Only Title
**Input:**
- Title: "   "

**Expected Output:**
- After stripping, title is empty
- Error message: "Task title cannot be empty"
- Task not created

### Test Case 5: Title at Maximum Length (200 chars)
**Input:**
- Title: "A" * 200

**Expected Output:**
- Task created successfully
- Title stored as-is

### Test Case 6: Title Exceeding Maximum Length
**Input:**
- Title: "A" * 201

**Expected Output:**
- Error message: "Title must be between 1 and 200 characters (current: 201)"
- Task not created

### Test Case 7: Description at Maximum Length (1000 chars)
**Input:**
- Title: "Long task"
- Description: "A" * 1000

**Expected Output:**
- Task created successfully
- Description stored as-is

### Test Case 8: Description Exceeding Maximum Length
**Input:**
- Title: "Long task"
- Description: "A" * 1001

**Expected Output:**
- Error message: "Description must be max 1000 characters (current: 1001)"
- Task not created

### Test Case 9: Multiple Tasks
**Input:**
- Add 3 tasks sequentially

**Expected Output:**
- Task 1: ID = 1
- Task 2: ID = 2
- Task 3: ID = 3
- All tasks stored correctly

### Test Case 10: Special Characters in Title
**Input:**
- Title: "Buy 🛒 groceries & fruits!"

**Expected Output:**
- Task created successfully
- Title stored with special characters intact

---

## Acceptance Criteria Summary

### Must Have (P0)
- ✅ User can add task with title only
- ✅ User can add task with title and description
- ✅ Each task gets unique, sequential ID
- ✅ New tasks have "pending" status
- ✅ Title validation (1-200 characters, non-empty)
- ✅ Description validation (0-1000 characters)
- ✅ Clear error messages for invalid inputs
- ✅ Confirmation message with task ID
- ✅ Task stored in memory correctly

### Should Have (P1)
- ✅ Whitespace trimming for titles
- ✅ Graceful handling of edge cases
- ✅ Consistent error message format

### Nice to Have (P2)
- ⏭️ Created timestamp (for future phases)
- ⏭️ Input history/autocomplete (future enhancement)

---

## Dependencies

### Depends On
- Constitution principles (defined)
- Task data model (defined in overview)
- In-memory storage structure (defined in this spec)

### Required By
- View Tasks (needs tasks to display)
- Update Task (needs tasks to update)
- Delete Task (needs tasks to delete)
- Mark Complete (needs tasks to mark)

---

## Implementation Notes

### Suggested Code Structure
```python
# models.py
class Task:
    def __init__(self, id: int, title: str, description: str = ""):
        self.id = id
        self.title = title.strip()
        self.description = description
        self.completed = False
        self.created_at = datetime.now()

# validators.py
def validate_title(title: str) -> tuple[bool, str]:
    # Implementation as shown above

def validate_description(description: str) -> tuple[bool, str]:
    # Implementation as shown above

# task_manager.py
class TaskManager:
    def __init__(self):
        self.tasks = {}
        self.next_id = 1

    def add_task(self, title: str, description: str = "") -> tuple[bool, str, int]:
        # Validate inputs
        # Create task
        # Store task
        # Return (success, message, task_id)
```

### Key Implementation Considerations
- Use dictionary for O(1) task lookup
- Validate inputs before creating task object
- Return clear success/error messages
- Maintain ID counter as instance variable
- Keep business logic separate from UI logic

---

## Future Enhancements (Out of Scope for Phase I)

- ⏭️ Task categories/tags
- ⏭️ Task priorities
- ⏭️ Due dates
- ⏭️ Recurring tasks
- ⏭️ Task templates
- ⏭️ Bulk task import
- ⏭️ Undo/redo functionality

---

## References

- Overview Specification: `specs/overview.md`
- Constitution: `.specify/memory/constitution.md`
- Related Features: View Tasks, Update Task, Delete Task, Mark Complete

---

**Status:** Ready for Plan Generation
**Next Step:** Create plan for implementing Add Task feature
**Estimated Complexity:** Low (foundational feature)
