# Task Management System

## System Overview

The system manages personal or project tasks using a command-line interface. Users can create, update, search, delete, and view tasks stored permanently in a SQLite database.

---

## Inputs

What information enters the system?

- Task title
- Description
- Project name
- Priority
- Status
- Due date

---

## Processing

What happens to the information?

1. User selects an option from the menu.
2. The application validates the input.
3. Database operations are executed.
4. Results are displayed to the user.

---

## Outputs

What information leaves the system?

- Task lists
- Search results
- Status statistics
- Overdue task reports
- Success or error messages

---

## Components

### Component 1

Purpose:

User Interface responsible for menu navigation and user interaction.

### Component 2

Purpose:

Task model representing task objects and formatting output.

### Component 3

Purpose:

Database layer responsible for storing, retrieving, updating, and deleting task records.

---

## Database Design

### Tables

#### tasks

| Column | Type | Purpose |
|----------|----------|----------|
| id | INTEGER | Unique identifier |
| title | TEXT | Task title |
| description | TEXT | Task description |
| project | TEXT | Associated project |
| priority | TEXT | Task priority |
| status | TEXT | Task status |
| due_date | TEXT | Due date |
| created_date | TEXT | Date created |

---

## Program Flow

User

↓

Menu Selection

↓

Input Validation

↓

SQLite Database

↓

Results Displayed

↓

User

---

## Failure Scenarios

What could go wrong?

- Invalid menu selection
- Missing required task title
- Invalid task ID
- Database errors

---

## Future Improvements

- GUI interface
- Multiple user accounts
- Task reminders
- Sorting and filtering options