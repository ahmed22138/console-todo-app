---
id: 002
title: Create implementation plan
stage: plan
date: 2025-12-25
surface: agent
model: claude-sonnet-4-5
feature: 001-todo-app
branch: 001-todo-app
user: User
command: /sp.plan
labels: ["plan", "architecture", "clean-architecture", "python", "design"]
links:
  spec: specs/001-todo-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-todo-app/plan.md
  - specs/001-todo-app/research.md
  - specs/001-todo-app/data-model.md
  - specs/001-todo-app/quickstart.md
tests:
  - None (planning phase)
---

## Prompt

PLAN:
1. Design task data structure
2. Design TodoManager to handle task logic
3. Implement CLI menu system
4. Implement CRUD operations
5. Implement completion toggle
6. Validate inputs and IDs
7. Ensure clean separation of concerns

## Response snapshot

Created comprehensive implementation plan for Todo App with complete architecture design and supporting artifacts.

**Plan File**: `specs/001-todo-app/plan.md` (371 lines)

### Technical Context Defined:
- **Language**: Python 3.13+ (standard library only)
- **Storage**: In-memory list of Task objects
- **Architecture**: Clean 3-layer (Models → Services → CLI)
- **Performance**: <2-5 seconds per operation (<100 tasks)

### Constitution Compliance: ✅ ALL 9 GATES PASSED
- Spec-driven development ✅
- No manual coding ✅
- Clean Python architecture (3 layers) ✅
- Console-based only ✅
- In-memory storage only ✅
- Python 3.13+ ✅
- Spec history (PHR system) ✅
- Single responsibility ✅
- Production-ready code ✅

### Project Structure:
```
src/
├── models/task.py          # Task dataclass (domain)
├── services/todo_manager.py # CRUD logic (business)
├── cli/menu.py             # User interaction (presentation)
└── main.py                 # Application entry point
```

### Phase 0: Research (research.md - 271 lines)
**Decisions Made**:
1. **Task Storage**: List[Task] - simple, meets <100 task perf goal
2. **ID Generation**: Sequential counter, never reused
3. **Task Model**: Dataclass with type hints
4. **Input Validation**: Try-except with user-friendly messages
5. **Menu Pattern**: `while True` with break on exit

**Alternatives Rejected**:
- Dict storage (unnecessary complexity)
- UUID IDs (spec requires simple numeric)
- External validation libraries (violates standard lib constraint)
- File/DB persistence (violates constitution)

### Phase 1: Design Artifacts

**Data Model** (data-model.md - 334 lines):
- **Task Entity**: id, title, description, is_complete
- **Validation Rules**: Non-empty title/description, sequential IDs
- **State Transitions**: Created (incomplete) → toggle complete/incomplete
- **Python Implementation**: `@dataclass` with type hints

**Internal API Contracts**:

**TodoManager** (7 methods):
- `add_task(title, desc) -> int` - Returns new ID
- `get_all_tasks() -> list[Task]` - Returns all tasks
- `get_task_by_id(id) -> Task | None` - Find by ID
- `update_task(id, title?, desc?) -> bool` - Update fields
- `delete_task(id) -> bool` - Remove task
- `mark_complete(id) -> bool` - Set complete
- `mark_incomplete(id) -> bool` - Set incomplete

**MenuCLI** (7 methods):
- Display menu, get choice, prompt details/ID
- Display tasks, success, error messages

**Quickstart Guide** (quickstart.md - 295 lines):
- Prerequisites: Python 3.13+, no dependencies
- Running: `python src/main.py`
- Complete example session with all 7 menu options
- Error handling examples
- Important notes on in-memory data

### Architecture Design:

**Clean Architecture Layers**:
```
main.py → MenuCLI → TodoManager → Task
(entry)   (present) (business)   (domain)
```

**Dependency Flow**: CLI → Services → Models (no circular deps)

**User Story Mapping**:
- P1: Add/View (Task + TodoManager.add/get_all + display)
- P2: Mark Complete/Incomplete (TodoManager.mark_*)
- P3: Update (TodoManager.update_task)
- P4: Delete (TodoManager.delete_task)

### Edge Cases Addressed:
- Empty task list operations
- Invalid task IDs (non-existent, negative, non-numeric)
- Empty title/description inputs
- Invalid menu choices
- Non-sequential IDs after deletions

### Next Steps:
1. User reviews and approves plan
2. Run `/sp.tasks` to generate detailed task list
3. Tasks organized by user story priority (P1 → P4)
4. Run `/sp.implement` to execute approved tasks

**Estimated Deliverables**: 4 Python files with full validation, error handling, type hints, docstrings

## Outcome

- ✅ Impact: Complete implementation plan ready for task generation. All architecture decisions documented with rationale. Constitution compliance verified.
- 🧪 Tests: Planning phase - no tests (tests not requested in spec)
- 📁 Files: Created plan.md (371 lines), research.md (271 lines), data-model.md (334 lines), quickstart.md (295 lines)
- 🔁 Next prompts: `/sp.tasks` to generate task list from this plan
- 🧠 Reflection: Plan successfully translates user's 7-point outline into concrete 3-layer architecture. Research phase resolved all technical unknowns. Data model fully specified with validation rules. No ADRs needed (straightforward decisions per constitution). Ready for task generation.

## Evaluation notes (flywheel)

- Failure modes observed: None - all constitution gates passed, no technical unknowns remain
- Graders run and results (PASS/FAIL): Constitution Check PASS (9/9 gates), Quality validation PASS
- Prompt variant (if applicable): User provided custom plan outline (7 steps) which was incorporated into standard plan structure
- Next experiment (smallest change to try): Monitor task generation to ensure proper P1→P4 priority ordering and clean separation into foundation/user-story phases
