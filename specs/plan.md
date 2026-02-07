# Phase I: Todo Console App - Technical Plan

**Project:** Todo Console Application
**Phase:** Phase I - In-Memory Python Console App
**Version:** 1.0.0
**Status:** Draft → Ready for Task Breakdown
**Created:** 2026-02-08
**Last Updated:** 2026-02-08

---

## Executive Summary

This document defines the technical architecture and implementation approach for the Phase I Todo Console Application. It translates the requirements from `specs.md` into a concrete technical design that can be broken down into actionable tasks.

**Key Principle:** All code will be generated via Spec-Driven Development using Claude Code. This plan provides the blueprint for that generation.

---

## System Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    User Interface Layer                  │
│                      (main.py)                           │
│  - Welcome screen                                        │
│  - Command input/output                                  │
│  - User prompts and feedback                             │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                  Business Logic Layer                    │
│                  (task_manager.py)                       │
│  - Task operations (add, view, update, delete, complete) │
│  - Business rules enforcement                            │
│  - Coordination between components                       │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                   Validation Layer                       │
│                   (validators.py)                        │
│  - Input validation (title, description, task ID)       │
│  - Error message generation                              │
└─────────────────────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                     Data Layer                           │
│                    (models.py)                           │
│  - Task data model                                       │
│  - In-memory storage (dictionary)                        │
│  - ID counter management                                 │
└─────────────────────────────────────────────────────────┘
```

### Design Principles

1. **Separation of Concerns:** Each layer has a single, clear responsibility
2. **Dependency Direction:** UI → Business Logic → Validation → Data (one-way flow)
3. **Testability:** Business logic is independent of I/O operations
4. **Simplicity:** Minimal abstractions, straightforward implementation
5. **Type Safety:** Type hints throughout for clarity and error prevention

---

## Component Breakdown

### Component 1: Data Layer (models.py)

**Responsibility:** Define task data structure and manage in-memory storage

**Classes:**
```python
class Task:
    """Represents a single todo task."""
    def __init__(self, id: int, title: str, description: str = "")

class TaskStorage:
    """Manages in-memory task storage."""
    def __init__(self)
    def add_task(self, task: Task) -> None
    def get_task(self, task_id: int) -> Task | None
    def get_all_tasks(self) -> list[Task]
    def update_task(self, task_id: int, task: Task) -> bool
    def delete_task(self, task_id: int) -> bool
    def get_next_id(self) -> int
```

**Data Structures:**
- `tasks: dict[int, Task]` - Dictionary mapping task ID to Task object
- `next_id: int` - Counter for generating unique IDs

**Key Decisions:**
- Use dictionary for O(1) lookup by ID
- Task class for type safety and clarity
- TaskStorage class encapsulates storage logic
- ID counter managed internally

---

### Component 2: Validation Layer (validators.py)

**Responsibility:** Validate all user inputs and generate error messages

**Functions:**
```python
def validate_title(title: str) -> tuple[bool, str]:
    """Validate task title. Returns (is_valid, error_message)."""

def validate_description(description: str) -> tuple[bool, str]:
    """Validate task description. Returns (is_valid, error_message)."""

def validate_task_id(task_id_input: str, storage: TaskStorage) -> tuple[bool, str, int]:
    """Validate task ID. Returns (is_valid, error_message, task_id)."""

def validate_update_input(new_title: str, new_description: str) -> tuple[bool, str]:
    """Validate update inputs. Returns (is_valid, error_message)."""
```

**Validation Rules:**
- **Title:** 1-200 characters after stripping, non-empty
- **Description:** 0-1000 characters, no stripping
- **Task ID:** Numeric, positive integer, must exist in storage

**Error Message Format:**
```python
ERROR_MESSAGES = {
    "title_empty": "Task title cannot be empty",
    "title_too_long": "Title must be between 1 and 200 characters (current: {length})",
    "description_too_long": "Description must be max 1000 characters (current: {length})",
    "id_not_numeric": "Task ID must be a number",
    "id_not_found": "Task with ID {id} not found",
    "no_updates": "Please provide at least one field to update",
}
```

---

### Component 3: Business Logic Layer (task_manager.py)

**Responsibility:** Implement task operations and enforce business rules

**Class:**
```python
class TaskManager:
    """Manages all task operations."""

    def __init__(self, storage: TaskStorage, validator: Validator)

    # Core operations
    def add_task(self, title: str, description: str = "") -> tuple[bool, str, int]
    def view_tasks(self) -> list[Task]
    def update_task(self, task_id: int, new_title: str = None,
                   new_description: str = None) -> tuple[bool, str]
    def delete_task(self, task_id: int) -> tuple[bool, str, str]
    def mark_complete(self, task_id: int) -> tuple[bool, str, bool]

    # Helper methods
    def _format_task_for_display(self, task: Task) -> str
    def _calculate_statistics(self, tasks: list[Task]) -> tuple[int, int, int]
