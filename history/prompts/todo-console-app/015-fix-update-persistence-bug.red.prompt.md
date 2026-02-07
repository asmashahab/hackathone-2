---
id: 015
title: Fix Update and Mark Complete Persistence Bug
stage: red
date: 2026-02-08
surface: agent
model: claude-sonnet-4-5
feature: todo-console-app
branch: master
user: hackathon-participant
command: fix-bug
labels: ["bugfix", "persistence", "update", "mark-complete"]
links:
  spec: ../specs/specs.md
  ticket: null
  adr: null
  pr: null
files:
  - phase-1/src/task_manager.py
tests:
  - Update task title and description - persists to JSON
  - Mark task as complete - persists to JSON
  - Session continuity verified - updates survive restart
---

## Prompt

i am trying to update the task and it is updating but don't reflect in tasks.json file means no updated title there

## Response snapshot

Fixed critical bug where `update_task()` and `mark_complete()` operations were not persisting changes to the JSON file.

**Root Cause:**

The `update_task()` and `mark_complete()` methods in `task_manager.py` were modifying task objects directly in memory but not calling `save_to_file()` to persist the changes to the JSON file.

**Bug Behavior:**
- User updates task title/description → Changes visible in current session
- User marks task complete → Status changes visible in current session
- User exits and restarts application → Changes lost, reverts to old values
- JSON file never updated with new values

**Code Analysis:**

1. **update_task() method (line 161-170):**
   ```python
   # Apply updates
   if new_title is not None and new_title != "":
       task.title = new_title.strip()

   if new_description is not None and new_description != "":
       task.description = new_description

   # Return success (BUG: no save_to_file() call)
   fields_str = ", ".join(updated_fields)
   return (True, f"[OK] Task {task_id} updated successfully! Updated: {fields_str}")
   ```

2. **mark_complete() method (line 239-246):**
   ```python
   # Toggle status
   task.completed = not task.completed

   # Determine status string
   status_str = "complete" if task.completed else "incomplete"

   # Return success (BUG: no save_to_file() call)
   return (True, f"[OK] Task {task_id} marked as {status_str}!", task.completed)
   ```

**Comparison with Working Methods:**

The `add_task()` and `delete_task()` methods correctly call `save_to_file()`:

```python
# add_task() - CORRECT
self.storage.add_task(task)  # add_task() internally calls save_to_file()

# delete_task() - CORRECT
self.storage.delete_task(task_id)  # delete_task() internally calls save_to_file()
```

However, `update_task()` and `mark_complete()` modify the task object directly without triggering a save.

**Fix Applied:**

Added `self.storage.save_to_file()` calls after modifications in both methods:

1. **update_task() fix:**
   ```python
   # Apply updates
   if new_title is not None and new_title != "":
       task.title = new_title.strip()

   if new_description is not None and new_description != "":
       task.description = new_description

   # Save changes to file (FIX)
   self.storage.save_to_file()

   # Return success
   fields_str = ", ".join(updated_fields)
   return (True, f"[OK] Task {task_id} updated successfully! Updated: {fields_str}")
   ```

2. **mark_complete() fix:**
   ```python
   # Toggle status
   task.completed = not task.completed

   # Save changes to file (FIX)
   self.storage.save_to_file()

   # Determine status string
   status_str = "complete" if task.completed else "incomplete"

   # Return success
   return (True, f"[OK] Task {task_id} marked as {status_str}!", task.completed)
   ```

**Testing Results:**

1. **Test 1: Update Task**
   - Added task: "Test Task" / "Original description"
   - Updated to: "Updated Task Title" / "Updated description text"
   - Verified JSON file contains: "Updated Task Title" ✅
   - Verified JSON file contains: "Updated description text" ✅

2. **Test 2: Mark Complete**
   - Marked task 1 as complete
   - Verified JSON file contains: "completed": true ✅

3. **Test 3: Session Continuity**
   - Exited application
   - Restarted application
   - Verified task shows: [X] Updated Task Title ✅
   - Verified description persisted correctly ✅

4. **Test 4: Full Application Flow**
   - Add → Update → Mark Complete → Exit → Restart → List
   - All changes persisted correctly ✅

**Impact:**

- **Severity:** High - Data loss bug affecting core features
- **Affected Operations:** Update task, Mark complete
- **User Impact:** Users lost all updates and completion status changes on restart
- **Fix Complexity:** Simple - 2 lines added (one per method)

**Prevention:**

This bug occurred because:
1. Direct object modification bypasses storage layer
2. No consistent pattern for persistence (some methods call storage methods, others modify directly)

**Recommendation for Future:**
- Always route mutations through storage layer methods
- Or establish clear pattern: "modify object → call save_to_file()"
- Add integration tests that verify persistence across sessions

## Outcome

- ✅ Impact: Critical bug fixed - updates and mark complete now persist correctly
- 🧪 Tests: 4 test scenarios passed - update, mark complete, session continuity, full flow
- 📁 Files: 1 file modified (task_manager.py, 2 lines added)
- 🔁 Next prompts: Commit fix, update test plan, consider adding automated persistence tests
- 🧠 Reflection: Simple fix with major impact - highlights importance of consistent persistence patterns

## Evaluation notes (flywheel)

- Failure modes observed: Direct object modification bypassed persistence layer
- Graders run and results (PASS/FAIL): PASS - all persistence tests now passing
- Prompt variant (if applicable): User reported "updating but don't reflect in tasks.json"
- Next experiment (smallest change to try): Consider refactoring to always route mutations through storage layer for consistency
