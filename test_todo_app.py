"""
Test script to validate all functionality of the Todo app
"""
import sys
from io import StringIO
from main import Task, TaskList, is_valid_uuid


def test_task_creation():
    """Test that Task can be created properly"""
    print("Testing Task creation...")

    # Test creating a task with title and description
    task = Task("Test task", "Test description")
    assert task.title == "Test task"
    assert task.description == "Test description"
    assert task.completed == False
    assert is_valid_uuid(task.id) == True
    print("[PASS] Task creation works")

    # Test creating a task with only title
    task2 = Task("Another task")
    assert task2.title == "Another task"
    assert task2.description == ""
    assert task2.completed == False
    print("[PASS] Task creation with default values works")

    # Test validation for empty title
    try:
        Task("")
        assert False, "Should have raised ValueError for empty title"
    except ValueError:
        print("[PASS] Title validation works")


def test_task_list_operations():
    """Test TaskList operations"""
    print("\nTesting TaskList operations...")

    task_list = TaskList()

    # Test adding a task
    task = task_list.add_task("First task", "First description")
    assert len(task_list.tasks) == 1
    assert task.id in task_list.tasks
    print("[PASS] Add task works")

    # Test getting all tasks
    tasks = task_list.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0].title == "First task"
    print("[PASS] Get all tasks works")

    # Test getting task by ID
    retrieved_task = task_list.get_task_by_id(task.id)
    assert retrieved_task is not None
    assert retrieved_task.title == "First task"
    print("[PASS] Get task by ID works")

    # Test updating task
    success = task_list.update_task(task.id, title="Updated title")
    assert success == True
    updated_task = task_list.get_task_by_id(task.id)
    assert updated_task.title == "Updated title"
    print("[PASS] Update task works")

    # Test toggling status
    initial_status = updated_task.completed
    success = task_list.toggle_status(task.id)
    assert success == True
    toggled_task = task_list.get_task_by_id(task.id)
    assert toggled_task.completed != initial_status
    print("[PASS] Toggle status works")

    # Test deleting task
    success = task_list.delete_task(task.id)
    assert success == True
    assert len(task_list.tasks) == 0
    print("[PASS] Delete task works")


def test_edge_cases():
    """Test edge cases and error handling"""
    print("\nTesting edge cases...")

    task_list = TaskList()

    # Test updating non-existent task
    success = task_list.update_task("invalid-id", title="New title")
    assert success == False
    print("[PASS] Update non-existent task handled correctly")

    # Test deleting non-existent task
    success = task_list.delete_task("invalid-id")
    assert success == False
    print("[PASS] Delete non-existent task handled correctly")

    # Test toggling status of non-existent task
    success = task_list.toggle_status("invalid-id")
    assert success == False
    print("[PASS] Toggle status of non-existent task handled correctly")

    # Test retrieving non-existent task
    task = task_list.get_task_by_id("invalid-id")
    assert task is None
    print("[PASS] Retrieving non-existent task handled correctly")


if __name__ == "__main__":
    print("Running Todo App tests...\n")

    test_task_creation()
    test_task_list_operations()
    test_edge_cases()

    print("\n[SUCCESS] All tests passed! The Todo app is working correctly.")