```

**Return Value Pattern:**
- Success operations: `(True, success_message, additional_data)`
- Failed operations: `(False, error_message, None)`

**Business Rules Enforcement:**
- ID generation (sequential, never reused)
- Status initialization (always pending for new tasks)
- Atomic updates (validate before applying)
- Status preservation (update doesn't change status)

---

### Component 4: User Interface Layer (main.py)

**Responsibility:** Handle user interaction and display

**Functions:**
```python
def main() -> None:
    """Main application entry point."""

def display_welcome() -> None:
    """Display welcome message and available commands."""

def get_command() -> str:
    """Get command input from user."""

def handle_add_task(manager: TaskManager) -> None:
    """Handle add task command."""

def handle_view_tasks(manager: TaskManager) -> None:
    """Handle view tasks command."""

def handle_update_task(manager: TaskManager) -> None:
    """Handle update task command."""

def handle_delete_task(manager: TaskManager) -> None:
    """Handle delete task command."""

def handle_mark_complete(manager: TaskManager) -> None:
    """Handle mark complete command."""

def display_error(message: str) -> None:
    """Display error message."""

def display_success(message: str) -> None:
    """Display success message."""
```

**UI Flow:**
```
1. Display welcome screen
2. Loop:
   a. Display command prompt
   b. Get user command
   c. Route to appropriate handler
   d. Display result
   e. Continue or exit
```

---

## Module Structure

### Project Directory Layout

```
hackathon-2/
├── .specify/
│   ├── memory/
│   │   └── constitution.md
│   └── templates/
├── specs/
│   ├── specs.md
│   ├── plan.md (this file)
│   └── tasks.md (to be created)
├── history/
│   └── prompts/
│       ├── constitution/
│       └── todo-console-app/
├── src/
│   ├── __init__.py
│   ├── main.py              # Entry point, UI layer
│   ├── task_manager.py      # Business logic layer
│   ├── validators.py        # Validation layer
│   └── models.py            # Data layer
├── tests/ (optional for Phase I)
│   ├── test_models.py
│   ├── test_validators.py
│   └── test_task_manager.py
├── README.md
├── CLAUDE.md
└── requirements.txt (if needed)
```

### Module Dependencies

```
main.py
  └─> task_manager.py
        ├─> validators.py
        └─> models.py
```

**Dependency Rules:**
- `main.py` depends on `task_manager.py` only
- `task_manager.py` depends on `validators.py` and `models.py`
- `validators.py` depends on `models.py` (for TaskStorage type)
- `models.py` has no dependencies (pure data layer)

---

## Data Flow

### Add Task Flow

```
User Input (title, description)
    ↓
main.py: handle_add_task()
    ↓
task_manager.py: add_task()
    ↓
validators.py: validate_title(), validate_description()
    ↓ (if valid)
models.py: TaskStorage.get_next_id()
    ↓
models.py: Task.__init__()
    ↓
models.py: TaskStorage.add_task()
    ↓
task_manager.py: return (True, success_message, task_id)
    ↓
main.py: display_success()
```

### View Tasks Flow

```
User Command (list/view)
    ↓
main.py: handle_view_tasks()
    ↓
task_manager.py: view_tasks()
    ↓
models.py: TaskStorage.get_all_tasks()
    ↓
task_manager.py: sort by ID, format for display
    ↓
task_manager.py: calculate statistics
    ↓
main.py: display formatted output
```

### Update Task Flow

```
User Input (task_id, new_title, new_description)
    ↓
main.py: handle_update_task()
    ↓
task_manager.py: update_task()
    ↓
validators.py: validate_task_id()
    ↓ (if valid)
validators.py: validate_title(), validate_description()
    ↓ (if valid)
models.py: TaskStorage.get_task()
    ↓
models.py: Task.title = new_title (if provided)
models.py: Task.description = new_description (if provided)
    ↓
task_manager.py: return (True, success_message)
    ↓
main.py: display_success()
```

### Delete Task Flow

```
User Input (task_id)
    ↓
main.py: handle_delete_task()
    ↓
task_manager.py: delete_task()
    ↓
validators.py: validate_task_id()
    ↓ (if valid)
models.py: TaskStorage.get_task() (to get title for confirmation)
    ↓
models.py: TaskStorage.delete_task()
    ↓
task_manager.py: return (True, success_message, deleted_title)
    ↓
