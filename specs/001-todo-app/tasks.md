---

description: "Task list for Todo App implementation"
---

# Tasks: Todo App

**Input**: Design documents from `/specs/001-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), data-model.md, research.md

**Tests**: Tests are NOT required (not mentioned in spec)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, at repository root (this project)
- Paths use forward slashes for cross-platform compatibility

---

## Phase 1: Setup (Project Initialization)

**Purpose**: Create project structure and prepare for implementation

- [x] T001 Create src/ directory structure (models/, services/, cli/)
- [x] T002 [P] Create empty __init__.py in src/ directory
- [x] T003 [P] Create empty __init__.py in src/models/ directory
- [x] T004 [P] Create empty __init__.py in src/services/ directory
- [x] T005 [P] Create empty __init__.py in src/cli/ directory

**Checkpoint**: Directory structure ready for implementation

---

## Phase 2: Foundational (No Blocking Prerequisites)

**Purpose**: This project has no shared infrastructure that blocks all user stories. Proceed directly to User Story 1.

**⚠️ NOTE**: Skipping this phase - all components are user-story specific

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add tasks with title and description, then view all tasks with IDs and completion status

**Independent Test**: Launch app, add 2-3 tasks with different titles and descriptions, view task list to verify all tasks displayed with IDs and status (initially incomplete)

### Implementation for User Story 1

- [x] T006 [P] [US1] Create Task dataclass in src/models/task.py with id, title, description, is_complete fields and __str__ method
- [x] T007 [US1] Create TodoManager class in src/services/todo_manager.py with __init__ method (initialize empty task list and next_id counter)
- [x] T008 [US1] Implement TodoManager.add_task(title, description) method in src/services/todo_manager.py with validation and ID generation
- [x] T009 [US1] Implement TodoManager.get_all_tasks() method in src/services/todo_manager.py to return copy of task list
- [x] T010 [US1] Create MenuCLI class in src/cli/menu.py with __init__ method accepting TodoManager instance
- [x] T011 [US1] Implement MenuCLI.display_menu() method in src/cli/menu.py showing 7 numbered options
- [x] T012 [US1] Implement MenuCLI.get_menu_choice() method in src/cli/menu.py with input validation (1-7) and error handling
- [x] T013 [US1] Implement MenuCLI.prompt_task_details() method in src/cli/menu.py to get title and description with validation
- [x] T014 [US1] Implement MenuCLI.display_tasks(tasks) method in src/cli/menu.py to show all tasks or "no tasks" message
- [x] T015 [US1] Implement MenuCLI.display_success(message) method in src/cli/menu.py for success feedback
- [x] T016 [US1] Implement MenuCLI.display_error(message) method in src/cli/menu.py for error feedback
- [x] T017 [US1] Implement MenuCLI.handle_add_task() method in src/cli/menu.py to prompt for details and call TodoManager.add_task
- [x] T018 [US1] Implement MenuCLI.handle_view_tasks() method in src/cli/menu.py to call get_all_tasks and display results
- [x] T019 [US1] Create main.py in src/ with imports, TodoManager and MenuCLI instantiation
- [x] T020 [US1] Implement main loop in src/main.py with menu display, choice handling for options 1 (add) and 2 (view), and exit on option 7

**Checkpoint**: At this point, User Story 1 (P1 - Add and View Tasks) is fully functional and testable independently - this is the MVP!

---

## Phase 4: User Story 2 - Mark Tasks Complete/Incomplete (Priority: P2)

**Goal**: Enable users to mark tasks as complete or incomplete to track progress

**Independent Test**: Add a task, mark it complete (verify status changes), mark it incomplete (verify status reverts), view list to confirm status display

### Implementation for User Story 2

- [x] T021 [P] [US2] Implement TodoManager.get_task_by_id(task_id) method in src/services/todo_manager.py to find and return task or None
- [x] T022 [P] [US2] Implement TodoManager.mark_complete(task_id) method in src/services/todo_manager.py to set is_complete=True
- [x] T023 [P] [US2] Implement TodoManager.mark_incomplete(task_id) method in src/services/todo_manager.py to set is_complete=False
- [x] T024 [US2] Implement MenuCLI.prompt_task_id() method in src/cli/menu.py to get task ID with numeric validation
- [x] T025 [US2] Implement MenuCLI.handle_mark_complete() method in src/cli/menu.py to prompt for ID and call mark_complete
- [x] T026 [US2] Implement MenuCLI.handle_mark_incomplete() method in src/cli/menu.py to prompt for ID and call mark_incomplete
- [x] T027 [US2] Update main loop in src/main.py to handle option 5 (mark complete) and option 6 (mark incomplete)

**Checkpoint**: At this point, User Stories 1 AND 2 both work independently

---

## Phase 5: User Story 3 - Update Task Details (Priority: P3)

**Goal**: Enable users to update title and description of existing tasks

**Independent Test**: Add a task, update its title and/or description, view list to verify changes reflected

### Implementation for User Story 3

- [x] T028 [US3] Implement TodoManager.update_task(task_id, title, description) method in src/services/todo_manager.py with partial update support and validation
- [x] T029 [US3] Implement MenuCLI.prompt_task_update_details() method in src/cli/menu.py to get new title/description (allow Enter to skip)
- [x] T030 [US3] Implement MenuCLI.handle_update_task() method in src/cli/menu.py to prompt for ID and new details, then call update_task
- [x] T031 [US3] Update main loop in src/main.py to handle option 3 (update task)

**Checkpoint**: At this point, User Stories 1, 2, AND 3 all work independently

---

## Phase 6: User Story 4 - Delete Tasks (Priority: P4)

**Goal**: Enable users to delete tasks by ID to remove unwanted items

**Independent Test**: Add tasks, delete one by ID, view list to verify removal, attempt to delete non-existent ID to verify error handling

### Implementation for User Story 4

- [x] T032 [US4] Implement TodoManager.delete_task(task_id) method in src/services/todo_manager.py to remove task from list
- [x] T033 [US4] Implement MenuCLI.handle_delete_task() method in src/cli/menu.py to prompt for ID and call delete_task
- [x] T034 [US4] Update main loop in src/main.py to handle option 4 (delete task)

**Checkpoint**: All user stories are now independently functional

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories and edge case handling

- [x] T035 [P] Add comprehensive docstrings to Task dataclass in src/models/task.py
- [x] T036 [P] Add comprehensive docstrings to all TodoManager methods in src/services/todo_manager.py
- [x] T037 [P] Add comprehensive docstrings to all MenuCLI methods in src/cli/menu.py
- [x] T038 [P] Add type hints to all function signatures in src/main.py
- [x] T039 Verify all error messages follow format "Error: <specific message>" for consistency across all files
- [x] T040 Test edge case: empty title/description input and verify validation works in add and update operations
- [x] T041 Test edge case: non-numeric menu choice and task ID input, verify error handling displays helpful messages
- [x] T042 Test edge case: operations on empty task list (view, update, delete, mark) verify appropriate messages shown
- [x] T043 Test edge case: invalid task IDs (non-existent, after deletions) verify "Task not found" errors display
- [x] T044 Verify PEP 8 compliance across all Python files (naming conventions, line length, imports)
- [x] T045 Add module-level docstrings to all Python files (task.py, todo_manager.py, menu.py, main.py)
- [x] T046 Final integration test: Run complete user workflow (add → view → mark complete → update → delete → view → exit)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: SKIPPED (no blocking prerequisites)
- **User Story 1 (Phase 3)**: Depends on Setup completion - this is the MVP
- **User Story 2 (Phase 4)**: Depends on Setup, uses components from US1 (TodoManager, MenuCLI)
- **User Story 3 (Phase 5)**: Depends on Setup, uses components from US1 (TodoManager, MenuCLI)
- **User Story 4 (Phase 6)**: Depends on Setup, uses components from US1 (TodoManager, MenuCLI)
- **Polish (Phase 7)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Setup - No dependencies on other stories (FOUNDATION)
- **User Story 2 (P2)**: Depends on US1 (uses TodoManager, MenuCLI, main loop) - extends existing infrastructure
- **User Story 3 (P3)**: Depends on US1 (uses TodoManager, MenuCLI, main loop) - extends existing infrastructure
- **User Story 4 (P4)**: Depends on US1 (uses TodoManager, MenuCLI, main loop) - extends existing infrastructure

### Critical Path

```
Setup (Phase 1)
    ↓
