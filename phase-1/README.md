# Todo Console App - Phase I

A command-line todo application built using **Spec-Driven Development** with Claude Code and Spec-Kit Plus.

**Phase:** Phase I - In-Memory Python Console App
**Hackathon:** Evolution of Todo - Spec-Driven Development
**Due Date:** December 7, 2025
**Points:** 100

---

## Features

### Basic Level (All Implemented)

1. ✅ **Add Task** - Create new todo items with title and optional description
2. ✅ **View Tasks** - Display all tasks with status indicators
3. ✅ **Update Task** - Modify existing task details (title and/or description)
4. ✅ **Delete Task** - Remove tasks from the list by ID
5. ✅ **Mark Complete** - Toggle task completion status

---

## Technology Stack

- **Language:** Python 3.13+
- **Package Manager:** UV
- **Storage:** JSON file persistence (tasks.json)
- **Development Method:** Spec-Driven Development with Claude Code

---

## Project Structure

```
phase-1/
├── src/
│   ├── __init__.py
│   ├── models.py           # Data layer (Task, TaskStorage)
│   ├── validators.py       # Validation layer
│   └── task_manager.py     # Business logic layer
├── main.py                 # User interface layer
├── pyproject.toml          # UV project configuration
└── README.md               # This file
```

### Architecture

**4-Layer Architecture:**
```
User Interface (main.py)
    ↓
Business Logic (task_manager.py)
    ↓
Validation (validators.py)
    ↓
Data Layer (models.py)
```

---

## Installation

### Prerequisites

- Python 3.13 or higher
- UV package manager

### Install UV (if not already installed)

**Windows (PowerShell):**
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Linux/macOS:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Setup Project

```bash
# Clone the repository
cd phase-1

# No additional dependencies needed - uses only Python standard library
```

---

## Usage

### Run the Application

```bash
# Using Python directly
python main.py

# Or using UV
uv run python main.py
```

### Available Commands

Once the application starts, you can use the following commands:

| Command | Description | Example |
|---------|-------------|---------|
| `add` | Add a new task | Enter title and optional description |
| `list` | View all tasks | Shows all tasks with status |
| `update` | Update a task | Enter task ID, then new title/description |
| `delete` | Delete a task | Enter task ID to delete |
| `complete` | Mark task as complete/incomplete | Enter task ID to toggle status |
| `exit` | Exit application | Closes the application |

---

## Example Usage

### 1. Add a Task

```
Enter command: add
Enter task title: Buy groceries
Enter task description (press Enter to skip): Milk, eggs, bread
[OK] Task added successfully! (ID: 1)
```

### 2. View Tasks

```
Enter command: list
============================================
            Your Tasks
============================================

[1] [ ] Buy groceries
    Description: Milk, eggs, bread

Total: 1 task (0 completed, 1 pending)
```

### 3. Mark Task as Complete

```
Enter command: complete
Enter task ID: 1
[OK] Task 1 marked as complete!
```

### 4. Update a Task

```
Enter command: update
Enter task ID: 1
Current task: Buy groceries

Enter new title (press Enter to keep current): Buy groceries and fruits
Enter new description (press Enter to keep current):
[OK] Task 1 updated successfully! Updated: title
```

### 5. Delete a Task

```
Enter command: delete
Enter task ID: 1
[OK] Task 1 deleted successfully! Deleted: "Buy groceries and fruits"
```

---

## Features in Detail

### Add Task
- **Title:** Required, 1-200 characters
- **Description:** Optional, max 1000 characters
- **Status:** Automatically set to pending
- **ID:** Auto-generated sequential number

### View Tasks
- Displays all tasks sorted by ID
- Shows status: `[ ]` for pending, `[X]` for completed
- Shows description or "(none)" if empty
- Summary statistics: total, completed, pending counts
- Friendly message when list is empty

### Update Task
- Update title only, description only, or both
- Press Enter to keep current value
- At least one field must be updated
- Validates new values before applying

### Delete Task
- Permanently removes task from list
- Shows deleted task title for confirmation
- Deleted IDs are never reused

### Mark Complete
- Toggles between pending and completed
- Can toggle multiple times
- Other task attributes remain unchanged

---

## Data Model

### Task Object

```python
{
    "id": int,              # Unique, sequential, never reused
    "title": str,           # 1-200 characters, required
    "description": str,     # Max 1000 characters, optional
    "completed": bool,      # True = completed, False = pending
    "created_at": datetime  # Timestamp of creation
}
```

### Storage

- **Type:** JSON file persistence with in-memory dictionary
- **File:** `tasks.json` (created automatically in phase-1 directory)
- **Key:** Task ID (integer)
- **Value:** Task object
- **Performance:** O(1) lookup, update, delete by ID
- **Persistence:** All changes automatically saved to file
- **Loading:** Tasks loaded from file on application start

---

## Validation Rules

### Title Validation
- ✅ Required (cannot be empty)
- ✅ 1-200 characters after stripping whitespace
- ✅ Leading/trailing whitespace is stripped

### Description Validation
- ✅ Optional (empty is valid)
- ✅ Max 1000 characters
- ✅ Whitespace is preserved

### Task ID Validation
- ✅ Must be numeric
- ✅ Must exist in storage

---

## Error Handling

All errors are handled gracefully with clear messages:

| Error | Message | Recovery |
|-------|---------|----------|
| Empty title | "Task title cannot be empty" | Re-prompt for title |
| Title too long | "Title must be between 1 and 200 characters" | Re-prompt for title |
| Description too long | "Description must be max 1000 characters" | Re-prompt for description |
| Invalid task ID | "Task ID must be a number" | Re-prompt for ID |
| Task not found | "Task with ID {id} not found" | Show tip to use 'list' |
| No updates | "Please provide at least one field to update" | Re-prompt or return |