main.py: display_success()
```

### Mark Complete Flow

```
User Input (task_id)
    ↓
main.py: handle_mark_complete()
    ↓
task_manager.py: mark_complete()
    ↓
validators.py: validate_task_id()
    ↓ (if valid)
models.py: TaskStorage.get_task()
    ↓
models.py: Task.completed = not Task.completed (toggle)
    ↓
task_manager.py: return (True, success_message, new_status)
    ↓
main.py: display_success()
```

---

## Implementation Approach

### Phase 1: Foundation (Models & Storage)

**Goal:** Establish data layer

**Tasks:**
1. Create `models.py` with Task class
2. Implement TaskStorage class with dictionary storage
3. Implement ID counter management
4. Add type hints and docstrings

**Acceptance:**
- Task objects can be created
- Tasks can be stored and retrieved by ID
- IDs are generated sequentially

---

### Phase 2: Validation Layer

**Goal:** Implement input validation

**Tasks:**
1. Create `validators.py`
2. Implement title validation
3. Implement description validation
4. Implement task ID validation
5. Define error message constants

**Acceptance:**
- All validation functions return (bool, str) tuples
- Error messages are clear and actionable
- Edge cases handled (whitespace, special chars, etc.)

---

### Phase 3: Business Logic Layer

**Goal:** Implement task operations

**Tasks:**
1. Create `task_manager.py` with TaskManager class
2. Implement add_task() with validation
3. Implement view_tasks() with formatting
4. Implement update_task() with partial updates
5. Implement delete_task() with confirmation
6. Implement mark_complete() with toggle
7. Add helper methods for formatting and statistics

**Acceptance:**
- All operations work correctly
- Business rules enforced
- Return values follow pattern
- No direct I/O (testable)

---

### Phase 4: User Interface Layer

**Goal:** Implement CLI interface

**Tasks:**
1. Create `main.py` with main() function
2. Implement welcome screen display
3. Implement command input loop
4. Implement command routing
5. Implement handler for each command (add, view, update, delete, complete)
6. Implement display functions (error, success)
7. Add exit functionality

**Acceptance:**
- User can interact with all features
- Clear prompts and feedback
- Graceful error handling
- Can exit cleanly

---

### Phase 5: Integration & Testing

**Goal:** Ensure all components work together

**Tasks:**
1. Test each feature end-to-end
2. Test edge cases
3. Test error handling
4. Verify all acceptance criteria
5. Manual testing of user journeys

**Acceptance:**
- All features work correctly
- All edge cases handled
- No crashes
- User experience is smooth

---

## Technology Decisions

### Python Version: 3.13+

**Rationale:**
- Latest features and performance improvements
- Type hints support (PEP 484, 585, 604)
- Pattern matching (if needed)
- Better error messages

### Type Hints Strategy

**Approach:** Use type hints throughout

**Examples:**
```python
def add_task(self, title: str, description: str = "") -> tuple[bool, str, int]:
    """Add a new task."""
    pass

def get_task(self, task_id: int) -> Task | None:
    """Get task by ID, or None if not found."""
    pass
```

**Benefits:**
- Better IDE support
- Clearer function contracts
- Easier to understand code
- Catches type errors early

### Data Structure: Dictionary

**Choice:** `dict[int, Task]` for task storage

**Rationale:**
- O(1) lookup by ID
- O(1) insertion and deletion
- Easy to check if ID exists
- Natural mapping of ID to task

**Alternative Considered:** List of tasks
- Rejected: O(n) lookup by ID
- Would need linear search for update/delete/mark complete

### Error Handling Pattern

**Choice:** Return tuples with (success, message, data)

**Rationale:**
- Explicit success/failure indication
- Error messages included in return value
- No exceptions for expected failures (invalid input)
- Easier to test

**Pattern:**
```python
# Success
return (True, "✓ Task added successfully! (ID: 1)", 1)

