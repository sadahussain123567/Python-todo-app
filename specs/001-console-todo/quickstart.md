# Quickstart: In-Memory Python Console Todo App

## Getting Started

### Prerequisites
- Python 3.8 or higher
- No external dependencies required

### Running the Application

1. **Clone or navigate to the project directory**
   ```bash
   cd /path/to/project
   ```

2. **Run the application**
   ```bash
   python todo_main.py
   ```

3. **The application will start and display a command prompt**

### Available Commands

Once the application is running, you can use the following commands:

- **`add "todo title"`** - Add a new todo
  Example: `add "Buy groceries"`

- **`view`** - View all todos
  Example: `view`

- **`view <id>`** - View a specific todo by ID
  Example: `view 1`

- **`update <id> "new title"`** - Update a todo's title
  Example: `update 1 "Buy groceries and cook dinner"`

- **`delete <id>`** - Delete a todo by ID
  Example: `delete 1`

- **`complete <id>`** - Mark a todo as complete
  Example: `complete 1`

- **`incomplete <id>`** - Mark a todo as incomplete
  Example: `incomplete 1`

- **`help`** - Show available commands
  Example: `help`

- **`quit` or `exit`** - Exit the application
  Example: `quit`

### Example Session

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

### Troubleshooting

- **Command not recognized**: Check the spelling and format of the command
- **Invalid ID**: Ensure the ID exists in the current list of todos
- **Empty title**: Todo titles cannot be empty
- **Application won't start**: Ensure Python 3.8+ is installed