User Story 1 (Phase 3) ← MUST COMPLETE FIRST (creates foundation)
    ↓
US2, US3, US4 (Phases 4-6) ← Can proceed in parallel after US1
    ↓
Polish (Phase 7)
```

### Within Each User Story

**User Story 1 (Foundation)**:
1. T006: Task model (no dependencies)
2. T007-T009: TodoManager (depends on Task)
3. T010-T018: MenuCLI (depends on TodoManager, Task)
4. T019-T020: main.py (depends on all above)

**User Story 2-4 (Extensions)**:
- Each extends TodoManager, MenuCLI, and main.py created in US1
- Tasks within each story can be parallelized where marked [P]

### Parallel Opportunities

**Within Setup (Phase 1)**:
- T002, T003, T004, T005 can run in parallel (different directories)

**Within User Story 1**:
- T006 (Task model) can run independently
- T007 (TodoManager init) depends on T006
- T008, T009 (TodoManager methods) can run in parallel after T007
- T010 (MenuCLI init) can start after T007 completes
- T011-T016 (MenuCLI display methods) can run in parallel after T010

**Within User Story 2**:
- T021, T022, T023 (TodoManager methods) can run in parallel
- T024 (prompt method) can run in parallel with T021-T023

**Across User Stories (after US1 completes)**:
- User Stories 2, 3, 4 can be worked on in parallel by different developers
- Each adds independent methods to shared classes

---

## Parallel Example: User Story 1

```bash
# After Setup, these can run in parallel:
Task: "T006 [P] [US1] Create Task dataclass in src/models/task.py"

