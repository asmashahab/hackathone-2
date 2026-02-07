# Phase I: Todo Console App - Specification

**Project:** Todo Console Application
**Phase:** Phase I - In-Memory Python Console App
**Version:** 1.0.0
**Status:** Draft → Ready for Planning
**Created:** 2026-02-08
**Last Updated:** 2026-02-08

---

## Executive Summary

Build a command-line todo application that stores tasks in memory using Spec-Driven Development with Claude Code and Spec-Kit Plus. This is Phase I of a five-phase evolution that will ultimately become a cloud-native AI chatbot.

**Core Objective:** Create a functional, user-friendly console application for managing todo tasks with 5 basic operations: Add, Delete, Update, View, and Mark Complete.

**Key Constraint:** All code must be generated via Spec-Driven Development using Claude Code. No manual coding allowed.

---

## Project Scope

### In Scope (Phase I - Basic Level)

1. **Add Task** - Create new todo items with title and optional description
2. **View Tasks** - Display all tasks with status indicators
3. **Update Task** - Modify existing task details (title and/or description)
4. **Delete Task** - Remove tasks from the list by ID
5. **Mark Complete** - Toggle task completion status

### Out of Scope (Future Phases)

- ❌ Intermediate features (Priorities, Tags, Search, Filter, Sort)
- ❌ Advanced features (Recurring Tasks, Due Dates, Reminders)
- ❌ Database or file persistence
- ❌ Web interface
- ❌ Authentication
- ❌ Multi-user support
- ❌ AI chatbot integration
- ❌ Cloud deployment

---

## User Personas

### Primary User: Individual Task Manager

**Profile:**
- Name: Alex
- Role: Student/Professional managing personal tasks
- Technical Level: Basic command-line familiarity
- Goals: Quick task management without complexity
- Pain Points: Needs simple, fast task tracking

**User Needs:**
- Add tasks quickly with minimal typing
- View all tasks at a glance
- Update tasks when requirements change
- Delete completed or irrelevant tasks
- Mark tasks as done for satisfaction

---

## User Journeys

### Journey 1: First-Time User
```
1. Launch application → See welcome message and command list
2. Add first task: "Buy groceries"
3. View task list to confirm
4. Mark task as complete
5. View updated list with completion indicator
6. Exit application
```

**Expected Experience:** Intuitive, clear feedback at each step

### Journey 2: Daily Task Management
```
1. Launch application
2. View existing tasks
3. Add new task: "Call dentist"
4. Update previous task: "Buy groceries and fruits"
5. Mark old task as complete
6. Delete irrelevant task
7. View final task list
8. Exit application
```

**Expected Experience:** Fast, efficient task management

### Journey 3: Error Recovery
```
1. Try to delete non-existent task (ID: 999)
2. Receive clear error message
3. View task list to find correct ID
4. Successfully delete correct task
5. Receive confirmation
```

**Expected Experience:** Helpful error messages, easy recovery

---

## Data Model

### Task Entity

Each task must contain:

| Field | Type | Required | Constraints | Default |
|-------|------|----------|-------------|---------|
| **id** | integer | Yes | Unique, auto-generated, sequential, immutable | Auto-increment from 1 |
| **title** | string | Yes | 1-200 characters, non-empty after strip | N/A |
| **description** | string | No | Max 1000 characters | Empty string |
| **completed** | boolean | Yes | True (completed) or False (pending) | False |
| **created_at** | datetime | No | Timestamp of creation | Current time (optional) |

### Storage Structure

**In-Memory Storage:** Dictionary with task ID as key
```python
tasks = {
    1: {"id": 1, "title": "Buy groceries", "description": "Milk, eggs, bread", "completed": False},
    2: {"id": 2, "title": "Call dentist", "description": "", "completed": False},
}
```

**ID Counter:** Global counter starting at 1, increments after each task creation, never reused

---

## Functional Requirements

### FR-1: Add Task

**Description:** Create new todo items with title and optional description

