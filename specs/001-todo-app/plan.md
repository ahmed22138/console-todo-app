# Implementation Plan: Todo App

**Branch**: `001-todo-app` | **Date**: 2025-12-25 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/001-todo-app/spec.md`

## Summary

Build a console-based task management application in Python that allows users to add, view, update, delete, and track completion status of tasks. All data stored in-memory using clean architecture with clear separation between domain models, business logic, and presentation layers. User interacts via menu-driven CLI with robust input validation and error handling.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Standard library only (no external dependencies)
**Storage**: In-memory (Python data structures: list, dict)
**Testing**: Not required (per spec - tests not mentioned)
**Target Platform**: Cross-platform console (Windows, Linux, macOS)
**Project Type**: Single project (console application)
**Performance Goals**: <5 seconds for add/update operations, <2 seconds for view (up to 100 tasks)
**Constraints**: In-memory only, no file/database persistence, session-scoped data, console-only interface
**Scale/Scope**: Single-user, session-based, up to 100 tasks per session

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### ✅ Constitution Compliance Gates

| Principle | Requirement | Status | Notes |
|-----------|------------|--------|-------|
| I. Spec-Driven Development | Approved spec exists before planning | ✅ PASS | spec.md approved and validated |
| II. No Manual Coding | All code generated via workflow | ✅ PASS | Will be enforced during implementation |
| III. Clean Python Architecture | Separation of concerns (models/services/presentation) | ✅ PASS | Plan includes 3-layer architecture |
| IV. Console-Based Application | CLI only, no web/GUI | ✅ PASS | Menu-driven console interface specified |
| V. In-Memory Storage Only | No files, no databases | ✅ PASS | List-based storage in TodoManager |
| VI. Python 3.13+ | Modern Python, type hints, PEP 8 | ✅ PASS | Target version 3.13+ |
| VII. Spec History Updates | Track requirement changes | ✅ PASS | PHR system in place |
| VIII. Single Responsibility | Each component one purpose | ✅ PASS | Task (data), TodoManager (logic), CLI (presentation) |
| IX. Production-Ready Code | No TODOs, complete error handling | ✅ PASS | Will be enforced during implementation |

**Technical Constraints Compliance**:
- ✅ Language: Python 3.13+
- ✅ Type Checking: Will use type hints throughout
- ✅ Storage: In-memory only (list of Task objects)
- ✅ Interface: Console/CLI only
- ✅ Dependencies: Standard library only

**Quality Standards Compliance**:
- ✅ Type hints on all functions
- ✅ Docstrings on all public interfaces
- ✅ Explicit error handling
- ✅ Input validation at boundaries
- ✅ PEP 8 naming conventions

**Gate Result**: ✅ ALL GATES PASSED - Proceed to Phase 0

## Project Structure

### Documentation (this feature)

```text
specs/001-todo-app/
├── plan.md              # This file
├── research.md          # Phase 0: Architecture patterns and validation strategies
├── data-model.md        # Phase 1: Task entity definition
├── quickstart.md        # Phase 1: How to run the application
├── contracts/           # Phase 1: Internal API contracts (if needed)
└── checklists/
    └── requirements.md  # Spec quality validation (already exists)
