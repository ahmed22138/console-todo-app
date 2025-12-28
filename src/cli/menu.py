"""Menu-driven CLI for the Todo App."""

from typing import List, Tuple
from models.task import Task
from services.todo_manager import TodoManager


class MenuCLI:
    """Command-line interface for interacting with the Todo application.

    This class handles all user interaction including menu display, input validation,
    and calling appropriate TodoManager methods based on user choices.

    Attributes:
        todo_manager: The TodoManager instance for task operations
    """

    def __init__(self, todo_manager: TodoManager) -> None:
        """Initialize MenuCLI with a TodoManager instance.

        Args:
            todo_manager: The TodoManager instance to use for task operations
        """
        self.todo_manager = todo_manager

    def display_menu(self) -> None:
        """Display the main menu with numbered options."""
        print("\n=== Todo Application ===")
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete")
        print("6. Mark Task Incomplete")
        print("7. Exit")

    def get_menu_choice(self) -> int:
        """Get and validate menu choice from user.

        Returns:
            Validated menu choice (1-7)

        Note:
            Re-prompts user until valid input is provided
        """
        while True:
            try:
                choice = int(input("\nEnter your choice (1-7): "))
                if 1 <= choice <= 7:
                    return choice
                else:
                    self.display_error("Please enter a number between 1 and 7")
            except ValueError:
                self.display_error("Invalid input. Please enter a valid number")

    def prompt_task_details(self) -> Tuple[str, str]:
        """Prompt user for task title and description with validation.

        Returns:
            Tuple of (title, description) - both non-empty strings

        Note:
            Re-prompts user until valid input is provided
        """
        while True:
            title = input("Enter task title: ").strip()
            if title:
                break
            self.display_error("Title cannot be empty")

        while True:
            description = input("Enter task description: ").strip()
            if description:
                break
            self.display_error("Description cannot be empty")

        return (title, description)

    def prompt_task_id(self) -> int:
        """Prompt user for task ID with numeric validation.

        Returns:
            Validated integer task ID

        Note:
            Re-prompts user until valid numeric input is provided
        """
        while True:
            try:
                task_id = int(input("Enter task ID: "))
                return task_id
            except ValueError:
                self.display_error("Invalid input. Please enter a valid number")

    def prompt_task_update_details(self) -> Tuple[str | None, str | None]:
        """Prompt user for new title and/or description (allow Enter to skip).

        Returns:
            Tuple of (title, description) where each can be None if skipped,
            or a non-empty string if provided
        """
        title_input = input("Enter new title (or press Enter to skip): ").strip()
        title = title_input if title_input else None

        description_input = input("Enter new description (or press Enter to skip): ").strip()
        description = description_input if description_input else None

        return (title, description)

    def display_tasks(self, tasks: List[Task]) -> None:
        """Display all tasks or a 'no tasks' message.

        Args:
            tasks: List of Task objects to display
        """
        if not tasks:
            print("\nNo tasks found. Add a task to get started!")
        else:
            print("\n--- All Tasks ---")
            for task in tasks:
                print(task)
                print()  # Blank line between tasks

    def display_success(self, message: str) -> None:
        """Display success feedback message.

        Args:
            message: Success message to display
        """
        print(f"✓ {message}")

    def display_error(self, message: str) -> None:
        """Display error feedback message.

        Args:
            message: Error message to display
        """
        print(f"✗ Error: {message}")

    def handle_add_task(self) -> None:
        """Handle the 'Add Task' menu option.

        Prompts user for task details and adds the task using TodoManager.
        """
        title, description = self.prompt_task_details()
        try:
            task_id = self.todo_manager.add_task(title, description)
            self.display_success(f"Task added successfully (ID: {task_id})")
        except ValueError as e:
            self.display_error(str(e))

    def handle_view_tasks(self) -> None:
        """Handle the 'View All Tasks' menu option.

        Retrieves all tasks from TodoManager and displays them.
        """
        tasks = self.todo_manager.get_all_tasks()
        self.display_tasks(tasks)

    def handle_update_task(self) -> None:
        """Handle the 'Update Task' menu option.

        Prompts for task ID and new details, then updates the task.
        """
        task_id = self.prompt_task_id()
        title, description = self.prompt_task_update_details()

        # Check if at least one field is provided
        if title is None and description is None:
            self.display_error("No changes provided")
            return

        try:
            success = self.todo_manager.update_task(task_id, title, description)
            if success:
                self.display_success(f"Task updated successfully (ID: {task_id})")
            else:
                self.display_error(f"Task not found (ID: {task_id})")
        except ValueError as e:
            self.display_error(str(e))

    def handle_delete_task(self) -> None:
        """Handle the 'Delete Task' menu option.

        Prompts for task ID and deletes the task.
        """
        task_id = self.prompt_task_id()
        success = self.todo_manager.delete_task(task_id)

        if success:
            self.display_success(f"Task deleted successfully (ID: {task_id})")
        else:
            self.display_error(f"Task not found (ID: {task_id})")

    def handle_mark_complete(self) -> None:
        """Handle the 'Mark Task Complete' menu option.

        Prompts for task ID and marks it as complete.
        """
        task_id = self.prompt_task_id()
        success = self.todo_manager.mark_complete(task_id)

        if success:
            self.display_success(f"Task marked as complete (ID: {task_id})")
        else:
            self.display_error(f"Task not found (ID: {task_id})")

    def handle_mark_incomplete(self) -> None:
        """Handle the 'Mark Task Incomplete' menu option.

        Prompts for task ID and marks it as incomplete.
        """
        task_id = self.prompt_task_id()
        success = self.todo_manager.mark_incomplete(task_id)

        if success:
            self.display_success(f"Task marked as incomplete (ID: {task_id})")
        else:
            self.display_error(f"Task not found (ID: {task_id})")