**User Stories:**
- **US-001:** As a user, I want to add a task with just a title, so that I can quickly capture tasks
- **US-002:** As a user, I want to add a task with title and description, so that I can provide context
- **US-003:** As a user, I want clear error messages for invalid inputs, so that I know how to correct mistakes

**Inputs:**
- Title (required): 1-200 characters, non-empty after strip
- Description (optional): Max 1000 characters

**Outputs:**
- Success: `✓ Task added successfully! (ID: {task_id})`
- Error: Clear, actionable error messages

**Business Rules:**
- Each task gets unique, sequential ID (never reused)
- Title is mandatory, whitespace-only titles are invalid
- Leading/trailing whitespace in title is stripped before storage
- Description is optional, empty description is allowed
- All new tasks start with status = "pending" (completed = False)
- User cannot set initial status during creation

**Acceptance Criteria:**
- ✅ User can add task with title only
- ✅ User can add task with title and description
- ✅ Each task gets unique, sequential ID
- ✅ New tasks have "pending" status
- ✅ Title validation: 1-200 characters, non-empty
- ✅ Description validation: 0-1000 characters
- ✅ Clear error messages for invalid inputs
- ✅ Confirmation message with task ID
- ✅ Task stored in memory correctly

**Edge Cases:**
- Whitespace-only title → Error after stripping
- Title with leading/trailing whitespace → Strip and accept
- Description with special characters → Accept as-is
- Very long description (>1000 chars) → Error with character count
- Multiple tasks with same title → Both accepted with different IDs
- First task in empty system → ID = 1

---

### FR-2: View Tasks

**Description:** Display all tasks in a clear, organized format

**User Stories:**
- **US-004:** As a user, I want to see all my tasks at once, so that I can get an overview
- **US-005:** As a user, I want a friendly message when I have no tasks, so that I know the system is working
- **US-006:** As a user, I want to see task descriptions, so that I can understand context

**Inputs:**
- Command: "list", "view", or similar

**Outputs:**
- Success (with tasks): Formatted list with header, task entries, summary
- Success (empty): Friendly message with guidance
- Error: User-friendly error message

**Display Format:**
```
╔════════════════════════════════════════╗
║            Your Tasks                  ║
╚════════════════════════════════════════╝

[1] ○ Buy groceries
    Description: Milk, eggs, bread

[2] ✓ Call dentist
    Description: Schedule cleaning appointment

Total: 2 tasks (1 completed, 1 pending)
```

**Empty List Format:**
```
╔════════════════════════════════════════╗
║            Your Tasks                  ║
╚════════════════════════════════════════╝

No tasks yet! Add your first task to get started.

Tip: Use 'add' command to create a new task.
```

**Business Rules:**
- Tasks displayed in ascending order by ID (oldest first)
- Status indicators: ○ for pending, ✓ for completed
- Show task ID, title, and status for each task
- Show description (or indicate if empty)
- Display summary: total, completed, and pending counts
- Empty list shows friendly message with guidance

**Acceptance Criteria:**
- ✅ Display all tasks in ID order
- ✅ Show task ID, title, and status for each task
- ✅ Show task description (or indicate if empty)
- ✅ Use clear status indicators (○ pending, ✓ completed)
- ✅ Display summary with total, completed, pending counts
- ✅ Handle empty list with friendly message
- ✅ Consistent formatting across all tasks
- ✅ No crashes or errors during display

**Edge Cases:**
- Task with no description → Display "Description: (none)" or omit line
- Task with very long description → Display full (may wrap)
- Task with special characters → Display as-is
- Many tasks (100+) → Display all (may require scrolling)
- Task IDs after deletions (gaps) → Display in order with gaps
- All tasks completed → All show ✓, summary shows correct counts
- All tasks pending → All show ○, summary shows correct counts

---

### FR-3: Update Task

**Description:** Modify existing task details (title and/or description) by task ID

