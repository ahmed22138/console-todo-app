"""Task domain model for the Todo App."""

from dataclasses import dataclass


@dataclass
class Task:
    """Represents a todo task with unique ID, title, description, and completion status.

    Attributes:
        id: Unique numeric identifier (auto-generated, sequential, never reused)
        title: Short summary of the task (required, non-empty)
        description: Detailed description of what needs to be done (required, non-empty)
        is_complete: Completion status (True = complete, False = incomplete, default: False)
    """

    id: int
    title: str
    description: str
    is_complete: bool = False

    def __str__(self) -> str:
        """Human-readable string representation for console display.

        Returns:
            Formatted string showing task ID, title, status, and description
        """
        status = "Complete" if self.is_complete else "Incomplete"
        return f"[{self.id}] {self.title} ({status})\n    {self.description}"
