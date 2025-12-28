# Quickstart Guide: Todo App

**Feature**: 001-todo-app
**Date**: 2025-12-25
**Purpose**: Get started with the Todo application quickly

## Prerequisites

- **Python 3.13 or higher** installed on your system
- **No external dependencies** required (uses standard library only)

### Check Python Version

```bash
python --version
# or
python3 --version
```

Expected output: `Python 3.13.0` or higher

---

## Installation

### 1. Clone or Download Repository

```bash
# If using git:
git clone <repository-url>
cd todo_app

# If downloaded as zip:
# Extract the archive and navigate to the todo_app directory
```

### 2. Verify Directory Structure

```
todo_app/
└── src/
    ├── models/
    │   └── task.py
    ├── services/
    │   └── todo_manager.py
    ├── cli/
    │   └── menu.py
    └── main.py
```

---

## Running the Application

### Start the Todo App

```bash
python src/main.py
```

Or on some systems:

```bash
python3 src/main.py
```

### Expected Output

```
=== Todo Application ===
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit

Enter your choice (1-7):
```

---

## Usage Guide

### 1. Add a Task

**Steps**:
1. Enter `1` at the main menu
2. Enter task title when prompted
3. Enter task description when prompted
4. See confirmation with assigned task ID

**Example**:
```
Enter your choice (1-7): 1
Enter task title: Buy groceries
Enter task description: Milk, eggs, bread
✓ Task added successfully (ID: 1)
```

---

### 2. View All Tasks

**Steps**:
1. Enter `2` at the main menu
2. See list of all tasks with IDs, titles, descriptions, and status

**Example**:
```
Enter your choice (1-7): 2

--- All Tasks ---
[1] Buy groceries (Incomplete)
    Milk, eggs, bread

[2] Finish project report (Complete)
    Complete sections 3-5 and proofread
```

**If No Tasks**:
```
Enter your choice (1-7): 2
No tasks found. Add a task to get started!
```

---

### 3. Update a Task

**Steps**:
1. Enter `3` at the main menu
2. Enter the task ID you want to update
3. Enter new title (or press Enter to keep current title)
4. Enter new description (or press Enter to keep current description)
5. See confirmation message

**Example**:
```
Enter your choice (1-7): 3
Enter task ID to update: 1
Enter new title (or press Enter to skip): Buy organic groceries
Enter new description (or press Enter to skip): Whole milk, free-range eggs, whole grain bread
✓ Task updated successfully (ID: 1)
```

---

### 4. Delete a Task

**Steps**:
1. Enter `4` at the main menu
2. Enter the task ID you want to delete
3. See confirmation message

**Example**:
```
Enter your choice (1-7): 4
Enter task ID to delete: 2
✓ Task deleted successfully (ID: 2)
```

---

### 5. Mark Task Complete

**Steps**:
1. Enter `5` at the main menu
2. Enter the task ID you want to mark complete
3. See confirmation message

**Example**:
```
Enter your choice (1-7): 5
Enter task ID to mark complete: 1
✓ Task marked as complete (ID: 1)
```

---

### 6. Mark Task Incomplete

**Steps**:
1. Enter `6` at the main menu
2. Enter the task ID you want to mark incomplete
3. See confirmation message

**Example**:
```
Enter your choice (1-7): 6
Enter task ID to mark incomplete: 1
✓ Task marked as incomplete (ID: 1)
```

---

### 7. Exit

**Steps**:
1. Enter `7` at the main menu
2. Application closes with goodbye message

**Example**:
```
Enter your choice (1-7): 7
Goodbye!
```

---

## Complete Example Session

```
$ python src/main.py

=== Todo Application ===
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit

Enter your choice (1-7): 1
Enter task title: Buy groceries
Enter task description: Milk, eggs, bread
✓ Task added successfully (ID: 1)

Enter your choice (1-7): 1
Enter task title: Finish project report
Enter task description: Complete sections 3-5 and proofread
✓ Task added successfully (ID: 2)

Enter your choice (1-7): 2

--- All Tasks ---
[1] Buy groceries (Incomplete)
    Milk, eggs, bread

[2] Finish project report (Incomplete)
    Complete sections 3-5 and proofread

Enter your choice (1-7): 5
Enter task ID to mark complete: 2
✓ Task marked as complete (ID: 2)

Enter your choice (1-7): 2

--- All Tasks ---
[1] Buy groceries (Incomplete)
    Milk, eggs, bread

[2] Finish project report (Complete)
    Complete sections 3-5 and proofread

Enter your choice (1-7): 4
Enter task ID to delete: 1
✓ Task deleted successfully (ID: 1)

Enter your choice (1-7): 2

--- All Tasks ---
[2] Finish project report (Complete)
    Complete sections 3-5 and proofread

Enter your choice (1-7): 7
Goodbye!
```

---

## Error Handling

### Invalid Menu Choice

```
Enter your choice (1-7): 9
✗ Error: Please enter a number between 1 and 7
```

### Non-Numeric Input

```
Enter your choice (1-7): hello
✗ Error: Invalid input. Please enter a valid number
```

### Empty Title

```
Enter task title:
✗ Error: Title cannot be empty
```

### Task Not Found

```
Enter task ID to delete: 99
✗ Error: Task not found (ID: 99)
```

---

## Important Notes

### Data Persistence
⚠️ **All data is stored in memory only**
- Tasks exist only while the application is running
- Closing the application will delete all tasks
- This is by design (per project requirements)

### Task IDs
- Task IDs start at 1 and increment
- Deleted task IDs are never reused
- If you delete task 2, the next new task will still get the next sequential ID (not 2)

### Single Session
- The application is designed for single-user, single-session use
- No login or multi-user support
- No file saving or loading

---

## Troubleshooting

### "Python not found"
- Ensure Python 3.13+ is installed
- Try `python3` instead of `python`
- Check PATH environment variable

### "No module named 'models'"
- Ensure you're in the `todo_app` directory (not inside `src/`)
- Run from repository root: `python src/main.py`

### Application Crashes
- Check Python version is 3.13 or higher
- Report issues with exact error message

---

## Next Steps

After familiarizing yourself with basic operations:
- Try updating tasks with partial changes (only title or only description)
- Test edge cases (empty list, invalid IDs)
- Explore completion status tracking for task management

For developers:
- See `plan.md` for architecture details
- See `data-model.md` for entity definitions
- See `research.md` for technical decisions