**User Stories:**
- **US-007:** As a user, I want to update a task's title, so that I can correct mistakes or clarify
- **US-008:** As a user, I want to update a task's description, so that I can add more details
- **US-009:** As a user, I want to update both title and description at once, so that I can make comprehensive changes
- **US-010:** As a user, I want clear error messages for invalid task IDs, so that I can identify mistakes

**Inputs:**
- Task ID (required): Must exist in storage
- New title (optional): 1-200 characters if provided
- New description (optional): Max 1000 characters if provided
- Note: At least one field must be updated

**Outputs:**
- Success: `✓ Task {id} updated successfully! Updated: {field_name(s)}`
- Error: Clear, actionable error messages

**Business Rules:**
- Task must be identified by ID (unique integer)
- ID must exist in storage
- User can update title only, description only, or both
- At least one field must be updated (cannot update with no changes)
- New title/description follow same validation as Add Task
- Update is atomic (if validation fails, no changes applied)
- Task ID and completion status remain unchanged
- Empty input means "keep current value"

**Acceptance Criteria:**
- ✅ User can update task by ID
- ✅ User can update title only
- ✅ User can update description only
- ✅ User can update both title and description
- ✅ Task ID validation (exists, numeric)
- ✅ Title validation (same as Add Task)
- ✅ Description validation (same as Add Task)
- ✅ Clear error messages for all validation failures
- ✅ Confirmation message with updated fields
- ✅ Status and ID remain unchanged
- ✅ At least one field must be updated

**Edge Cases:**
- Update with whitespace-only title → Error after stripping
- Update with same values → Accept (user intent to confirm)
- Update completed task → Update succeeds, status remains completed
- Update with very long title → Error, original preserved
- Update with special characters → Accept as-is
- Update non-existent task after deletion → Error message
- Update with no changes (both fields empty) → Error message

---

### FR-4: Delete Task

**Description:** Remove tasks from the list by task ID

**User Stories:**
- **US-011:** As a user, I want to delete tasks by ID, so that I can remove completed or irrelevant tasks
- **US-012:** As a user, I want confirmation after deletion, so that I know the task was removed
- **US-013:** As a user, I want clear error messages for invalid IDs, so that I can correct mistakes

**Inputs:**
- Task ID (required): Must exist in storage

**Outputs:**
- Success: `✓ Task {id} deleted successfully! Deleted: "{title}"`
- Error: Clear, actionable error messages

**Business Rules:**
- Task must be identified by ID (unique integer)
- ID must exist in storage
- Task is permanently removed from storage
- Deleted task IDs are never reused
- Deletion is immediate and irreversible (no undo in Phase I)
- Can delete both pending and completed tasks

**Acceptance Criteria:**
- ✅ User can delete task by ID
- ✅ Task ID validation (exists, numeric)
- ✅ Task permanently removed from storage
- ✅ Confirmation message with deleted task title
- ✅ Clear error messages for invalid IDs
- ✅ Can delete both pending and completed tasks
- ✅ Deleted IDs never reused

**Edge Cases:**
- Delete non-existent task → Error message with tip to use 'list'
- Delete with invalid ID format (non-numeric) → Error message
- Delete last remaining task → Success, list becomes empty
- Delete task then try to delete again → Error (already deleted)
- Delete task with long title → Show full title in confirmation
- Delete task then add new task → New task gets next sequential ID (not reused)

---

### FR-5: Mark Complete

**Description:** Toggle task completion status by task ID

**User Stories:**
- **US-014:** As a user, I want to mark tasks as complete, so that I can track my progress
- **US-015:** As a user, I want to mark tasks as incomplete, so that I can reopen tasks if needed
- **US-016:** As a user, I want confirmation of status change, so that I know the update was applied

**Inputs:**
- Task ID (required): Must exist in storage

**Outputs:**
- Success: `✓ Task {id} marked as {new_status}!` (where new_status is "complete" or "incomplete")
- Error: Clear, actionable error messages