```

### Source Code (repository root)

```text
src/
├── models/
│   └── task.py          # Task entity (dataclass with id, title, description, is_complete)
├── services/
│   └── todo_manager.py  # TodoManager (CRUD operations, in-memory list storage)
├── cli/
│   └── menu.py          # CLI menu system (user interaction, input validation)
└── main.py              # Application entry point
```

**Structure Decision**: Single project structure selected because:
- Console-only application (no frontend/backend split needed)
- Single-user, session-based (no API layer needed)
- Simple domain model (Task entity only)
- All code in one cohesive application

Clean architecture layers:
1. **Models** (`src/models/`): Domain entities (Task) - pure data, no logic
2. **Services** (`src/services/`): Business logic (TodoManager) - CRUD operations, validation
3. **CLI** (`src/cli/`): Presentation layer - user interaction, menu, input/output
4. **Main** (`src/main.py`): Application bootstrap - wires layers together

## Complexity Tracking

> **No violations detected - this section is empty**

All constitution principles are satisfied:
- Simple three-layer architecture (models → services → CLI)
- Standard library only (no external dependencies)
- In-memory storage using Python list
- No unnecessary abstractions

## Phase 0: Research & Technical Decisions

### Research Topics

1. **Python 3.13 Features for Clean Code**
   - Type hints best practices (PEP 484, 604, 613)
   - Dataclass usage for Task model
   - Modern error handling patterns

2. **Input Validation Strategies**
   - Console input validation (numeric IDs, non-empty strings)
   - Error message clarity and user feedback
   - Graceful handling of invalid menu choices

3. **In-Memory Data Management**
   - List vs Dict storage for tasks (decision: list with linear search for simplicity)
   - ID generation strategy (decision: sequential counter)
   - Task deletion without ID reuse (track next_id separately)

4. **Menu-Driven CLI Patterns**
   - Clear menu presentation
   - Input loop structure
   - Exit handling

### Decisions Made

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Task Storage | List of Task objects | Simple, meets <100 task performance goal, no indexing needed |
| ID Generation | Sequential counter (never reused) | Spec requirement: IDs not reused after deletion |
| Task Model | Dataclass with type hints | Immutable-friendly, clean, Pythonic for Python 3.13+ |
| Input Validation | Try-except with user-friendly messages | Explicit error handling per constitution |
| Menu Loop | While True with break on exit | Standard console app pattern |
| Error Display | Print to console with context | Console-only interface requirement |

## Phase 1: Design Artifacts

### Data Model (`data-model.md`)

**Task Entity**:
```
Task
├── id: int (unique, auto-generated, never reused)
├── title: str (required, non-empty)
├── description: str (required, non-empty)
└── is_complete: bool (default: False)
```

**Validation Rules**:
- Title: Must not be empty or whitespace-only
- Description: Must not be empty or whitespace-only
- ID: Auto-generated, starts at 1, increments, never reused

**State Transitions**:
- Creation: is_complete = False
- Mark Complete: is_complete → True
- Mark Incomplete: is_complete → False

### Internal API Contracts

**TodoManager Service** (in-memory operations):

```python
class TodoManager:
    def add_task(title: str, description: str) -> int
        # Returns: new task ID
        # Raises: ValueError if title/description empty

    def get_all_tasks() -> list[Task]
        # Returns: list of all tasks (may be empty)

    def get_task_by_id(task_id: int) -> Task | None
        # Returns: Task if found, None otherwise

    def update_task(task_id: int, title: str | None, description: str | None) -> bool
        # Returns: True if updated, False if task_id not found
        # Raises: ValueError if provided title/description empty

    def delete_task(task_id: int) -> bool
        # Returns: True if deleted, False if task_id not found

    def mark_complete(task_id: int) -> bool
        # Returns: True if updated, False if task_id not found

    def mark_incomplete(task_id: int) -> bool
        # Returns: True if updated, False if task_id not found
```

**CLI Menu** (user interaction):

```python
class MenuCLI:
    def display_menu() -> None
        # Shows menu options

    def get_menu_choice() -> int
        # Returns: validated menu choice (1-7)
        # Handles: invalid input with error message

    def prompt_task_details() -> tuple[str, str]
        # Returns: (title, description)
        # Validates: non-empty inputs

    def prompt_task_id() -> int
        # Returns: validated integer ID
        # Handles: non-numeric input

    def display_tasks(tasks: list[Task]) -> None
        # Displays all tasks or "no tasks" message

    def display_success(message: str) -> None
        # Shows success feedback

    def display_error(message: str) -> None
        # Shows error feedback
```

### Architecture Diagram

```
┌─────────────────────────────────────┐
│         main.py (Entry Point)       │
│  - Create TodoManager               │
│  - Create MenuCLI                   │
│  - Run main loop                    │
└────────────┬────────────────────────┘
             │
             ↓
