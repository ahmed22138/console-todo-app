# Research: Todo App Implementation

**Feature**: 001-todo-app
**Date**: 2025-12-25
**Purpose**: Technical research and decision rationale for implementation planning

## Research Topics

### 1. Python 3.13 Features for Clean Code

**Question**: What Python 3.13+ features support clean, maintainable code?

**Findings**:
- **Type Hints (PEP 484, 604, 613)**: Modern union syntax `X | None` instead of `Optional[X]`
- **Dataclasses (PEP 557)**: Clean data containers with `@dataclass` decorator
- **Structural Pattern Matching (PEP 634)**: match/case for menu handling (Python 3.10+)
- **Type Aliases (PEP 613)**: `TypeAlias` for clearer type definitions
- **Generic Improvements**: Better generic type support for collections

**Decision**: Use dataclass for Task model, type hints throughout, modern union syntax

**Rationale**: Aligns with constitution requirement for Python 3.13+, improves code clarity and type safety

**Alternatives Considered**:
- NamedTuple: Less flexible than dataclass, harder to modify
- Regular class: More boilerplate, less Pythonic for simple data structures

---

### 2. Input Validation Strategies

**Question**: How to validate console input for robustness and user experience?

**Findings**:
- **Try-Except Pattern**: Standard for numeric input validation
- **Strip and Check**: Remove whitespace, check for empty strings
- **User-Friendly Messages**: Clear error messages with context
- **Loop Until Valid**: Re-prompt on invalid input vs. fail-fast

**Decision**:
- Use try-except for numeric input (menu choices, task IDs)
- Use strip() and boolean checks for string validation
- Provide specific error messages ("Please enter a number between 1-7")
- Re-prompt for invalid input in menu loop

**Rationale**:
- Explicit error handling (constitution requirement)
- Better user experience (spec success criteria SC-006, SC-007)
- Handles edge cases identified in spec

**Alternatives Considered**:
- Regex validation: Overkill for simple numeric/empty checks
- Third-party validation library: Violates standard library constraint

---

### 3. In-Memory Data Management

**Question**: Best data structure for storing tasks in-memory?

**Findings**:

**Option A: List of Task Objects**
- Pros: Simple, ordered, supports sequential IDs naturally
- Cons: O(n) lookup by ID
- Performance: Linear search acceptable for <100 tasks (spec constraint)

**Option B: Dictionary {id: Task}**
- Pros: O(1) lookup by ID
- Cons: Requires separate counter for next_id, no natural ordering
- Performance: Overkill for small dataset

**Option C: List + Dict (dual index)**
- Pros: Best of both worlds
- Cons: Unnecessary complexity, violates YAGNI principle

**Decision**: List of Task objects with sequential ID generation

**Rationale**:
- Meets performance goals (<2 seconds for 100 tasks)
- Simplest solution (constitution: complexity budget, YAGNI)
- Natural ordering preserves insertion order
- Easy to implement "get all tasks" (just return list copy)

**ID Generation Strategy**:
- Maintain `next_id` counter in TodoManager
- Start at 1, increment on each add
- Never reuse IDs even after deletion (spec requirement)

---

### 4. Menu-Driven CLI Patterns

**Question**: Best practices for console menu interaction?

**Findings**:

**Standard Pattern**:
```python
while True:
    display_menu()
    choice = get_menu_choice()
    if choice == 7:  # Exit
        break
    handle_choice(choice)
```

**Error Handling**:
- Invalid input: show error, re-display menu
- Empty input: treat as invalid, re-prompt
- Out-of-range: show valid range, re-prompt

**User Feedback**:
- Success: "✓ Task added successfully (ID: 1)"
- Error: "✗ Error: Task not found (ID: 99)"
- Info: "--- All Tasks ---" (section headers)

**Decision**:
- Use infinite loop with break on exit
- Centralized error display function
- Consistent feedback format (symbols + context)

**Rationale**:
- Standard console app pattern (familiar to developers)
- Meets success criteria SC-006 (95% feedback coverage)
- Clear, actionable messages (SC-007)

