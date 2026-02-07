# Phase I: Testing Plan

**Project:** Todo Console Application
**Phase:** Phase I - In-Memory Python Console App
**Version:** 1.0.0
**Created:** 2026-02-08
**Last Updated:** 2026-02-08

---

## Overview

This document defines the testing strategy for Phase I. While automated testing is optional for Phase I, this plan provides structure for manual testing and prepares for automated testing in future phases.

**Testing Approach:** Manual testing with optional automated tests

---

## Testing Strategy

### Phase I: Manual Testing (Required)

**Rationale:**
- Phase I is small and simple (5 features)
- Manual testing sufficient for validation
- Faster development without test writing overhead
- Focus on getting features working first

**Approach:**
- Test each feature after implementation
- Test all edge cases from specs.md
- Test all user journeys
- Document test results

### Future Phases: Automated Testing (Recommended)

**Rationale:**
- Phase II+ will be more complex
- Regression testing becomes important
- Automated tests save time in long run
- CI/CD requires automated tests

**Approach:**
- Unit tests for business logic
- Integration tests for layer interactions
- End-to-end tests for user journeys

---

## Manual Testing Plan

### Test Execution Process

1. **Setup:** Start application
2. **Execute:** Perform test scenario
3. **Verify:** Check expected outcome
4. **Document:** Record pass/fail and notes
5. **Cleanup:** Reset state if needed

### Test Documentation Format

```
Test ID: T-ADD-001
Feature: Add Task
Scenario: Add task with title only
Steps:
  1. Launch application
  2. Select "add" command
  3. Enter title: "Buy groceries"
  4. Press Enter for description (skip)
Expected: Task created with ID 1, confirmation message displayed
Actual: [Record actual result]
Status: [PASS/FAIL]
Notes: [Any observations]
```

---

## Test Cases by Feature

### Feature 1: Add Task

#### T-ADD-001: Add Task with Title Only
**Preconditions:** Empty task list
**Steps:**
1. Launch application
2. Select "add" command
3. Enter title: "Buy groceries"
4. Press Enter for description
**Expected:**
- Task created with ID 1
- Title: "Buy groceries"
- Description: ""
- Status: pending
- Confirmation: "✓ Task added successfully! (ID: 1)"
**Priority:** P0 (Critical)

#### T-ADD-002: Add Task with Title and Description
**Preconditions:** Empty task list
**Steps:**
1. Launch application
2. Select "add" command
3. Enter title: "Call dentist"
4. Enter description: "Schedule cleaning appointment"
**Expected:**
- Task created with ID 1
- Title: "Call dentist"
- Description: "Schedule cleaning appointment"
- Status: pending
- Confirmation: "✓ Task added successfully! (ID: 1)"
**Priority:** P0 (Critical)

#### T-ADD-003: Add Task with Empty Title
**Preconditions:** Any state
**Steps:**
1. Select "add" command
2. Press Enter without entering title
**Expected:**
- Error: "✗ Error: Task title cannot be empty"
- Task not created
- Prompt for title again
**Priority:** P0 (Critical)

#### T-ADD-004: Add Task with Whitespace-Only Title
**Preconditions:** Any state
**Steps:**
1. Select "add" command
2. Enter title: "   " (spaces only)
**Expected:**
- Error: "✗ Error: Task title cannot be empty"
- Task not created
**Priority:** P1 (High)

#### T-ADD-005: Add Task with Title Too Long
**Preconditions:** Any state
**Steps:**
1. Select "add" command
2. Enter title: 201 characters
**Expected:**
- Error: "✗ Error: Title must be between 1 and 200 characters (current: 201)"
- Task not created
**Priority:** P1 (High)

#### T-ADD-006: Add Task with Title at Maximum Length
**Preconditions:** Any state
**Steps:**
1. Select "add" command
2. Enter title: 200 characters
3. Enter description: "Test"
**Expected:**
- Task created successfully
- Title stored as-is (200 characters)
**Priority:** P2 (Medium)

#### T-ADD-007: Add Task with Description Too Long
**Preconditions:** Any state
**Steps:**
1. Select "add" command
2. Enter title: "Test"
3. Enter description: 1001 characters
**Expected:**
- Error: "✗ Error: Description must be max 1000 characters (current: 1001)"
- Task not created
**Priority:** P1 (High)