**Business Rules:**
- Task must be identified by ID (unique integer)
- ID must exist in storage
- Status toggles: pending (False) ↔ completed (True)
- Title, description, and ID remain unchanged
- Can toggle status multiple times (reversible operation)

**Acceptance Criteria:**
- ✅ User can mark task as complete by ID
- ✅ User can mark task as incomplete by ID (toggle)
- ✅ Task ID validation (exists, numeric)
- ✅ Status toggles correctly (pending ↔ completed)
- ✅ Confirmation message with new status
- ✅ Title, description, ID remain unchanged
- ✅ Clear error messages for invalid IDs
- ✅ Can toggle status multiple times

**Edge Cases:**
- Mark non-existent task → Error message
- Mark with invalid ID format → Error message
- Mark already completed task → Toggle to incomplete
- Mark already incomplete task → Toggle to complete
- Mark task multiple times in succession → Each toggle works correctly

---

## Non-Functional Requirements

### NFR-1: Performance
- Startup time: < 1 second
- Command response: < 100ms for all operations
- Memory usage: < 50MB for typical usage (100 tasks)
- Should handle 1000+ tasks without performance degradation

### NFR-2: Usability
- Clear, concise command names
- Helpful error messages with actionable guidance
- Consistent output formatting
- Minimal typing required for common operations
- Intuitive command flow

### NFR-3: Reliability
- No crashes under normal operation
- Graceful handling of all invalid inputs
- Data consistency maintained in memory
- Predictable behavior for all operations

### NFR-4: Maintainability
- Clean, readable code following PEP 8
- Type hints for all functions
- Docstrings for all public functions
- Modular design with clear separation of concerns
- Maximum function length: 20 lines
- Maximum file length: 300 lines

### NFR-5: Testability
- Business logic separated from I/O
- Functions with single, clear responsibility
- No global state where avoidable
- Easy to test individual components

---

## Technical Constraints

### Required Technologies
- **Language:** Python 3.13+
- **Package Manager:** UV
- **Storage:** In-memory (Python data structures only)
- **Development:** Claude Code + Spec-Kit Plus

### Prohibited Technologies
- ❌ No databases (SQLite, PostgreSQL, etc.)
- ❌ No file-based persistence
- ❌ No web frameworks
- ❌ No external APIs
- ❌ No GUI libraries
- ❌ Minimal external dependencies

### Storage Constraint
- All data stored in memory using Python dictionaries
- Data is lost when application exits (expected behavior)
- No persistence layer in Phase I

---

## User Interface Requirements

### Welcome Screen
```
╔════════════════════════════════════════╗
║     Welcome to Todo Console App!       ║
╚════════════════════════════════════════╝

Available Commands:
  1. add      - Add a new task
  2. list     - View all tasks
  3. update   - Update a task
  4. delete   - Delete a task
  5. complete - Mark task as complete
  6. exit     - Exit application

Enter command:
```

### Command Flow
1. Display welcome message on startup
2. Show available commands clearly
3. Accept user input for command selection
4. Provide clear prompts for required inputs
5. Show confirmation messages for all actions
6. Display error messages for invalid inputs
7. Allow user to exit gracefully

### Error Message Format
```
✗ Error: {specific error description}
Tip: {helpful guidance for recovery}
```

### Success Message Format
```
✓ {action} successful! {additional details}
```

---

## Validation Rules

### Title Validation
- Required: Yes
- Minimum length: 1 character (after stripping whitespace)
- Maximum length: 200 characters
- Whitespace handling: Strip leading/trailing whitespace
- Empty/whitespace-only: Invalid
- Special characters: Allowed

### Description Validation
- Required: No
- Minimum length: 0 characters
- Maximum length: 1000 characters
- Whitespace handling: Preserve as-is
- Empty: Valid
- Special characters: Allowed

### Task ID Validation
- Required: Yes (for update, delete, mark complete)
- Format: Positive integer
- Existence: Must exist in storage
- Range: Any positive integer

