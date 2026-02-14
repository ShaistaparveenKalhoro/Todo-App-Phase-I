# Data Model - Todo App

## Task Entity

### Attributes
- **id** (String/UUID): Unique identifier for the task
  - Format: UUID4 string
  - Required: Yes
  - Unique: Yes
- **title** (String): Task title
  - Required: Yes
  - Min length: 1 character
  - Max length: 255 characters (recommended)
- **description** (String): Detailed task description
  - Required: No
  - Default: Empty string
  - Max length: 1000 characters (recommended)
- **completed** (Boolean): Completion status
  - Required: Yes
  - Default: False

### Validation Rules
- Title must not be empty or None
- ID must be a valid UUID format
- ID must be unique within the system
- Completed field must be boolean

### State Transitions
- **Incomplete → Complete**: When user marks task as complete
- **Complete → Incomplete**: When user marks task as incomplete

## Task List Entity

### Attributes
- **tasks** (Dictionary): Collection of all tasks indexed by ID
  - Key: Task ID (UUID string)
  - Value: Task object
- **created_at** (DateTime): Timestamp when task list was created
  - Default: Current timestamp

### Operations
- Add task to collection
- Retrieve task by ID
- Update task by ID
- Delete task by ID
- List all tasks
- Toggle task completion status