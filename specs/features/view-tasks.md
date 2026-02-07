# Feature Specification: View Tasks

**Feature ID:** F-002
**Feature Name:** View Tasks (List Tasks)
**Priority:** Critical (P0)
**Status:** Draft → Ready for Implementation
**Created:** 2026-02-08
**Last Updated:** 2026-02-08

---

## Overview

Enable users to view all their tasks in a clear, organized format showing task ID, title, description, and completion status. This is the primary way users interact with their task list.

---

## User Stories

### US-004: View All Tasks
**As a** user
**I want to** see all my tasks at once
**So that** I can get an overview of what needs to be done

**Acceptance Criteria:**
- All tasks are displayed in a readable format
- Each task shows ID, title, and status
- Completed and pending tasks are visually distinguishable
- Tasks are displayed in a consistent order

### US-005: View Empty Task List
**As a** user
**I want to** see a friendly message when I have no tasks
**So that** I know the system is working and I just don't have tasks yet

**Acceptance Criteria:**
- When no tasks exist, display helpful message
- Message is friendly and encouraging
- No error or confusing output

### US-006: View Task Details
**As a** user
**I want to** see task descriptions along with titles
**So that** I can understand the context of each task

**Acceptance Criteria:**
- Task descriptions are displayed (if present)
- Empty descriptions are handled gracefully
- Long descriptions are displayed without breaking layout

---

## Functional Requirements

### Input Specifications

| Input | Type | Required | Constraints |
|-------|------|----------|-------------|
| **command** | string | Yes | "list", "view", or similar command |
| **filter** | string | No | Future: "all", "pending", "completed" (Phase I: show all) |

### Output Specifications

**Success Response (With Tasks):**
```
╔════════════════════════════════════════╗
║            Your Tasks                  ║
╚════════════════════════════════════════╝

[1] ○ Buy groceries
    Description: Milk, eggs, bread

[2] ✓ Call dentist
    Description: Schedule cleaning appointment

[3] ○ Finish project report
    Description: Due next week

Total: 3 tasks (1 completed, 2 pending)
```

**Success Response (Empty List):**
```
╔════════════════════════════════════════╗
║            Your Tasks                  ║
╚════════════════════════════════════════╝

No tasks yet! Add your first task to get started.

Tip: Use 'add' command to create a new task.
```

### Display Format Requirements

**Task Entry Format:**
```
[{id}] {status_icon} {title}
    Description: {description}
```

**Status Icons:**
- Pending: `○` (empty circle) or `[ ]`
- Completed: `✓` (checkmark) or `[✓]`

**Summary Line:**
```
Total: {total_count} tasks ({completed_count} completed, {pending_count} pending)
```

---

## Business Rules

### BR-005: Display Order
- Tasks are displayed in ascending order by ID (oldest first)
- Order is consistent across all view operations
- Future phases may add sorting options

### BR-006: Status Representation
- Pending tasks: `completed = False` → Display `○` or `[ ]`
- Completed tasks: `completed = True` → Display `✓` or `[✓]`
- Status indicator must be clearly visible

### BR-007: Description Display
- If description is empty: Display "Description: (none)" or omit description line
- If description exists: Display full description
- Long descriptions: Display as-is (no truncation in Phase I)

### BR-008: Empty List Handling
- When task list is empty, display friendly message
- Do not display error or warning
- Provide guidance on how to add first task

### BR-009: Summary Statistics
- Always show total task count
- Show breakdown: completed vs pending
- Format: "Total: X tasks (Y completed, Z pending)"

---

## User Interaction Flow

### Happy Path: View Tasks with Multiple Tasks

```
1. User selects "list" or "view" command
   → System retrieves all tasks from storage

2. System checks if tasks exist
   → Tasks found: 3 tasks

3. System formats each task for display
   → Task 1: [1] ○ Buy groceries
   → Task 2: [2] ✓ Call dentist
   → Task 3: [3] ○ Finish project report

4. System displays formatted task list with header
   → Shows all tasks with descriptions

5. System displays summary line
   → "Total: 3 tasks (1 completed, 2 pending)"

6. User returns to main menu
```

### Alternative Path: View Empty Task List

```
1. User selects "list" or "view" command
   → System retrieves all tasks from storage

2. System checks if tasks exist
   → No tasks found

3. System displays empty list message
   → "No tasks yet! Add your first task to get started."
   → "Tip: Use 'add' command to create a new task."

4. User returns to main menu
```

### Alternative Path: View Single Task

```
1. User selects "list" command
   → System retrieves all tasks

2. System finds 1 task
   → Displays task with proper formatting

3. System displays summary
   → "Total: 1 task (0 completed, 1 pending)"

4. User returns to main menu
```

---

## Edge Cases

### EC-008: Task with No Description
**Scenario:** Task has empty description
**Expected:** Display "Description: (none)" or omit description line
**Handling:** Check if description is empty before displaying