#### T-ADD-008: Add Multiple Tasks
**Preconditions:** Empty task list
**Steps:**
1. Add task "Task 1"
2. Add task "Task 2"
3. Add task "Task 3"
**Expected:**
- Task 1 has ID 1
- Task 2 has ID 2
- Task 3 has ID 3
- All tasks stored correctly
**Priority:** P0 (Critical)

#### T-ADD-009: Add Task with Special Characters
**Preconditions:** Any state
**Steps:**
1. Select "add" command
2. Enter title: "Buy 🛒 groceries & fruits!"
3. Enter description: "Milk, eggs, bread"
**Expected:**
- Task created successfully
- Special characters stored correctly
**Priority:** P2 (Medium)

---

### Feature 2: View Tasks

#### T-VIEW-001: View Empty Task List
**Preconditions:** Empty task list
**Steps:**
1. Launch application
2. Select "list" command
**Expected:**
- Display: "No tasks yet! Add your first task to get started."
- Display: "Tip: Use 'add' command to create a new task."
**Priority:** P0 (Critical)

#### T-VIEW-002: View Single Task
**Preconditions:** One task exists (ID 1, "Buy groceries", pending)
**Steps:**
1. Select "list" command
**Expected:**
- Display header: "Your Tasks"
- Display: "[1] ○ Buy groceries"
- Display: "    Description: (none)" or omit description line
- Display: "Total: 1 task (0 completed, 1 pending)"
**Priority:** P0 (Critical)

#### T-VIEW-003: View Multiple Tasks
**Preconditions:** Three tasks exist
**Steps:**
1. Select "list" command
**Expected:**
- All tasks displayed in ID order
- Each task shows ID, status icon, title, description
- Summary shows correct counts
**Priority:** P0 (Critical)

#### T-VIEW-004: View Tasks with Mixed Status
**Preconditions:** 5 tasks, 2 completed, 3 pending
**Steps:**
1. Select "list" command
**Expected:**
- Completed tasks show ✓ icon
- Pending tasks show ○ icon
- Summary: "Total: 5 tasks (2 completed, 3 pending)"
**Priority:** P0 (Critical)

#### T-VIEW-005: View Tasks After Deletion
**Preconditions:** Tasks 1, 2, 3 exist; delete task 2
**Steps:**
1. Select "list" command
**Expected:**
- Task 1 displayed
- Task 3 displayed
- Task 2 NOT displayed
- Summary: "Total: 2 tasks (...)"
**Priority:** P1 (High)

#### T-VIEW-006: View Task with Long Description
**Preconditions:** Task with 500-character description exists
**Steps:**
1. Select "list" command
**Expected:**
- Full description displayed (may wrap)
- No truncation
- Readable format maintained
**Priority:** P2 (Medium)

---

### Feature 3: Update Task

#### T-UPDATE-001: Update Title Only
**Preconditions:** Task 1 exists: "Buy groceries", description: "Milk, eggs"
**Steps:**
1. Select "update" command
2. Enter task ID: 1
3. Enter new title: "Buy groceries and fruits"
4. Press Enter for description (keep current)
**Expected:**
- Title updated to "Buy groceries and fruits"
- Description remains "Milk, eggs"
- Status unchanged
- Confirmation: "✓ Task 1 updated successfully! Updated: title"
**Priority:** P0 (Critical)

#### T-UPDATE-002: Update Description Only
**Preconditions:** Task 2 exists: "Call dentist", description: ""
**Steps:**
1. Select "update" command
2. Enter task ID: 2
3. Press Enter for title (keep current)
4. Enter new description: "Schedule cleaning appointment"
**Expected:**
- Title remains "Call dentist"
- Description updated to "Schedule cleaning appointment"
- Status unchanged
- Confirmation: "✓ Task 2 updated successfully! Updated: description"
**Priority:** P0 (Critical)

#### T-UPDATE-003: Update Both Title and Description
**Preconditions:** Task 3 exists
**Steps:**
1. Select "update" command
2. Enter task ID: 3
3. Enter new title: "New title"
4. Enter new description: "New description"
**Expected:**
- Both fields updated
- Status unchanged
- Confirmation: "✓ Task 3 updated successfully! Updated: title, description"
**Priority:** P0 (Critical)

