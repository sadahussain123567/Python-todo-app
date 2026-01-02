# Data Model: In-Memory Python Console Todo App

## Todo Entity

### Fields
- **id**: `int` - Unique identifier for the todo (auto-generated, positive integer)
- **title**: `str` - Title/description of the todo (non-empty string)
- **completed**: `bool` - Completion status (True for complete, False for incomplete)
- **created_at**: `datetime` - Timestamp when the todo was created

### Relationships
- No relationships with other entities (standalone entity)

### Validation Rules
- `id`: Must be a positive integer, unique across all todos
- `title`: Must be a non-empty string (length > 0), trimmed of leading/trailing whitespace
- `completed`: Must be a boolean value (True/False)
- `created_at`: Must be a valid datetime object, set at creation time

### State Transitions
- `incomplete` → `complete`: When user marks todo as complete
- `complete` → `incomplete`: When user marks todo as incomplete

## In-Memory Storage Model

### Storage Structure
- **todos**: `dict[int, Todo]` - Dictionary mapping todo IDs to Todo objects
- **next_id**: `int` - Next available ID for new todos (auto-incrementing)

### Operations
- **Create**: Add new Todo to the todos dictionary with auto-generated ID
- **Read**: Retrieve Todo by ID from the todos dictionary
- **Update**: Modify existing Todo in the todos dictionary
- **Delete**: Remove Todo from the todos dictionary by ID

### Constraints
- IDs must be unique and sequential
- No duplicate IDs allowed
- Deletion does not reclaim IDs (next_id continues to increment)