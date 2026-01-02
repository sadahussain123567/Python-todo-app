# Command Contracts: In-Memory Python Console Todo App

## Command Interface Specification

This document specifies the command interface for the Python Console Todo Application. All commands follow a consistent format and return predictable responses.

## Command Format

```
command [arguments...]
```

## Available Commands

### 1. Add Todo
- **Command**: `add "title"`
- **Arguments**:
  - `title`: String (required) - The title of the new todo
- **Success Response**: `Added todo #{id}: {title} (incomplete)`
- **Error Responses**:
  - `Error: Todo title cannot be empty`
  - `Error: Invalid command format`

### 2. View Todos
- **Command**: `view`
- **Arguments**: None
- **Success Response**:
  ```
  Todos:
  {id}. [{status}] {title}
  {id}. [{status}] {title}
  ...
  ```
  Where status is `[ ]` for incomplete and `[x]` for complete

### 3. View Specific Todo
- **Command**: `view {id}`
- **Arguments**:
  - `id`: Integer (required) - The ID of the todo to view
- **Success Response**: `{id}. [{status}] {title}`
- **Error Responses**:
  - `Error: Todo with ID {id} not found`
  - `Error: Invalid ID format`

### 4. Update Todo
- **Command**: `update {id} "new_title"`
- **Arguments**:
  - `id`: Integer (required) - The ID of the todo to update
  - `new_title`: String (required) - The new title for the todo
- **Success Response**: `Todo #{id} updated: {new_title}`
- **Error Responses**:
  - `Error: Todo with ID {id} not found`
  - `Error: Todo title cannot be empty`
  - `Error: Invalid ID format`

### 5. Delete Todo
- **Command**: `delete {id}`
- **Arguments**:
  - `id`: Integer (required) - The ID of the todo to delete
- **Success Response**: `Todo #{id} deleted`
- **Error Responses**:
  - `Error: Todo with ID {id} not found`
  - `Error: Invalid ID format`

### 6. Mark Complete
- **Command**: `complete {id}`
- **Arguments**:
  - `id`: Integer (required) - The ID of the todo to mark as complete
- **Success Response**: `Todo #{id} marked as complete`
- **Error Responses**:
  - `Error: Todo with ID {id} not found`
  - `Error: Invalid ID format`

### 7. Mark Incomplete
- **Command**: `incomplete {id}`
- **Arguments**:
  - `id`: Integer (required) - The ID of the todo to mark as incomplete
- **Success Response**: `Todo #{id} marked as incomplete`
- **Error Responses**:
  - `Error: Todo with ID {id} not found`
  - `Error: Invalid ID format`

### 8. Help
- **Command**: `help`
- **Arguments**: None
- **Success Response**: Display help text with all available commands

### 9. Exit
- **Command**: `quit` or `exit`
- **Arguments**: None
- **Success Response**: Application termination message

## Error Handling Contract

All error messages follow the format:
```
Error: {descriptive message}
```

## State Management Contract

- Todos are stored in memory only and are lost when the application exits
- IDs are auto-generated as positive integers starting from 1
- IDs are never reused after deletion
- All operations are synchronous