# After T007 completes, these can run in parallel:
Task: "T008 [US1] Implement add_task in src/services/todo_manager.py"
Task: "T009 [US1] Implement get_all_tasks in src/services/todo_manager.py"

# After T010 completes, these can run in parallel:
Task: "T011 [US1] Implement display_menu in src/cli/menu.py"
Task: "T012 [US1] Implement get_menu_choice in src/cli/menu.py"
Task: "T013 [US1] Implement prompt_task_details in src/cli/menu.py"
Task: "T014 [US1] Implement display_tasks in src/cli/menu.py"
Task: "T015 [US1] Implement display_success in src/cli/menu.py"
Task: "T016 [US1] Implement display_error in src/cli/menu.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T005)
2. Complete Phase 3: User Story 1 (T006-T020)
3. **STOP and VALIDATE**: Test User Story 1 independently
   - Add 2-3 tasks
   - View all tasks
   - Verify IDs, titles, descriptions, status displayed correctly
4. Deploy/demo if ready - you have a working MVP!

### Incremental Delivery

1. Complete Setup → Foundation ready
2. Add User Story 1 → Test independently → MVP deployed!
3. Add User Story 2 → Test independently → Mark complete/incomplete feature available
4. Add User Story 3 → Test independently → Update feature available
5. Add User Story 4 → Test independently → Delete feature available
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. **All complete Setup together** (T001-T005)
2. **All complete User Story 1 together** (T006-T020) - this is the foundation
3. **Once US1 is done, split the team**:
   - Developer A: User Story 2 (T021-T027)
   - Developer B: User Story 3 (T028-T031)
   - Developer C: User Story 4 (T032-T034)
4. Stories complete and integrate independently
5. **Team reunites for Polish** (T035-T046)

---

## Task Validation Checklist

✅ **Format Compliance**:
- All tasks use checkbox format: `- [ ] [TaskID] ...`
- Sequential task IDs (T001-T046)
- [P] marker present for parallelizable tasks
- [Story] label present for user story tasks (US1, US2, US3, US4)
- File paths specified in all implementation tasks

✅ **Completeness**:
- All 4 user stories have complete task coverage
- Each user story is independently testable
- Setup phase covers project initialization
- Polish phase covers cross-cutting concerns
- Total: 46 tasks across 7 phases

✅ **User Story Coverage**:
- US1 (P1 - Add/View): 15 tasks (T006-T020) - MVP
- US2 (P2 - Mark Complete): 7 tasks (T021-T027)
- US3 (P3 - Update): 4 tasks (T028-T031)
- US4 (P4 - Delete): 3 tasks (T032-T034)
- Setup: 5 tasks (T001-T005)
- Polish: 12 tasks (T035-T046)

✅ **Dependencies Clear**:
- Setup must complete before any user story
- User Story 1 must complete before other user stories (provides foundation)
- User Stories 2-4 can proceed in parallel after US1
- Polish requires all user stories complete

---

## Notes

- **[P] tasks** = different files or independent methods, no dependencies
- **[Story] label** maps task to specific user story for traceability
- Each user story is independently completable and testable
- Stop at any checkpoint to validate story independently
- Commit after each task or logical group
- **Tests not included**: Spec did not request tests, following constitution (only implement what's specified)
- **Type hints required**: All functions must have type hints per constitution
- **Docstrings required**: All public interfaces must have docstrings per constitution
- **PEP 8 compliance**: Mandatory per constitution

---

## Success Metrics

After completing all tasks, verify:

- ✅ All 4 user stories work independently
- ✅ MVP (User Story 1) can be deployed standalone
- ✅ All error cases handled gracefully
- ✅ Type hints on all functions
- ✅ Docstrings on all public interfaces
- ✅ PEP 8 compliant code
- ✅ No TODO or FIXME comments
- ✅ Production-ready code (constitution requirement)
