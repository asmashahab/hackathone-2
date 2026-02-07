# Claude Code Instructions - Phase I

**Project:** Todo Console Application - Phase I
**Type:** Command-line application
**Language:** Python 3.13+
**Package Manager:** UV

---

## Project Overview

This is Phase I of the "Evolution of Todo" hackathon project. It's a command-line todo application built using **Spec-Driven Development** with Claude Code.

**Key Features:**
- 5 core operations (Add, View, Update, Delete, Mark Complete)
- JSON file persistence (tasks saved between sessions)
- 4-layer clean architecture
- Type hints and comprehensive docstrings

**Key Constraint:** All code was generated via Spec-Driven Development. No manual coding was performed.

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
├── README.md               # User documentation
└── CLAUDE.md               # This file
```

---

## Architecture

**4-Layer Clean Architecture:**

1. **User Interface Layer** (`main.py`)
   - Command-line interface
   - User input/output handling
   - Command routing

2. **Business Logic Layer** (`src/task_manager.py`)
   - TaskManager class
   - Coordinates operations
   - Enforces business rules

3. **Validation Layer** (`src/validators.py`)
   - Input validation functions
   - Error message generation

4. **Data Layer** (`src/models.py`)
   - Task data model
   - In-memory storage (dictionary)
   - CRUD operations

---

## Key Design Decisions

### Storage Strategy
- **Choice:** JSON file persistence with in-memory dictionary
- **Rationale:**
  - O(1) lookup for update, delete, mark complete operations
  - Automatic persistence between sessions
  - Human-readable format for debugging
  - No external database dependencies
- **Alternative Rejected:** Pure in-memory (data loss on exit)
- **File:** `tasks.json` in phase-1 directory

### Error Handling
- **Choice:** Return tuples (success, message, data)
- **Rationale:** Explicit success/failure, no exception handling needed
- **Pattern:** `(bool, str, ...)` for all operations

### ID Generation
- **Choice:** Sequential integers starting from 1
- **Rationale:** Human-readable, simple, sufficient for Phase I
- **Guarantee:** IDs never reused, even after deletion
- **Persistence:** next_id counter saved to JSON file

### Windows Compatibility
- **Issue:** Unicode characters caused encoding errors on Windows
- **Solution:** Replaced all Unicode with ASCII equivalents
  - Box drawing (╔═╗) → ASCII (=)
  - Checkmarks (✓✗) → ASCII ([OK], [ERROR])
  - Status icons (○✓) → ASCII ([ ], [X])

---

## Running the Application

### Start Application
```bash
python main.py
```

### Available Commands
- `add` - Add a new task
- `list` - View all tasks
- `update` - Update a task
- `delete` - Delete a task
- `complete` - Mark task as complete/incomplete
- `exit` - Exit application

---

## Code Standards

### Type Hints
- **Required:** All function parameters and return types
- **Format:** Python 3.13+ syntax (e.g., `list[Task]`, `str | None`)

### Docstrings
- **Required:** All public functions and classes
- **Format:** Google-style docstrings
- **Content:** Description, Args, Returns, Guarantees

### Validation
- **Timing:** Always validate before processing
- **Pattern:** Fail fast (return error immediately)
- **Atomicity:** No partial state changes on validation failure

---

## Testing

### Manual Testing Performed
All features tested with comprehensive scenarios:
- Add task: with/without description, validation errors
- View tasks: empty list, single/multiple tasks, mixed status
- Update task: title only, description only, both fields
- Delete task: existing/non-existent, confirmation
- Mark complete: toggle status, multiple times

### Test Results
- **Status:** ✅ All tests passed
- **Features:** 5/5 working correctly
- **Edge Cases:** All handled gracefully
- **Crashes:** Zero

---

## Modifications Guidelines

### If You Need to Modify This Code

**IMPORTANT:** This project follows Spec-Driven Development. To make changes:

1. **Update Specifications First**
   - Modify `../specs/specs.md` with new requirements
   - Update `../specs/plan.md` if architecture changes
   - Update `../specs/tasks.md` with new tasks

2. **Generate Code via Claude Code**
   - Use specifications to generate new code
   - Do not manually edit code
   - Follow the same 4-layer architecture

3. **Maintain Principles**
   - Keep type hints on all functions
   - Keep docstrings comprehensive
   - Validate inputs before processing
   - Return tuples for success/error indication

---

## Common Tasks

### Add a New Feature

1. Write specification in `../specs/specs.md`
2. Update plan in `../specs/plan.md`
3. Add tasks to `../specs/tasks.md`
4. Generate code following existing patterns
5. Test thoroughly
6. Update README.md

### Fix a Bug

1. Identify which layer has the issue
2. Check specification for expected behavior
3. Update code to match specification
4. If specification is wrong, update it first
5. Test the fix
6. Document in PHR

### Improve Performance

1. Profile to identify bottleneck
2. Document findings in `../specs/research.md`
3. Update plan with optimization approach
4. Implement changes
5. Measure improvement
6. Document results

---

## Dependencies

### Standard Library Only
This project uses only Python standard library:
- `datetime` - For task timestamps
- `typing` - For type hints

### No External Dependencies
- No pip packages required
- No requirements.txt needed
- Pure Python implementation

---

## Known Limitations (Phase I)

These are intentional limitations for Phase I:

- ⚠️ **Single User:** No multi-user support
- ⚠️ **No Search:** View shows all tasks only
- ⚠️ **No Priorities:** Basic features only
- ⚠️ **ASCII Only:** No Unicode for Windows compatibility
- ⚠️ **Local Storage:** JSON file stored locally (no cloud sync)

These will be addressed in future phases.

---

## Future Phases

### Phase II: Full-Stack Web Application
- Migrate to PostgreSQL database
- Add Next.js frontend
- Add FastAPI backend
- Implement user authentication

### Phase III: AI Chatbot
- Add OpenAI ChatKit interface
- Implement MCP server
- Natural language task management

### Phase IV-V: Cloud Deployment
- Kubernetes deployment
- Event-driven architecture (Kafka)
- Distributed runtime (Dapr)

---

## Troubleshooting

### Application Won't Start
```bash
# Check Python version (must be 3.13+)
python --version

