# CLI Contract - Todo App

## Command Structure

All commands follow the pattern:
```
python main.py <command> [options]
```

## Commands

### 1. add-task
**Purpose**: Add a new task to the system

**Syntax**:
```
python main.py add-task --title <title> [--description <description>]
```

**Parameters**:
- `--title` (required): Task title (string, min 1 char)
- `--description` (optional): Task description (string)

**Response**:
- Success: "Task added successfully with ID: <uuid>"
- Error: "Error: <error message>"

**Validation**:
- Title must not be empty
- Title must be less than 255 characters (recommended)

### 2. view-tasks
**Purpose**: Display all tasks in the system

**Syntax**:
```
python main.py view-tasks
```

**Parameters**: None

**Response**:
- Success: Formatted table showing ID, Title, Status for all tasks
- If no tasks: "No tasks found"

### 3. update-task
**Purpose**: Update title or description of an existing task

**Syntax**:
```
python main.py update-task --id <id> [--title <title>] [--description <description>]
```

**Parameters**:
- `--id` (required): Task ID (valid UUID)
- `--title` (optional): New title (string, min 1 char if provided)
- `--description` (optional): New description (string)

**Response**:
- Success: "Task updated successfully"
- Error: "Error: <error message>" (e.g., task not found)

**Validation**:
- Task ID must exist in system
- If title is provided, it must not be empty
- Task ID must be a valid UUID

### 4. delete-task
**Purpose**: Remove a task from the system

**Syntax**:
```
python main.py delete-task --id <id>
```

**Parameters**:
- `--id` (required): Task ID (valid UUID)

**Response**:
- Success: "Task deleted successfully"
- Error: "Error: <error message>" (e.g., task not found)

**Validation**:
- Task ID must exist in system
- Task ID must be a valid UUID

### 5. toggle-status
**Purpose**: Toggle completion status of a task

**Syntax**:
```
python main.py toggle-status --id <id>
```

**Parameters**:
- `--id` (required): Task ID (valid UUID)

**Response**:
- Success: "Task status updated to: <complete/incomplete>"
- Error: "Error: <error message>" (e.g., task not found)

**Validation**:
- Task ID must exist in system
- Task ID must be a valid UUID

## Error Handling

### Common Error Responses
- Invalid UUID: "Error: Invalid task ID format"
- Task not found: "Error: Task with ID <id> not found"
- Missing required field: "Error: <field> is required"
- Validation failure: "Error: <validation message>"

### Exit Codes
- 0: Success
- 1: General error
- 2: Invalid arguments