---

## Error Handling Strategy

### Error Categories

| Category | Examples | User Message Pattern | Recovery |
|----------|----------|---------------------|----------|
| **Input Validation** | Empty title, title too long | "Error: {specific validation failure}" | Re-prompt for input |
| **Task Not Found** | Invalid ID, deleted task | "Error: Task with ID {id} not found" | Show tip to use 'list' |
| **Invalid Format** | Non-numeric ID | "Error: Task ID must be a number" | Re-prompt for input |
| **No Changes** | Update with no fields | "Error: Please provide at least one field to update" | Re-prompt or return to menu |
| **System Error** | Unexpected exception | "An error occurred. Please try again." | Return to main menu |

### Error Handling Principles
- Validate all inputs before processing
- Provide specific, actionable error messages
- Never crash the application
- Allow user to retry without losing context
- Log errors for debugging (optional in Phase I)

---

## Acceptance Criteria Summary

### Overall Application
- ✅ Application starts without errors
- ✅ Welcome message displays correctly
- ✅ All 5 commands are available and working
- ✅ User can exit gracefully
- ✅ No crashes during normal operation
- ✅ Data persists in memory during session
- ✅ Data is lost on exit (expected behavior)

### Feature-Specific
See individual functional requirements (FR-1 through FR-5) for detailed acceptance criteria.

---

## Assumptions

1. **Single User:** Application is used by one user at a time (no concurrent access)
2. **Terminal Support:** User's terminal supports basic Unicode characters (○, ✓)
3. **Python Environment:** User has Python 3.13+ and UV installed
4. **Data Loss Acceptable:** User understands data is lost on exit (Phase I constraint)
5. **English Only:** Application interface is in English (Phase I)
6. **No Authentication:** No user authentication required (single-user app)

---

## Success Metrics

### Functional Success
- All 5 basic features implemented: 100%
- All acceptance criteria met: 100%
- Zero crashes during demo: Required

### Process Success
- Complete specifications: Required
- PHR for every major step: Required
- Evidence of spec-driven approach: Required
- Code generated by Claude Code: Required

### Quality Success
- Code follows PEP 8: Required
- All functions have type hints: Required
- All public functions have docstrings: Required
- Clear error messages: Required

---

## Deliverables

### Code Deliverables
- `/src` folder with Python source code
- `main.py` - Entry point and CLI interface
- `models.py` - Task data model
- `task_manager.py` - Business logic
- `validators.py` - Input validation
- `requirements.txt` - Dependencies (if any)

### Documentation Deliverables
- `README.md` - Setup and usage instructions
- `CLAUDE.md` - Claude Code instructions
- `.specify/memory/constitution.md` - Project principles
- `specs/specs.md` - This document
- `specs/plan.md` - Technical plan (to be created)
- `specs/tasks.md` - Task breakdown (to be created)

### Process Deliverables
- `history/prompts/` - Prompt History Records
- Demonstration of spec-driven workflow
- Evidence of iterative refinement

### Submission Deliverables
- Public GitHub repository
- Demo video (max 90 seconds)
- All features working correctly

---

## References

- Hackathon Requirements: `Hackathon II - Todo Spec-Driven Development.md`
- Constitution: `.specify/memory/constitution.md`
- Spec-Kit Plus: https://github.com/panaversity/spec-kit-plus
- Claude Code: https://claude.ai/product/claude-code

---

## Next Steps

1. ✅ Constitution created
2. ✅ Specification created (this document)
3. ⏭️ Create technical plan (specs/plan.md)
4. ⏭️ Break plan into tasks (specs/tasks.md)
5. ⏭️ Implement via Claude Code
6. ⏭️ Test and validate
7. ⏭️ Create demo video
8. ⏭️ Submit to hackathon

---

**Status:** Ready for Planning
**Approval Required:** Yes (review and approve before proceeding to plan.md)
**Estimated Effort:** Phase I - 1 week