### EC-009: Task with Very Long Description
**Scenario:** Description is 1000 characters
**Expected:** Display full description (may wrap to multiple lines)
**Handling:** No truncation in Phase I, display as-is

### EC-010: Task with Special Characters in Title/Description
**Scenario:** Title/description contains emojis, unicode, newlines
**Expected:** Display characters as-is
**Handling:** No special character filtering

### EC-011: Many Tasks (100+)
**Scenario:** User has 100+ tasks
**Expected:** Display all tasks (may require scrolling)
**Handling:** Display all without pagination in Phase I

### EC-012: Task IDs After Deletions
**Scenario:** Tasks with IDs 1, 3, 5 exist (2 and 4 deleted)
**Expected:** Display tasks in order: 1, 3, 5
**Handling:** Display in ID order, gaps are normal

### EC-013: All Tasks Completed
**Scenario:** All tasks have completed = True
**Expected:** Display all with ✓ icon, summary shows "X completed, 0 pending"
**Handling:** Normal display, no special handling needed

### EC-014: All Tasks Pending
**Scenario:** All tasks have completed = False
**Expected:** Display all with ○ icon, summary shows "0 completed, X pending"
**Handling:** Normal display, no special handling needed

---

## Display Formatting

### Header Format
```python
def display_header():
    print("╔════════════════════════════════════════╗")
    print("║            Your Tasks                  ║")
    print("╚════════════════════════════════════════╝")
    print()
```

### Task Entry Format
```python
def format_task(task: dict) -> str:
    """
    Format a single task for display.

    Args:
        task: Task dictionary with id, title, description, completed

    Returns:
        Formatted string for display
    """
    status_icon = "✓" if task["completed"] else "○"
    output = f"[{task['id']}] {status_icon} {task['title']}\n"

    if task["description"]:
        output += f"    Description: {task['description']}\n"
    else:
        output += f"    Description: (none)\n"

    return output
```

### Summary Format
```python
def format_summary(total: int, completed: int, pending: int) -> str:
    """
    Format summary line.

    Returns:
        Formatted summary string
    """
    return f"\nTotal: {total} task{'s' if total != 1 else ''} ({completed} completed, {pending} pending)"
```

---

## Data Retrieval

### Retrieval Algorithm
```python
def get_all_tasks() -> list[dict]:
    """
    Retrieve all tasks from storage.

    Returns:
        List of task dictionaries sorted by ID
    """
    # If using dictionary storage
    tasks_list = list(tasks.values())

    # Sort by ID (ascending)
    tasks_list.sort(key=lambda t: t["id"])

    return tasks_list
```

### Statistics Calculation
```python
def calculate_statistics(tasks: list[dict]) -> tuple[int, int, int]:
    """
    Calculate task statistics.

    Args:
        tasks: List of task dictionaries

    Returns:
        (total_count, completed_count, pending_count)
    """
    total = len(tasks)
    completed = sum(1 for task in tasks if task["completed"])
    pending = total - completed

    return (total, completed, pending)
```

---

## Error Handling

### Error Categories

| Error Type | Cause | User Message | Recovery |
|------------|-------|--------------|----------|
| **Storage Access Error** | Cannot access task storage | "Error: Unable to retrieve tasks" | Return to main menu |
| **Display Error** | Error formatting output | "Error: Unable to display tasks" | Return to main menu |
| **System Error** | Unexpected exception | "An error occurred. Please try again." | Return to main menu |

### Error Handling Strategy
- Catch exceptions during task retrieval
- Provide user-friendly error messages
- Never crash the application
- Log errors for debugging (optional)
- Allow user to retry or return to menu

---

## Performance Requirements

### Response Time
- Task retrieval: < 5ms for 1000 tasks
- Formatting: < 10ms for 1000 tasks
- Display: < 50ms total for 1000 tasks

### Memory Usage
- Temporary list for sorting: O(n) where n = number of tasks
- Acceptable for in-memory storage

### Scalability
- Should handle 10,000+ tasks without performance issues
- Sorting is O(n log n) - acceptable for Phase I
- Future: Consider pagination for very large lists

---

## Testing Scenarios

### Test Case 11: View Single Task
**Setup:**
- Add 1 task: "Buy groceries"

**Action:**
- Execute "list" command

**Expected Output:**
```
[1] ○ Buy groceries
    Description: (none)

Total: 1 task (0 completed, 1 pending)
```

### Test Case 12: View Multiple Tasks
**Setup:**
- Add 3 tasks with various titles and descriptions

**Action:**
- Execute "list" command

**Expected Output:**
- All 3 tasks displayed in ID order
- Each task shows ID, status, title, description
- Summary shows correct counts

### Test Case 13: View Empty List
**Setup:**
- No tasks in system

**Action:**
- Execute "list" command

**Expected Output:**
```
No tasks yet! Add your first task to get started.
Tip: Use 'add' command to create a new task.
```

### Test Case 14: View Tasks with Mixed Status
**Setup:**
- Add 5 tasks
- Mark tasks 2 and 4 as completed