#### T-UPDATE-004: Update Non-Existent Task
**Preconditions:** Tasks 1, 2, 3 exist
**Steps:**
1. Select "update" command
2. Enter task ID: 999
**Expected:**
- Error: "✗ Error: Task with ID 999 not found"
- Tip: "Use 'list' command to see available tasks"
- No changes made
**Priority:** P0 (Critical)

#### T-UPDATE-005: Update with No Changes
**Preconditions:** Task 1 exists
**Steps:**
1. Select "update" command
2. Enter task ID: 1
3. Press Enter for title (no change)
4. Press Enter for description (no change)
**Expected:**
- Error: "✗ Error: Please provide at least one field to update"
- No changes made
**Priority:** P1 (High)

#### T-UPDATE-006: Update with Invalid Title
**Preconditions:** Task 1 exists
**Steps:**
1. Select "update" command
2. Enter task ID: 1
3. Enter new title: "" (empty)
**Expected:**
- Error: "✗ Error: Task title cannot be empty"
- Original title preserved
**Priority:** P1 (High)

---

### Feature 4: Delete Task

#### T-DELETE-001: Delete Existing Task
**Preconditions:** Task 1 exists: "Buy groceries"
**Steps:**
1. Select "delete" command
2. Enter task ID: 1
**Expected:**
- Task removed from storage
- Confirmation: "✓ Task 1 deleted successfully! Deleted: \"Buy groceries\""
- Task not visible in list
**Priority:** P0 (Critical)

#### T-DELETE-002: Delete Non-Existent Task
**Preconditions:** Tasks 1, 2, 3 exist
**Steps:**
1. Select "delete" command
2. Enter task ID: 999
**Expected:**
- Error: "✗ Error: Task with ID 999 not found"
- No changes made
**Priority:** P0 (Critical)

#### T-DELETE-003: Delete with Invalid ID Format
**Preconditions:** Any state
**Steps:**
1. Select "delete" command
2. Enter task ID: "abc"
**Expected:**
- Error: "✗ Error: Task ID must be a number"
- No changes made
**Priority:** P1 (High)

#### T-DELETE-004: Delete Last Remaining Task
**Preconditions:** Only one task exists (ID 1)
**Steps:**
1. Select "delete" command
2. Enter task ID: 1
**Expected:**
- Task deleted successfully
- List becomes empty
- Next added task gets ID 2 (not reusing ID 1)
**Priority:** P1 (High)

---

### Feature 5: Mark Complete

#### T-COMPLETE-001: Mark Pending Task as Complete
**Preconditions:** Task 1 exists, status: pending
**Steps:**
1. Select "complete" command
2. Enter task ID: 1
**Expected:**
- Status changed to completed
- Confirmation: "✓ Task 1 marked as complete!"
- Task shows ✓ icon in list
**Priority:** P0 (Critical)

#### T-COMPLETE-002: Mark Completed Task as Incomplete
**Preconditions:** Task 1 exists, status: completed
**Steps:**
1. Select "complete" command
2. Enter task ID: 1
**Expected:**
- Status changed to pending
- Confirmation: "✓ Task 1 marked as incomplete!"
- Task shows ○ icon in list
**Priority:** P0 (Critical)

#### T-COMPLETE-003: Mark Non-Existent Task
**Preconditions:** Tasks 1, 2, 3 exist
**Steps:**
1. Select "complete" command
2. Enter task ID: 999
**Expected:**
- Error: "✗ Error: Task with ID 999 not found"
- No changes made
**Priority:** P0 (Critical)

#### T-COMPLETE-004: Toggle Status Multiple Times
**Preconditions:** Task 1 exists, status: pending
**Steps:**
1. Mark task 1 as complete
2. Mark task 1 as incomplete
3. Mark task 1 as complete again
**Expected:**
- Each toggle works correctly
- Final status: completed
**Priority:** P1 (High)

---

## User Journey Tests

### Journey 1: First-Time User

**Test ID:** T-JOURNEY-001
**Description:** New user adds first task, views it, marks complete, exits

**Steps:**
1. Launch application
2. See welcome message and command list
3. Select "add" command
4. Enter title: "Buy groceries"
5. Press Enter for description
6. Select "list" command
7. Verify task appears
8. Select "complete" command
9. Enter task ID: 1
10. Select "list" command
11. Verify task shows ✓ icon
12. Select "exit" command

**Expected:**
- Smooth flow with clear prompts
- All operations succeed
- User understands what to do at each step
- Application exits cleanly

