# Python To-Do List Task Management System

## Project Overview

This project is a Python-based To-Do List Application developed as part of the Computational Problem Solving module.

The application helps users organise and manage their tasks by allowing them to add new tasks, assign priorities, set due dates, update task status, remove tasks, and filter tasks.

The project demonstrates fundamental Python programming concepts, including functions, dictionaries, conditional statements, loops, input validation, error handling, and unit testing.

## Features

- **Add Tasks:** Create new tasks with a name, priority, and due date.
- **Mark Tasks as Completed:** Update the status of existing tasks.
- **Remove Tasks:** Delete tasks from the task list.
- **Display Tasks:** View all tasks or display tasks according to their status.
- **Filter Tasks:** Filter tasks by priority or due date.
- **Input Validation:** Validate task names, priorities, and date formats.
- **Error Handling:** Handle invalid inputs and unexpected errors without unnecessarily terminating the application.
- **Unit Testing:** Test important functions and different input scenarios.

## Technologies Used

- Python
- Python Dictionaries
- Python Functions
- Conditional Statements
- Loops
- Exception Handling
- Python unittest Module

## Project Structure

```text
Python-To-Do-List-Task-Management-System/
│
├── Question1.py
├── Question2.py
├── test_todo.py
└── README.md
```

### File Description

| File | Description |
|---|---|
| `Question1.py` | Contains the basic task management functions, including adding, completing, and displaying tasks. |
| `Question2.py` | Contains the extended To-Do List application with task removal, filtering, validation, and error handling. |
| `test_todo.py` | Contains unit tests to verify the application's functionality and handle different test scenarios. |
| `README.md` | Provides information about the project. |

## How to Run the Project

### 1. Install Python

Make sure Python is installed on your computer.

### 2. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 3. Open the Project Folder

```bash
cd Python-To-Do-List-Task-Management-System
```

### 4. Run the Application

```bash
python Question2.py
```

### 5. Use the Application

Follow the menu displayed in the terminal to manage your tasks.

The application provides the following options:

1. Add Task
2. Mark Task Complete
3. Remove Task
4. Display All Tasks
5. Filter Tasks
6. Exit

## Running the Unit Tests

The project includes unit tests using Python's built-in `unittest` framework.

To run the tests, execute:

```bash
python -m unittest test_todo.py
```

The tests cover:

- Adding valid tasks.
- Handling invalid priorities.
- Marking tasks as completed.
- Handling non-existent tasks.
- Filtering tasks by priority.
- Handling empty task names.
- Validating date formats.
- Removing non-existent tasks.

## Learning Outcomes

Through this project, the following programming concepts were practised:

- Breaking a larger problem into smaller functions.
- Organising and managing data using dictionaries.
- Applying conditional statements and loops.
- Validating user input.
- Handling errors and exceptions.
- Writing and executing unit tests.
- Debugging and improving Python code.

## Limitations

- Tasks are stored in memory using Python dictionaries.
- Task information is not permanently saved when the application closes.
- The application runs through a command-line interface.

## Future Improvements

Possible future improvements include:

- Saving tasks permanently using a database or file storage.
- Adding a graphical user interface.
- Implementing task search functionality.
- Adding reminders for upcoming deadlines.
- Supporting multiple users.

## License

This project is available for educational and learning purposes.