**Action:**
- Execute "list" command

**Expected Output:**
- Task 1: ○ (pending)
- Task 2: ✓ (completed)
- Task 3: ○ (pending)
- Task 4: ✓ (completed)
- Task 5: ○ (pending)
- Summary: "Total: 5 tasks (2 completed, 3 pending)"

### Test Case 15: View Tasks After Deletion
**Setup:**
- Add tasks 1, 2, 3
- Delete task 2

**Action:**
- Execute "list" command

**Expected Output:**
- Task 1 displayed
- Task 3 displayed
- Task 2 NOT displayed
- Summary: "Total: 2 tasks (...)"

### Test Case 16: View Task with Long Description
**Setup:**
- Add task with 500-character description

**Action:**
- Execute "list" command

**Expected Output:**
- Full description displayed (may wrap)
- No truncation
- Readable format maintained

### Test Case 17: View Task with Empty Description
**Setup:**
- Add task with title only (empty description)

**Action:**
- Execute "list" command

**Expected Output:**
```
[1] ○ Task title
    Description: (none)
```

### Test Case 18: View All Completed Tasks
**Setup:**
- Add 3 tasks
- Mark all as completed

**Action:**
- Execute "list" command

**Expected Output:**
- All tasks show ✓ icon
- Summary: "Total: 3 tasks (3 completed, 0 pending)"

### Test Case 19: View Tasks with Special Characters
**Setup:**
- Add task with title: "Buy 🛒 groceries & fruits!"

**Action:**
- Execute "list" command

**Expected Output:**
- Special characters displayed correctly
- Emojis rendered (if terminal supports)

### Test Case 20: View Large Task List (100 tasks)
**Setup:**
- Add 100 tasks

**Action:**
- Execute "list" command

**Expected Output:**
- All 100 tasks displayed
- Correct summary counts
- No performance issues
- May require scrolling

---

## Acceptance Criteria Summary

### Must Have (P0)
- ✅ Display all tasks in ID order
- ✅ Show task ID, title, and status for each task
- ✅ Show task description (or indicate if empty)
- ✅ Use clear status indicators (○ for pending, ✓ for completed)
- ✅ Display summary with total, completed, and pending counts
- ✅ Handle empty list with friendly message
- ✅ Consistent formatting across all tasks
- ✅ No crashes or errors during display

### Should Have (P1)
- ✅ Header with "Your Tasks" title
- ✅ Helpful tip when list is empty
- ✅ Proper handling of special characters
- ✅ Readable format for long descriptions

### Nice to Have (P2)
- ⏭️ Filtering by status (future phase)
- ⏭️ Sorting options (future phase)
- ⏭️ Pagination for large lists (future phase)
- ⏭️ Color coding for status (future enhancement)

---

## Dependencies

### Depends On
- Add Task feature (needs tasks to display)
- Task data model (defined in overview)
- In-memory storage structure

### Required By
- Update Task (user needs to see tasks to know which to update)
- Delete Task (user needs to see tasks to know which to delete)
- Mark Complete (user needs to see tasks to know which to mark)

---

## Implementation Notes

### Suggested Code Structure
```python
# task_manager.py
class TaskManager:
    def list_tasks(self) -> None:
        """Display all tasks."""
        tasks = self._get_all_tasks_sorted()

        if not tasks:
            self._display_empty_message()
            return

        self._display_header()

        for task in tasks:
            self._display_task(task)

        self._display_summary(tasks)

    def _get_all_tasks_sorted(self) -> list[dict]:
        """Get all tasks sorted by ID."""
        tasks_list = list(self.tasks.values())
        tasks_list.sort(key=lambda t: t["id"])
        return tasks_list

    def _display_task(self, task: dict) -> None:
        """Display a single task."""
        status_icon = "✓" if task["completed"] else "○"
        print(f"[{task['id']}] {status_icon} {task['title']}")

        if task["description"]:
            print(f"    Description: {task['description']}")
        else:
            print(f"    Description: (none)")
        print()  # Blank line between tasks
```

### Key Implementation Considerations
- Sort tasks by ID before displaying
- Handle empty list gracefully
- Use consistent formatting
- Calculate statistics efficiently
- Keep display logic separate from business logic

---

## Future Enhancements (Out of Scope for Phase I)

- ⏭️ Filter by status (pending/completed/all)
- ⏭️ Sort by different criteria (title, date, priority)
- ⏭️ Pagination for large lists
- ⏭️ Search functionality
- ⏭️ Color coding for different statuses
- ⏭️ Compact vs detailed view modes
- ⏭️ Export to file

---

## References

- Overview Specification: `specs/overview.md`
- Constitution: `.specify/memory/constitution.md`
- Related Features: Add Task, Update Task, Delete Task, Mark Complete

---

**Status:** Ready for Plan Generation
**Next Step:** Create plan for implementing View Tasks feature
**Estimated Complexity:** Low (display-focused feature)
