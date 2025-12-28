"""TodoManager service for managing tasks in-memory."""

from typing import List
from models.task import Task


class TodoManager:
    """Manages todo tasks with CRUD operations and in-memory storage.

    This service maintains a list of tasks and provides methods to add, retrieve,
    update, delete, and modify task completion status. All data is stored in-memory
    and persists only for the duration of the application session.

    Attributes:
        _tasks: List of all task objects
        _next_id: Counter for generating unique sequential task IDs (never reused)
    """

    def __init__(self) -> None:
        """Initialize TodoManager with empty task list and ID counter starting at 1."""
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: str) -> int:
        """Add a new task with the given title and description.

        Args:
            title: Short summary of the task (must be non-empty after stripping whitespace)
            description: Detailed description (must be non-empty after stripping whitespace)

        Returns:
            The unique ID assigned to the newly created task

        Raises:
            ValueError: If title or description is empty or only whitespace
        """
        # Validate title
        if not title or title.strip() == "":
            raise ValueError("Title cannot be empty")

        # Validate description
        if not description or description.strip() == "":
            raise ValueError("Description cannot be empty")

        # Create new task with current next_id
        task = Task(
            id=self._next_id,
            title=title.strip(),
            description=description.strip(),
            is_complete=False
        )

        # Add to task list
        self._tasks.append(task)

        # Increment ID counter (ID is never reused)
        task_id = self._next_id
        self._next_id += 1

        return task_id

    def get_all_tasks(self) -> List[Task]:
        """Retrieve all tasks.

        Returns:
            A copy of the task list (may be empty)
        """
        return self._tasks.copy()

    def get_task_by_id(self, task_id: int) -> Task | None:
        """Find and return a task by its ID.

        Args:
            task_id: The unique identifier of the task to find

        Returns:
            The Task object if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: str | None, description: str | None) -> bool:
        """Update the title and/or description of an existing task.

        Args:
            task_id: The unique identifier of the task to update
            title: New title (None to keep current title, empty string not allowed)
            description: New description (None to keep current, empty string not allowed)

        Returns:
            True if task was found and updated, False if task_id not found

        Raises:
            ValueError: If provided title or description is empty or only whitespace
        """
        # Find the task
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        # Validate and update title if provided
        if title is not None:
            if not title or title.strip() == "":
                raise ValueError("Title cannot be empty")
            task.title = title.strip()

        # Validate and update description if provided
        if description is not None:
            if not description or description.strip() == "":
                raise ValueError("Description cannot be empty")
            task.description = description.strip()

        return True

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by its ID.

        Args:
            task_id: The unique identifier of the task to delete

        Returns:
            True if task was found and deleted, False if task_id not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        self._tasks.remove(task)
        return True

    def mark_complete(self, task_id: int) -> bool:
        """Mark a task as complete.

        Args:
            task_id: The unique identifier of the task to mark complete

        Returns:
            True if task was found and marked complete, False if task_id not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        task.is_complete = True
        return True

    def mark_incomplete(self, task_id: int) -> bool:
        """Mark a task as incomplete.

        Args:
            task_id: The unique identifier of the task to mark incomplete

        Returns:
            True if task was found and marked incomplete, False if task_id not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        task.is_complete = False
        return True