# Failure
return (False, "✗ Error: Task title cannot be empty", None)
```

---

## Code Organization Principles

### Single Responsibility

Each module has one clear purpose:
- `models.py`: Data structures and storage
- `validators.py`: Input validation
- `task_manager.py`: Business logic
- `main.py`: User interface

### DRY (Don't Repeat Yourself)

- Validation logic centralized in `validators.py`
- Display formatting in helper functions
- Error messages in constants

### KISS (Keep It Simple, Stupid)

- No unnecessary abstractions
- Straightforward implementations
- Clear, readable code over clever code

### YAGNI (You Aren't Gonna Need It)

- No features beyond requirements
- No premature optimization
- No speculative generality

---

## Testing Strategy

### Manual Testing (Phase I)

**Approach:** Manual testing of all features and edge cases

**Test Scenarios:**
1. Add task with title only
2. Add task with title and description
3. Add task with invalid inputs (empty title, too long, etc.)
4. View empty task list
5. View task list with multiple tasks
6. Update task title only
7. Update task description only
8. Update both title and description
9. Update with invalid inputs
10. Delete task
11. Delete non-existent task
12. Mark task as complete
13. Mark task as incomplete (toggle)
14. Mark non-existent task
15. All user journeys from specs.md

**Test Checklist:**
- [ ] All features work correctly
- [ ] All edge cases handled
- [ ] All error messages clear
- [ ] No crashes
- [ ] User experience smooth

### Automated Testing (Optional for Phase I)

**If Time Permits:**
- Unit tests for validators
- Unit tests for TaskManager methods
- Integration tests for full flows

**Framework:** pytest (if implemented)

---

## Risk Mitigation

### Risk 1: Unclear Specifications

**Mitigation:** Comprehensive specs.md with detailed acceptance criteria
**Fallback:** Iterate on specs if Claude Code generates incorrect code

### Risk 2: Generated Code Doesn't Work

**Mitigation:** Detailed plan.md with clear implementation approach
**Fallback:** Refine plan and regenerate

### Risk 3: Missing Edge Cases

**Mitigation:** Extensive edge case documentation in specs.md
**Fallback:** Add edge cases to specs and regenerate

### Risk 4: Poor User Experience

**Mitigation:** User journey testing against specs
**Fallback:** Refine UI requirements in specs

### Risk 5: Time Pressure

**Mitigation:** Focus on basic features only, no scope creep
**Fallback:** Submit partial implementation if needed

---

## Performance Considerations

### Expected Performance

- **Startup:** < 1 second (Python interpreter + imports)
- **Add Task:** < 10ms (validation + dictionary insert)
- **View Tasks:** < 50ms for 1000 tasks (sort + format)
- **Update Task:** < 10ms (validation + dictionary update)
- **Delete Task:** < 10ms (dictionary delete)
- **Mark Complete:** < 10ms (dictionary lookup + toggle)

### Scalability

- **1000 tasks:** No performance issues expected
- **10,000 tasks:** View may take ~500ms (acceptable for Phase I)
- **100,000 tasks:** Not a concern for Phase I (in-memory limit)

### Optimization Strategy

- **Phase I:** No optimization needed (KISS principle)
- **Future:** If needed, add pagination for view, indexing for search

---

## Security Considerations

### Input Validation

- All user inputs validated before processing
- Length limits enforced (title 200, description 1000)
- No code injection possible (no eval, exec, or similar)

### Data Safety

- No file I/O (no file system access risks)
- No network I/O (no network security risks)
- In-memory only (data lost on exit, no persistence risks)

### Error Handling

- No sensitive information in error messages
- No stack traces shown to user (catch all exceptions)
- Graceful degradation (never crash)

---

## Deployment Considerations

### Installation

```bash
# Clone repository
git clone <repo-url>
cd hackathon-2

# Install UV (if not installed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install dependencies (if any)
uv pip install -r requirements.txt

# Run application
uv run python src/main.py
```

### Requirements

- Python 3.13+
- UV package manager
- Terminal with Unicode support (for ○ and ✓ characters)

### Platform Support

- Linux: Full support
- macOS: Full support
- Windows: Requires WSL 2 (as per hackathon requirements)

---

## Success Criteria

### Technical Success

- ✅ All modules implemented as designed
- ✅ All components integrate correctly
- ✅ All data flows work as specified
- ✅ Code follows PEP 8
- ✅ Type hints throughout
- ✅ Docstrings for all public functions

### Functional Success

- ✅ All 5 features working
- ✅ All acceptance criteria met
- ✅ All edge cases handled
- ✅ No crashes

### Process Success

- ✅ Code generated via Claude Code
- ✅ Plan followed during implementation
- ✅ PHRs created for major steps

---

## Next Steps

1. ✅ Constitution created
2. ✅ Specification created (specs.md)
3. ✅ Technical plan created (this document)
4. ⏭️ Break plan into tasks (specs/tasks.md)
5. ⏭️ Implement via Claude Code (following tasks)
6. ⏭️ Test and validate
7. ⏭️ Create demo video
8. ⏭️ Submit to hackathon

---

## References

- Specification: `specs/specs.md`
- Constitution: `.specify/memory/constitution.md`
- Hackathon Requirements: `Hackathon II - Todo Spec-Driven Development.md`

---

**Status:** Ready for Task Breakdown
**Approval Required:** Yes (review and approve before proceeding to tasks.md)
**Estimated Implementation Time:** 2-3 days with Claude Code