---

## Technology Choices

| Technology | Choice | Rationale |
|------------|--------|-----------|
| Language | Python 3.13+ | Constitution requirement |
| Data Container | dataclass | Modern, clean, type-safe |
| Storage | List[Task] | Simple, meets performance goals |
| Type Hints | Full coverage | Constitution requirement (production-ready) |
| Error Handling | Explicit try-except | Constitution requirement |
| Menu Pattern | while True + break | Standard pattern, simple |
| Dependencies | Standard library only | Constitution requirement |

---

## Best Practices Applied

### Clean Architecture
- **Models Layer**: Pure data (Task dataclass)
- **Services Layer**: Business logic (TodoManager)
- **Presentation Layer**: User interaction (MenuCLI)
- **Dependencies point inward**: CLI → Services → Models

### Type Safety
- Type hints on all function signatures
- Use modern union syntax: `str | None` instead of `Optional[str]`
- Type aliases for complex types if needed

### Error Handling
- Validate at boundaries (user input, TodoManager operations)
- Raise ValueError for business logic violations
- Return bool/None for operations that may fail
- Display user-friendly messages at CLI layer

### Code Organization
- One class per file (Task, TodoManager, MenuCLI)
- Single responsibility principle (each class one purpose)
- No circular dependencies
- Clear module naming (models/, services/, cli/)

---

## Validation Rules

### Input Validation
- **Task Title**: Non-empty after strip(), required
- **Task Description**: Non-empty after strip(), required
- **Task ID**: Positive integer, must exist in task list
- **Menu Choice**: Integer between 1-7 inclusive

### Business Logic Validation
- **Add Task**: Title and description must not be empty
- **Update Task**: Task ID must exist; if title/description provided, must not be empty
- **Delete Task**: Task ID must exist
- **Mark Complete/Incomplete**: Task ID must exist

### Error Messages
- "Error: Title cannot be empty"
- "Error: Task not found (ID: 5)"
- "Error: Please enter a number between 1-7"
- "Error: Invalid input. Please enter a valid number"

---

## Performance Considerations

**Target**: 100 tasks max per session (spec)

**Operations Complexity**:
- Add task: O(1) - append to list
- View all: O(n) - iterate and display
- Find by ID: O(n) - linear search
- Update: O(n) - find then modify
- Delete: O(n) - find then remove
- Mark complete: O(n) - find then modify

**Performance Estimate**:
- 100 tasks × O(n) operations = acceptable for console app
- View all tasks: <2 seconds (spec SC-002) ✓
- Add/update: <5 seconds (spec SC-001, SC-003) ✓

**Optimization Not Needed**: Linear search perfectly adequate for this scale

---

## Risk Analysis

| Risk | Mitigation | Status |
|------|-----------|--------|
| Empty input crashes app | Validate all inputs, strip whitespace | ✅ Addressed |
| Non-numeric input crashes app | Try-except with user-friendly messages | ✅ Addressed |
| Invalid IDs cause errors | Check task existence before operations | ✅ Addressed |
| Data lost on exit | Expected behavior (in-memory only, spec requirement) | ✅ By design |
| Type errors at runtime | Full type hints + type checker (mypy) | ✅ Addressed |

---

## Alternatives Not Chosen

### Why Not Use...

**SQLite Database**:
- ❌ Violates constitution (in-memory only)
- ❌ Unnecessary complexity for session-based data

**JSON File Persistence**:
- ❌ Violates constitution (no file I/O)
- ❌ Out of scope per spec

**Click or Argparse for CLI**:
- ❌ Unnecessary dependency
- ❌ Menu-driven interaction simpler with basic input()

**Pydantic for Validation**:
- ❌ External dependency (violates constitution)
- ❌ Overkill for simple validation rules

**UUID for Task IDs**:
- ❌ Spec requires simple numeric IDs
- ❌ More complex than needed

---

## Open Questions

None. All technical decisions resolved with clear rationale aligned to:
- Constitution requirements ✓
- Spec requirements ✓
- User story priorities ✓
- Success criteria ✓