# Ensure you're in the correct directory
cd phase-1

# Run directly
python main.py
```

### Import Errors
```bash
# Ensure src/__init__.py exists
ls src/__init__.py

# Run from phase-1 directory (not from src/)
cd phase-1
python main.py
```

### Unicode Errors
All Unicode symbols have been replaced with ASCII. If you still see errors:
- Ensure you're using the latest version of the code
- Check that no Unicode symbols were accidentally added

---

## Development Workflow

### Spec-Driven Development Process

```
1. Constitution → Define principles
2. Specify → Write requirements (WHAT)
3. Plan → Design architecture (HOW)
4. Tasks → Break into atomic units
5. Implement → Generate code via Claude Code
6. Test → Validate against acceptance criteria
7. Document → Update README and PHRs
```

**Key Rule:** Specifications come first, code comes second.

---

## References

- **Specifications:** `../specs/specs.md`
- **Technical Plan:** `../specs/plan.md`
- **Task Breakdown:** `../specs/tasks.md`
- **Research:** `../specs/research.md`
- **Contracts:** `../specs/contracts/internal-api-contracts.md`
- **Testing:** `../tests/test-plan.md`

---

## Contact & Support

For questions about this implementation:
1. Review the specifications in `../specs/`
2. Check the README.md for usage instructions
3. Review PHRs in `../history/prompts/` for development history

---

**Status:** ✅ Phase I Complete
**Next Phase:** Phase II - Full-Stack Web Application
**Submission:** Ready for December 7, 2025 deadline
