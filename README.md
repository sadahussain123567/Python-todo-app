# In-Memory Python Console Todo App

A simple command-line todo application built with Python that stores all tasks in memory. This application supports all basic todo operations: add, view, update, delete, and mark complete/incomplete.

## Features

- **Add todos**: Create new todo items with descriptions
- **View todos**: Display all todos with their completion status
- **Update todos**: Modify existing todo descriptions
- **Delete todos**: Remove todos from the list
- **Mark complete/incomplete**: Track completion status of todos
- **In-memory storage**: Todos persist only during the application session
- **Command-line interface**: Simple and intuitive CLI commands

## Prerequisites

- Python 3.8 or higher

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd <repository-name>
```

2. No additional dependencies required - the application uses only Python standard library.

## Usage

Run the application:
```bash
python todo_main.py
```

Once running, you can use the following commands:

- `add "todo title"` - Add a new todo
  Example: `add "Buy groceries"`

- `view` - View all todos
  Example: `view`

- `view <id>` - View a specific todo by ID
  Example: `view 1`

- `update <id> "new title"` - Update a todo's title
  Example: `update 1 "Buy groceries and cook dinner"`

- `delete <id>` - Delete a todo by ID
  Example: `delete 1`

- `complete <id>` - Mark a todo as complete
  Example: `complete 1`

- `incomplete <id>` - Mark a todo as incomplete
  Example: `incomplete 1`

- `help` - Show available commands
  Example: `help`

- `quit` or `exit` - Exit the application
  Example: `quit`

## Example Session

```
Todo App> add "Learn Python"
Added todo #1: Learn Python (incomplete)

Todo App> add "Build a todo app"
Added todo #2: Build a todo app (incomplete)

Todo App> view
Todos:
1. [ ] Learn Python
2. [ ] Build a todo app

Todo App> complete 1
Todo #1 marked as complete

Todo App> view
Todos:
1. [x] Learn Python
2. [ ] Build a todo app

Todo App> quit
Goodbye!
```

## Architecture

The application follows a clean architecture pattern with separation of concerns:

- **Models**: `src/todo_app/models/` - Contains the Todo domain model
- **Storage**: `src/todo_app/storage/` - In-memory storage implementation
- **Commands**: `src/todo_app/commands/` - Command handlers
- **CLI**: `src/todo_app/cli/` - Command-line interface

## Project Structure

```
.
├── src/
│   └── todo_app/
│       ├── __init__.py
│       ├── models/
│       │   ├── __init__.py
│       │   └── todo.py
│       ├── storage/
│       │   ├── __init__.py
│       │   └── in_memory_store.py
│       ├── commands/
│       │   ├── __init__.py
│       │   └── handlers.py
│       └── cli/
│           ├── __init__.py
│           └── main.py
├── tests/
├── specs/
├── todo_main.py          # Application entry point
├── test_todo_app.py      # Test script
├── test_quickstart_example.py
├── test_edge_cases.py
└── README.md
```

## Testing

The project includes test scripts to verify functionality:
- `test_todo_app.py`: Basic functionality tests
- `test_quickstart_example.py`: Validates the quickstart example
- `test_edge_cases.py`: Tests error handling and edge cases

Run tests with:
```bash
python test_todo_app.py
python test_quickstart_example.py
python test_edge_cases.py
```

## Notes

- Todos are stored in memory only and are lost when the application exits
- IDs are auto-generated as positive integers starting from 1
- IDs are never reused after deletion
- All operations are synchronous
- The application provides clear error messages for invalid inputs