**Priority:** P0 (Critical)

---

### Journey 2: Daily Task Management

**Test ID:** T-JOURNEY-002
**Description:** User manages multiple tasks in typical workflow

**Steps:**
1. Launch application
2. Select "list" command (view existing tasks)
3. Select "add" command
4. Add task: "Call dentist"
5. Select "update" command
6. Update task 1: "Buy groceries and fruits"
7. Select "complete" command
8. Mark task 2 as complete
9. Select "delete" command
10. Delete task 3
11. Select "list" command
12. Verify final state
13. Select "exit" command

**Expected:**
- All operations work together smoothly
- State changes persist correctly
- User can accomplish daily tasks efficiently

**Priority:** P0 (Critical)

---

### Journey 3: Error Recovery

**Test ID:** T-JOURNEY-003
**Description:** User encounters errors and recovers gracefully

**Steps:**
1. Launch application
2. Select "delete" command
3. Enter task ID: 999 (non-existent)
4. See error message
5. Select "list" command
6. Find correct task ID
7. Select "delete" command
8. Enter correct task ID
9. See success message

**Expected:**
- Error messages are clear and helpful
- User can recover from errors easily
- Application doesn't crash
- User understands how to correct mistakes

**Priority:** P0 (Critical)

---

## Test Execution Checklist

### Pre-Testing
- [ ] Application builds without errors
- [ ] All dependencies installed
- [ ] Test environment prepared

### During Testing
- [ ] Execute all P0 (Critical) tests
- [ ] Execute all P1 (High) tests
- [ ] Execute P2 (Medium) tests if time permits
- [ ] Document all failures with details
- [ ] Take screenshots of issues (if applicable)

### Post-Testing
- [ ] All P0 tests pass
- [ ] All P1 tests pass
- [ ] Known issues documented
- [ ] Test results summarized

---

## Test Results Template

```markdown
# Test Execution Report

**Date:** YYYY-MM-DD
**Tester:** [Name]
**Build:** [Version/Commit]

## Summary
- Total Tests: X
- Passed: X
- Failed: X
- Skipped: X
- Pass Rate: X%

## Test Results

### Feature: Add Task
| Test ID | Scenario | Status | Notes |
|---------|----------|--------|-------|
| T-ADD-001 | Add with title only | PASS | - |
| T-ADD-002 | Add with title and description | PASS | - |
| T-ADD-003 | Add with empty title | FAIL | Error message not displayed |

### Feature: View Tasks
[Similar table]

## Issues Found
1. [Issue description]
   - Test ID: T-ADD-003
   - Severity: High
   - Steps to reproduce: [...]
   - Expected: [...]
   - Actual: [...]

## Recommendations
- [Recommendations for fixes or improvements]
```

---

## Automated Testing Structure (Optional)

### Test File Organization

```
tests/
├── __init__.py
├── conftest.py                 # pytest configuration
├── test_models.py              # Data layer tests
├── test_validators.py          # Validation layer tests
├── test_task_manager.py        # Business logic tests
└── test_integration.py         # Integration tests
```

### Example Test (pytest)

```python
# tests/test_validators.py
import pytest
from src.validators import validate_title

def test_validate_title_valid():
    """Test title validation with valid input."""
    is_valid, error = validate_title("Buy groceries")
    assert is_valid is True
    assert error == ""

def test_validate_title_empty():
    """Test title validation with empty input."""
    is_valid, error = validate_title("")
    assert is_valid is False
    assert "cannot be empty" in error

def test_validate_title_too_long():
    """Test title validation with too long input."""
    is_valid, error = validate_title("A" * 201)
    assert is_valid is False
    assert "200 characters" in error
```

---

## Test Coverage Goals

### Phase I (Manual Testing)
- Feature coverage: 100% (all 5 features tested)
- Edge case coverage: 80% (major edge cases tested)
- User journey coverage: 100% (all 3 journeys tested)

### Future Phases (Automated Testing)
- Code coverage: 80% minimum
- Branch coverage: 70% minimum
- Critical path coverage: 100%

---

## References

- Specification: `specs/specs.md`
- Technical Plan: `specs/plan.md`
- Task Breakdown: `specs/tasks.md`
- Test Cases: This document

---

**Status:** Complete
**Last Updated:** 2026-02-08
**Next Review:** After implementation, before submission
