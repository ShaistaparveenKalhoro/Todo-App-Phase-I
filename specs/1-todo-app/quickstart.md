# Quickstart Guide - Todo App

## Prerequisites
- Python 3.13 or higher

## Installation
No installation required - the application runs directly from the Python source file.

## Running the Application

### Show Help
```bash
python main.py --help
```

### Add a New Task
```bash
python main.py add-task --title "Buy groceries" --description "Milk, bread, eggs, cheese"
```

### View All Tasks
```bash
python main.py view-tasks
```

### Update a Task
```bash
python main.py update-task --id <task-id> --title "Updated task title" --description "Updated description"
# Or update just the title:
python main.py update-task --id <task-id> --title "New title"
# Or update just the description:
python main.py update-task --id <task-id> --description "New description"
```

### Toggle Task Status
```bash
python main.py toggle-status --id <task-id>
```

### Delete a Task
```bash
python main.py delete-task --id <task-id>
```

## Example Session
```bash
# Add a few tasks
python main.py add-task --title "Learn Python" --description "Complete Python tutorial"
python main.py add-task --title "Buy groceries"
python main.py add-task --title "Exercise" --description "30 minutes of cardio"

# View all tasks
python main.py view-tasks

# Mark a task as complete
python main.py toggle-status --id <some-task-id>

# Update a task
python main.py update-task --id <some-task-id> --title "Master Python"

# Delete a task
python main.py delete-task --id <some-task-id>

# View tasks again to see changes
python main.py view-tasks
```

## Expected Output Format

### View Tasks Output
```
ID                              | Title              | Status
--------------------------------|--------------------|----------
550e8400-e29b-41d4-a716-446655440000 | Learn Python      | Incomplete
550e8400-e29b-41d4-a716-446655440001 | Buy groceries     | Complete
550e8400-e29b-41d4-a716-446655440002 | Exercise          | Incomplete
```

### Success Messages
- Add task: "Task added successfully with ID: <uuid>"
- Update task: "Task updated successfully"
- Delete task: "Task deleted successfully"
- Toggle status: "Task status updated to: <complete/incomplete>"

### Error Messages
- "Error: Task with ID <id> not found"
- "Error: Invalid task ID format"
- "Error: Title is required"