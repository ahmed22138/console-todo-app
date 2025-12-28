# Data Model: Todo App

**Feature**: 001-todo-app
**Date**: 2025-12-25
**Purpose**: Define entities, attributes, relationships, and validation rules

## Entity: Task

### Description
Represents a single todo item that a user wants to track. Contains identification, descriptive information, and completion status.

### Attributes

| Attribute | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `id` | int | Yes | Auto-generated | Unique identifier, sequential starting from 1, never reused |
| `title` | str | Yes | None | Short summary of the task |
| `description` | str | Yes | None | Detailed description of what needs to be done |
| `is_complete` | bool | Yes | False | Completion status: True (complete) or False (incomplete) |

### Constraints

#### ID Constraints
- **Uniqueness**: Each task must have a unique ID
- **Sequential**: IDs start at 1 and increment by 1 for each new task
- **No Reuse**: Once assigned, an ID is never reused even if the task is deleted
- **Auto-Generated**: Users cannot specify IDs; system assigns them automatically

#### Title Constraints
- **Required**: Must be provided when creating a task
- **Non-Empty**: Cannot be empty string or only whitespace
- **Type**: Must be a string
- **No Length Limit**: Any non-empty string accepted (reasonable limits implicit in console input)

#### Description Constraints
- **Required**: Must be provided when creating a task
- **Non-Empty**: Cannot be empty string or only whitespace
- **Type**: Must be a string
- **No Length Limit**: Any non-empty string accepted

#### Completion Status Constraints
- **Type**: Boolean only (True or False)
- **Default**: New tasks default to False (incomplete)
- **Mutable**: Can be toggled between True and False any number of times

### Validation Rules

#### Creation Validation
```python
# When creating a new task:
def validate_task_creation(title: str, description: str) -> None:
    if not title or title.strip() == "":
        raise ValueError("Title cannot be empty")
    if not description or description.strip() == "":
        raise ValueError("Description cannot be empty")
```

#### Update Validation
```python
# When updating an existing task:
def validate_task_update(title: str | None, description: str | None) -> None:
    if title is not None and (not title or title.strip() == ""):
        raise ValueError("Title cannot be empty")
    if description is not None and (not description or description.strip() == ""):
        raise ValueError("Description cannot be empty")
```

### State Transitions

```
[Created] ──────────────────────────> is_complete = False
    │
    │ mark_complete()
    ↓
is_complete = True
    │
    │ mark_incomplete()
    ↓
is_complete = False
    │
    │ (can toggle indefinitely)
    ↓
```

**State Diagram**:
- **Initial State**: `is_complete = False` (when task is created)
- **Complete Transition**: `is_complete: False → True` (via mark_complete)
- **Incomplete Transition**: `is_complete: True → False` (via mark_incomplete)
- **No Terminal State**: Tasks can be toggled indefinitely until deleted

### Python Implementation

```python
from dataclasses import dataclass

@dataclass
class Task:
    """Represents a todo task with unique ID, title, description, and completion status."""

    id: int
    title: str
    description: str
    is_complete: bool = False

    def __str__(self) -> str:
        """Human-readable string representation for display."""
        status = "Complete" if self.is_complete else "Incomplete"
        return f"[{self.id}] {self.title} ({status})\n    {self.description}"
```

**Design Choices**:
- **Dataclass**: Clean, Pythonic, minimal boilerplate
- **Immutable**: Fields should not be modified directly; use TodoManager methods
- **Type Hints**: Full type coverage for type safety
- **String Representation**: Formatted for console display

---

## Relationships

### No Direct Relationships
The Task entity is standalone with no relationships to other entities:
- **No User Entity**: Single-user application (per spec assumptions)
- **No Category/Tag Entity**: Not in spec requirements
- **No Project Entity**: Not in spec requirements

### Indirect Relationships
Tasks are managed by TodoManager service:
- **TodoManager** maintains a list of Task objects
- **TodoManager** assigns IDs to new tasks
- **TodoManager** enforces validation rules
- **TodoManager** provides CRUD operations

---

## Data Storage

### In-Memory Structure
```python
# TodoManager internal storage:
class TodoManager:
    _tasks: list[Task]          # List of all task objects
    _next_id: int               # Counter for next ID to assign
```

**Storage Decisions**:
- **List**: Simple, ordered collection
- **Linear Search**: Acceptable performance for <100 tasks
- **No Indexing**: Avoid premature optimization
- **Sequential IDs**: Natural fit for list storage

### Data Lifecycle

1. **Creation**:
   - TodoManager generates next ID
   - Task object created with provided title/description
   - `is_complete` defaults to False
   - Task appended to internal list
   - ID counter incremented

2. **Read**:
   - Get all: Return copy of task list
   - Get by ID: Linear search through list

3. **Update**:
   - Find task by ID (linear search)
   - Create new Task object with updated fields
   - Replace in list (or modify in place if using mutable fields)

4. **Delete**:
   - Find task by ID (linear search)
   - Remove from list
   - ID is NOT reused (next_id keeps incrementing)

5. **Completion Toggle**:
   - Find task by ID (linear search)
   - Toggle `is_complete` field

---

## Validation Error Messages

| Error Condition | Error Message |
|-----------------|---------------|
| Empty title on create | "Error: Title cannot be empty" |
| Empty description on create | "Error: Description cannot be empty" |
| Empty title on update | "Error: Title cannot be empty" |
| Empty description on update | "Error: Description cannot be empty" |
| Task ID not found | "Error: Task not found (ID: {id})" |
| Invalid task ID type | "Error: Invalid input. Please enter a valid number" |

---

## Example Data

### Sample Task Objects

```python
# Task 1 (incomplete)
Task(
    id=1,
    title="Buy groceries",
    description="Milk, eggs, bread",
    is_complete=False
)

# Task 2 (complete)
Task(
    id=2,
    title="Finish project report",
    description="Complete sections 3-5 and proofread",
    is_complete=True
)

# Task 3 (incomplete, created after Task 4 was deleted)
Task(
    id=5,  # ID 4 was deleted and not reused
    title="Call dentist",
    description="Schedule cleaning appointment",
    is_complete=False
)
```

### Display Format

```
[1] Buy groceries (Incomplete)
    Milk, eggs, bread

[2] Finish project report (Complete)
    Complete sections 3-5 and proofread

[5] Call dentist (Incomplete)
    Schedule cleaning appointment
```

---

## Assumptions

1. **No Persistence**: Data exists only in memory during application session
2. **No Concurrency**: Single-user, single-threaded (no locking needed)
3. **No Soft Delete**: Deleted tasks are permanently removed from list
4. **No Audit Trail**: No history of changes tracked
5. **No Timestamps**: Creation/modification times not tracked (not in spec)
6. **Plain Text**: Title and description are plain text (no formatting, no markup)
7. **Character Encoding**: UTF-8 console encoding assumed (standard for modern terminals)

---

## Design Principles Applied

✅ **Single Responsibility**: Task represents only task data, no behavior
✅ **Type Safety**: All fields have explicit types
✅ **Validation at Boundaries**: TodoManager validates before creating/updating tasks
✅ **Immutability Encouraged**: Use TodoManager methods, not direct field modification
✅ **Clean Architecture**: Domain model (Task) has no dependencies on services or presentation
