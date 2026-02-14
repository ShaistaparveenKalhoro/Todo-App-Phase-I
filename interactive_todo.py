"""
Interactive Todo App - CLI-based Todo application with in-memory storage and interactive menu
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


def display_menu():
    """Display the interactive menu options."""
    print("\n" + "="*50)
    print("           TODO APP - INTERACTIVE MODE")
    print("="*50)
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Toggle Task Status")
    print("6. Exit")
    print("="*50)


def add_task_interactive(task_list: TaskList):
    """Interactive function to add a task."""
    print("\n--- ADD TASK ---")
    try:
        title = input("Enter task title: ").strip()
        if not title:
            print("Error: Title cannot be empty!")
            return

        description = input("Enter task description (optional, press Enter to skip): ").strip()

        task = task_list.add_task(title, description)
        print(f"\n✓ Task added successfully!")
        print(f"  ID: {task.id}")
        print(f"  Title: {task.title}")
        print(f"  Description: {task.description}")
        print(f"  Status: {'Complete' if task.completed else 'Incomplete'}")
    except ValueError as e:
        print(f"\n✗ Error: {e}")


def view_tasks_interactive(task_list: TaskList):
    """Interactive function to view all tasks."""
    print("\n--- VIEW ALL TASKS ---")
    tasks = task_list.get_all_tasks()

    if not tasks:
        print("\nNo tasks found!")
        return

    print(f"\n{'ID':<38} | {'Title':<20} | Status")
    print("-" * 70)
    for task in tasks:
        status = "Complete" if task.completed else "Incomplete"
        print(f"{task.id:<38} | {task.title[:20]:<20} | {status}")

    print(f"\nTotal tasks: {len(tasks)}")


def update_task_interactive(task_list: TaskList):
    """Interactive function to update a task."""
    print("\n--- UPDATE TASK ---")
    task_id = input("Enter task ID to update: ").strip()

    if not is_valid_uuid(task_id):
        print("Error: Invalid task ID format!")
        return

    task = task_list.get_task_by_id(task_id)
    if not task:
        print(f"Error: Task with ID {task_id} not found!")
        return

    print(f"Current task: {task.title}")
    print(f"Current description: {task.description}")

    new_title = input("Enter new title (press Enter to keep current): ").strip()
    new_description = input("Enter new description (press Enter to keep current): ").strip()

    try:
        # Prepare update parameters
        title_update = new_title if new_title else None
        desc_update = new_description if new_description else None

        # Only update if there's something to update
        if title_update or desc_update:
            success = task_list.update_task(task_id, title_update, desc_update)
            if success:
                print("✓ Task updated successfully!")

                # Show updated task
                updated_task = task_list.get_task_by_id(task_id)
                print(f"  New Title: {updated_task.title}")
                print(f"  New Description: {updated_task.description}")
            else:
                print(f"Error: Failed to update task with ID {task_id}")
        else:
            print("No changes made.")
    except ValueError as e:
        print(f"Error: {e}")


def delete_task_interactive(task_list: TaskList):
    """Interactive function to delete a task."""
    print("\n--- DELETE TASK ---")
    task_id = input("Enter task ID to delete: ").strip()

    if not is_valid_uuid(task_id):
        print("Error: Invalid task ID format!")
        return

    # Show the task before deletion
    task = task_list.get_task_by_id(task_id)
    if not task:
        print(f"Error: Task with ID {task_id} not found!")
        return

    print(f"Task to delete: {task.title}")
    confirm = input(f"Are you sure you want to delete this task? (y/N): ").lower().strip()

    if confirm in ['y', 'yes']:
        success = task_list.delete_task(task_id)
        if success:
            print("✓ Task deleted successfully!")
        else:
            print(f"Error: Failed to delete task with ID {task_id}")
    else:
        print("Deletion cancelled.")


def toggle_status_interactive(task_list: TaskList):
    """Interactive function to toggle task status."""
    print("\n--- TOGGLE TASK STATUS ---")
    task_id = input("Enter task ID to toggle: ").strip()

    if not is_valid_uuid(task_id):
        print("Error: Invalid task ID format!")
        return

    task = task_list.get_task_by_id(task_id)
    if not task:
        print(f"Error: Task with ID {task_id} not found!")
        return

    current_status = "Complete" if task.completed else "Incomplete"
    new_status = "Incomplete" if task.completed else "Complete"

    print(f"Task: {task.title}")
    print(f"Current status: {current_status}")

    success = task_list.toggle_status(task_id)
    if success:
        print(f"✓ Task status updated to: {new_status}")
    else:
        print(f"Error: Failed to toggle status for task with ID {task_id}")


def interactive_main():
    """Main interactive loop."""
    print("Welcome to the Interactive Todo App!")
    print("All data will be stored in memory and will be lost when you exit.")

    task_list = TaskList()

    while True:
        display_menu()
        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == '1':
            add_task_interactive(task_list)
        elif choice == '2':
            view_tasks_interactive(task_list)
        elif choice == '3':
            update_task_interactive(task_list)
        elif choice == '4':
            delete_task_interactive(task_list)
        elif choice == '5':
            toggle_status_interactive(task_list)
        elif choice == '6':
            print("\nThank you for using the Todo App! Goodbye! 👋")
            break
        else:
            print("\n❌ Invalid choice! Please enter a number between 1-6.")

        # Pause before showing menu again
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    interactive_main()