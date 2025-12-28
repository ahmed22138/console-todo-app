# Todo App

A simple, efficient command-line Todo application built with Python. Manage your daily tasks with an intuitive menu-driven interface.

## Features

- **Add Tasks**: Create new tasks with title and description
- **View Tasks**: Display all tasks with ID, title, description, and completion status
- **Update Tasks**: Modify existing task details
- **Delete Tasks**: Remove tasks by ID
- **Mark Complete/Incomplete**: Track task completion status
- **In-Memory Storage**: Fast, session-based data storage

## Installation

### Prerequisites
- Python 3.8 or higher

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/todo_app.git
cd todo_app
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv .venv
```

3. Activate the virtual environment:
   - **Windows**:
     ```bash
     .venv\Scripts\activate
     ```
   - **Linux/Mac**:
     ```bash
     source .venv/bin/activate
     ```

## Usage

Run the application:
```bash
python src/main.py
```

### Menu Options

```
Todo App Menu:
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task as Complete
6. Mark Task as Incomplete
7. Exit
```

### Example Workflow

1. **Add a Task**: Choose option 1, enter title and description
2. **View Tasks**: Choose option 2 to see all tasks
3. **Mark Complete**: Choose option 5, enter task ID
4. **Delete Task**: Choose option 4, enter task ID to remove

## Project Structure

```
todo_app/
├── src/
│   ├── __init__.py
│   ├── main.py              # Application entry point
│   ├── models/              # Data models (Task)
│   ├── services/            # Business logic (TodoManager)
│   └── cli/                 # Command-line interface
├── specs/                   # Project specifications
├── history/                 # Development history
└── README.md               # This file
```

## Technologies Used

- **Python 3.x**: Core programming language
- **In-Memory Storage**: No external database required
- **CLI-Based**: Simple command-line interaction

## Features Roadmap

- [x] Add tasks
- [x] View tasks
- [x] Update tasks
- [x] Delete tasks
- [x] Mark complete/incomplete
- [ ] File persistence
- [ ] Task categories
- [ ] Due dates
- [ ] Priority levels

## Constraints

- Data is stored in-memory only (resets on application restart)
- Single-user mode
- No external database required
- Command-line interface only

## License

This project is open source and available for educational purposes.

## Contributing

Feel free to fork this repository and submit pull requests for improvements!

---

**Note**: All data is stored in-memory and will be lost when the application exits.