---

## Design Decisions

### Why In-Memory Storage?
- **Phase I Requirement:** No database or file persistence
- **Simplicity:** Focus on core functionality
- **Performance:** Fast O(1) operations
- **Future:** Will migrate to database in Phase II

### Why Dictionary Storage?
- **O(1) Lookup:** Fast access by task ID
- **Efficient:** Update, delete, mark complete all require ID lookup
- **Simple:** Standard Python data structure

### Why Sequential IDs?
- **Human-Readable:** Easy to reference in commands
- **Predictable:** Users can easily remember IDs
- **Simple:** No complex ID generation logic

### Why ASCII Characters?
- **Compatibility:** Works on all terminals (Windows, Linux, macOS)
- **Reliability:** No Unicode encoding issues
- **Clarity:** `[ ]` and `[X]` are universally understood

---

## Testing

### Manual Testing Performed

All features tested with the following scenarios:

✅ **Add Task:**
- Add with title only
- Add with title and description
- Add with empty title (error)
- Add with title too long (error)

✅ **View Tasks:**
- View empty list
- View single task
- View multiple tasks
- View with mixed status (completed/pending)

✅ **Update Task:**
- Update title only
- Update description only
- Update both fields
- Update non-existent task (error)

✅ **Delete Task:**
- Delete existing task
- Delete non-existent task (error)

✅ **Mark Complete:**
- Mark pending task as complete
- Mark completed task as incomplete (toggle)
- Mark non-existent task (error)

### Test Results

**Status:** ✅ All tests passed
**Date:** 2026-02-08
**Features:** 5/5 working correctly
**Edge Cases:** All handled gracefully

---

## Limitations (Phase I)

- ⚠️ **No Persistence:** Data is lost when application exits (expected behavior)
- ⚠️ **Single User:** No multi-user support
- ⚠️ **No Search/Filter:** View shows all tasks only
- ⚠️ **No Priorities/Tags:** Basic level features only
- ⚠️ **No Due Dates:** Will be added in Phase V

These limitations are intentional for Phase I and will be addressed in future phases.

---

## Future Phases

### Phase II: Full-Stack Web Application
- Next.js frontend
- FastAPI backend
- PostgreSQL database (Neon)
- User authentication (Better Auth)

### Phase III: AI Chatbot
- OpenAI ChatKit interface
- OpenAI Agents SDK
- MCP server for task operations
- Natural language task management

### Phase IV: Local Kubernetes
- Docker containers
- Minikube deployment
- Helm charts
- kubectl-ai and kagent

### Phase V: Cloud Deployment
- Advanced features (recurring tasks, reminders, priorities)
- Kafka event streaming
- Dapr distributed runtime
- Cloud deployment (Azure/GCP/Oracle)

---

## Development Process

This application was built using **Spec-Driven Development**:

1. ✅ **Constitution** - Defined principles and standards
2. ✅ **Specification** - Documented all requirements
3. ✅ **Plan** - Designed 4-layer architecture
4. ✅ **Tasks** - Broke down into 25 atomic tasks
5. ✅ **Implementation** - Generated code via Claude Code

**Key Principle:** No manual coding - all code generated from specifications.

---

## JSON Persistence

### How It Works

Tasks are automatically saved to a `tasks.json` file in the phase-1 directory:

- **Automatic Saving:** Every add, update, delete, or mark complete operation saves to file
- **Automatic Loading:** Tasks are loaded from file when the application starts
- **Session Continuity:** Your tasks persist between application restarts
- **File Location:** `phase-1/tasks.json`

### JSON File Format

```json
{
  "tasks": [
    {
      "id": 1,
      "title": "Buy groceries",
      "description": "Milk, eggs, bread",
      "completed": false,
      "created_at": "2026-02-08T10:30:00.123456"
    }
  ],
  "next_id": 2
}
```

### Benefits

- ✅ **No Data Loss:** Tasks survive application restarts
- ✅ **Human Readable:** JSON format is easy to inspect and debug
- ✅ **Portable:** Copy tasks.json to backup or transfer tasks
- ✅ **Automatic:** No manual save/load commands needed

### File Management

**Backup Tasks:**
```bash
cp tasks.json tasks_backup.json
```

**Reset All Tasks:**
```bash
rm tasks.json
# Application will start fresh on next run
```

**Transfer Tasks:**
```bash
# Copy tasks.json to another machine
# Application will load tasks automatically
```

---

## Troubleshooting

### Application won't start
- Ensure Python 3.13+ is installed: `python --version`
- Check you're in the correct directory: `cd phase-1`

### Unicode errors on Windows
- All Unicode symbols have been replaced with ASCII equivalents
- If issues persist, ensure terminal encoding is set to UTF-8

### Commands not working
- Check spelling (commands are case-insensitive)
- Use `list` to see available commands
- Use `exit` to quit the application

---

## Contributing

This is a hackathon project following strict Spec-Driven Development principles. All changes must:
1. Update specifications first
2. Generate code via Claude Code
3. Follow the constitution principles
4. Maintain 4-layer architecture

---

## License

This project is part of the Panaversity Hackathon II - Evolution of Todo.

---

## Acknowledgments

- **Hackathon:** Panaversity, PIAIC, GIAIC
- **Development Method:** Spec-Driven Development with Claude Code
- **Framework:** Spec-Kit Plus
- **AI Assistant:** Claude Code (Sonnet 4.5)

---

## Contact

For questions or issues related to this hackathon project, please refer to the hackathon documentation.

---

**Status:** ✅ Phase I Complete
**Next Phase:** Phase II - Full-Stack Web Application
**Submission:** Ready for December 7, 2025 deadline
