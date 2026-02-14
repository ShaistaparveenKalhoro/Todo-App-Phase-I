"""
Todo App - CLI-based Todo application with in-memory storage
"""
import argparse
import uuid
from datetime import datetime
from typing import Optional, Dict, List


class Task:
    """
    Represents a single task in the todo list with a unique ID, title, description, and completion status.
    """
    def __init__(self, title: str, description: str = "", completed: bool = False):
        """
        Initialize a new Task.

        Args:
            title (str): Task title (required)
            description (str): Detailed task description (optional, defaults to empty string)
            completed (bool): Completion status (defaults to False)
        """
        if not title or not title.strip():
            raise ValueError("Title must not be empty or None")

        self.id: str = str(uuid.uuid4())  # Unique identifier for the task (UUID string)
        self.title: str = title  # Task title (required)
        self.description: str = description if description is not None else ""  # Detailed task description (optional, defaults to empty string)
        self.completed: bool = completed  # Completion status (defaults to False)


class TaskList:
    """
    Collection of all tasks currently in the system (stored in memory).
    """
    def __init__(self):
        """
        Initialize an empty TaskList.
        """
        self.tasks: Dict[str, Task] = {}  # Collection of all tasks indexed by ID (Key: Task ID (UUID string), Value: Task object)
        self.created_at: datetime = datetime.now()  # Timestamp when task list was created (default: current timestamp)

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task to the collection.

        Args:
            title (str): Task title
            description (str): Task description (optional)

        Returns:
            Task: The newly created task
        """
        # Create new task
        task = Task(title=title, description=description)
        # Store in dictionary using the task's ID
        self.tasks[task.id] = task
        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the collection.

        Returns:
            List[Task]: List of all tasks
        """
        return list(self.tasks.values())

    def get_task_by_id(self, task_id: str) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id (str): The ID of the task to retrieve

        Returns:
            Optional[Task]: The task if found, None otherwise
        """
        return self.tasks.get(task_id)

    def update_task(self, task_id: str, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update title or description of an existing task.

        Args:
            task_id (str): The ID of the task to update
            title (str, optional): New title if provided
            description (str, optional): New description if provided

        Returns:
            bool: True if task was updated, False if task was not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        if title is not None:
            if not title or not title.strip():
                raise ValueError("Title must not be empty or None")
            task.title = title

        if description is not None:
            task.description = description

        return True

    def delete_task(self, task_id: str) -> bool:
        """
        Remove a task from the collection.

        Args:
            task_id (str): The ID of the task to delete

        Returns:
            bool: True if task was deleted, False if task was not found
        """
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False

    def toggle_status(self, task_id: str) -> bool:
        """
        Toggle completion status of a task.

        Args:
            task_id (str): The ID of the task to toggle

        Returns:
            bool: True if task status was toggled, False if task was not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        task.completed = not task.completed
        return True


def is_valid_uuid(val):
    """
    Check if the provided string is a valid UUID.

    Args:
        val (str): String to validate

    Returns:
        bool: True if valid UUID, False otherwise
    """
    try:
        uuid.UUID(str(val))
        return True
    except ValueError:
        return False


def main():
    """
    Main function to handle CLI commands.
    """
    # Set up basic CLI argument parsing with argparse (T008)
    parser = argparse.ArgumentParser(description='CLI-based Todo Application')
    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Add-task command
    add_parser = subparsers.add_parser('add-task', help='Add a new task')
    add_parser.add_argument('--title', required=True, help='Task title')
    add_parser.add_argument('--description', required=False, help='Task description')

    # View-tasks command
    view_parser = subparsers.add_parser('view-tasks', help='View all tasks')

    # Update-task command
    update_parser = subparsers.add_parser('update-task', help='Update a task')
    update_parser.add_argument('--id', required=True, help='Task ID to update')
    update_parser.add_argument('--title', required=False, help='New task title')
    update_parser.add_argument('--description', required=False, help='New task description')

    # Delete-task command
    delete_parser = subparsers.add_parser('delete-task', help='Delete a task')
    delete_parser.add_argument('--id', required=True, help='Task ID to delete')

    # Toggle-status command
    toggle_parser = subparsers.add_parser('toggle-status', help='Toggle task status')
    toggle_parser.add_argument('--id', required=True, help='Task ID to toggle')

    # Parse the arguments
    args = parser.parse_args()

    # Create a task list instance
    task_list = TaskList()

    # Define all required CLI commands (add-task, view-tasks, update-task, delete-task, toggle-status) (T009)
    if args.command == 'add-task':
        try:
            # Add validation for required title parameter in add-task command (T012)
            # Generate unique UUID for each new task (T013)
            # Set default status to incomplete for new tasks (T014)
            task = task_list.add_task(args.title, args.description or "")
            # Display success message with task ID after adding task (T015)
            print(f"Task added successfully with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")
    elif args.command == 'view-tasks':
        # Format output as a table showing ID, Title, and Status columns (T018)
        tasks = task_list.get_all_tasks()
        if not tasks:
            # Handle case when no tasks exist with appropriate message (T019)
            print("No tasks found")
        else:
            # Print header
            print(f"{'ID':<38} | {'Title':<20} | Status")
            print("-" * 70)
            # Print each task
            for task in tasks:
                status = "Complete" if task.completed else "Incomplete"
                print(f"{task.id:<38} | {task.title[:20]:<20} | {status}")
    elif args.command == 'update-task':
        # Add validation to ensure task ID exists before updating (T026)
        # Allow partial updates (title only, description only, or both) (T027)
        try:
            # Validate task ID format (UUID validation) (T034)
            if not is_valid_uuid(args.id):
                print("Error: Invalid task ID format")
            else:
                updated = task_list.update_task(args.id, args.title, args.description)
                if updated:
                    print("Task updated successfully")
                else:
                    print(f"Error: Task with ID {args.id} not found")
        except ValueError as e:
            print(f"Error: {e}")
    elif args.command == 'delete-task':
        # Add validation to ensure task ID exists before deleting (T030)
        # Validate task ID format (UUID validation) (T034)
        if not is_valid_uuid(args.id):
            print("Error: Invalid task ID format")
        else:
            deleted = task_list.delete_task(args.id)
            if deleted:
                # Display success message after successful deletion (T031)
                print("Task deleted successfully")
            else:
                # Display error message when attempting to delete non-existent task (T032)
                print(f"Error: Task with ID {args.id} not found")
    elif args.command == 'toggle-status':
        # Add validation to ensure task ID exists before toggling (T022)
        # Validate task ID format (UUID validation) (T034)
        if not is_valid_uuid(args.id):
            print("Error: Invalid task ID format")
        else:
            toggled = task_list.toggle_status(args.id)
            if toggled:
                # Display success message with new status after toggling (T023)
                task = task_list.get_task_by_id(args.id)
                status = "Complete" if task.completed else "Incomplete"
                print(f"Task status updated to: {status}")
            else:
                print(f"Error: Task with ID {args.id} not found")
    else:
        # Implement help text and documentation for all CLI commands (T037)
        parser.print_help()


if __name__ == "__main__":
    main()