┌─────────────────────────────────────┐
│      cli/menu.py (Presentation)     │
│  - Display menu                     │
│  - Get user input                   │
│  - Validate input                   │
│  - Display results                  │
└────────────┬────────────────────────┘
             │
             ↓
┌─────────────────────────────────────┐
│  services/todo_manager.py (Logic)   │
│  - CRUD operations                  │
│  - Business logic                   │
│  - In-memory storage (list)         │
│  - ID generation                    │
└────────────┬────────────────────────┘
             │
             ↓
┌─────────────────────────────────────┐
│      models/task.py (Domain)        │
│  - Task dataclass                   │
│  - Type definitions                 │
│  - No logic (pure data)             │
└─────────────────────────────────────┘
```

**Dependency Flow** (Clean Architecture):
- CLI depends on TodoManager and Task
- TodoManager depends on Task
- Task depends on nothing (pure domain model)
- No circular dependencies

### Quickstart Guide (`quickstart.md`)

**Prerequisites**:
- Python 3.13 or higher installed
- No external dependencies required

**Running the Application**:
```bash
python src/main.py
```

**Usage Flow**:
1. Launch application
2. See menu with 7 options
3. Enter number (1-7) to select action
4. Follow prompts for each action
5. View confirmation messages
6. Return to menu
7. Exit via option 7

**Example Session**:
```
=== Todo Application ===
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit

Enter choice: 1
Enter title: Buy groceries
Enter description: Milk, eggs, bread
✓ Task added successfully (ID: 1)

Enter choice: 2
--- All Tasks ---
[1] Buy groceries (Incomplete)
    Milk, eggs, bread

Enter choice: 7
Goodbye!
```

## Phase 2: Notes for Task Generation

**User Story Mapping**:
- P1 (Add/View): Task, TodoManager.add_task, get_all_tasks, display logic
- P2 (Complete/Incomplete): TodoManager.mark_complete, mark_incomplete
- P3 (Update): TodoManager.update_task
- P4 (Delete): TodoManager.delete_task

**Implementation Order** (for `/sp.tasks`):
1. Foundation: Task model, TodoManager skeleton
2. P1: Add and view (MVP)
3. P2: Mark complete/incomplete
4. P3: Update
5. P4: Delete
6. Polish: Error messages, edge cases

**File Creation Sequence**:
1. `src/models/task.py` (no dependencies)
2. `src/services/todo_manager.py` (depends on Task)
3. `src/cli/menu.py` (depends on Task, TodoManager)
4. `src/main.py` (wires everything together)

**Validation Points**:
- Task model: title/description non-empty
- Menu input: numeric choices 1-7
- ID input: numeric, positive integers
- TodoManager: all operations validate before execution

**Edge Cases to Handle**:
- Empty task list operations (view, update, delete)
- Invalid task IDs (non-existent, negative, non-numeric)
- Empty input for title/description
- Invalid menu choices

## Architectural Decision Records

No ADRs required at this stage. Key decisions are straightforward:
- **In-memory list storage**: Constitution requirement, simple for <100 tasks
- **Three-layer architecture**: Constitution requirement (clean architecture)
- **Standard library only**: Constitution requirement (minimize dependencies)
- **Sequential IDs**: Spec requirement (simple, predictable)

If user requests ADR creation, candidates would be:
1. "In-Memory Storage Strategy for Task Management"
2. "Three-Layer Architecture for Console Application"
3. "ID Generation and Lifecycle Management"

## Next Steps

1. **User reviews and approves this plan**
2. **Run `/sp.tasks`** to generate detailed task list from this plan
3. **Tasks will be organized by user story priority** (P1 → P2 → P3 → P4)
4. **Run `/sp.implement`** to execute approved tasks

**Estimated Deliverables**:
- 4 Python files (task.py, todo_manager.py, menu.py, main.py)
- Complete console application with all 5 features
- Full input validation and error handling
- Type hints and docstrings throughout
- PEP 8 compliant code
