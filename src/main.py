"""Main entry point for the Todo App."""

from services.todo_manager import TodoManager
from cli.menu import MenuCLI


def main() -> None:
    """Run the Todo application main loop.

    Initializes the TodoManager and MenuCLI, then runs an infinite loop
    displaying the menu and handling user choices until the user exits.
    """
    # Initialize services
    todo_manager = TodoManager()
    menu_cli = MenuCLI(todo_manager)

    # Main application loop
    while True:
        menu_cli.display_menu()
        choice = menu_cli.get_menu_choice()

        if choice == 1:
            menu_cli.handle_add_task()
        elif choice == 2:
            menu_cli.handle_view_tasks()
        elif choice == 3:
            menu_cli.handle_update_task()
        elif choice == 4:
            menu_cli.handle_delete_task()
        elif choice == 5:
            menu_cli.handle_mark_complete()
        elif choice == 6:
            menu_cli.handle_mark_incomplete()
        elif choice == 7:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
