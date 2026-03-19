## Why

The core To-Do list application is essential for the project as it provides the foundational functionality for task management. This change addresses the need for a robust, user-friendly, and efficient task management system.

## What Changes

- Introduce a core To-Do list application with the following features:
  - Add tasks with a title and optional description.
  - Mark tasks as completed.
  - Delete individual tasks.
  - Clear all tasks from the database and UI with a single button.
  - Persist tasks using SQLite and SQLAlchemy.
  - Serve the application using FastAPI and Uvicorn.

## Capabilities

### New Capabilities
- `core-todo-list`: Provides the ability to manage tasks, including adding, completing, deleting, and clearing tasks.

### Modified Capabilities
- None

## Impact

- Affected code: New FastAPI endpoints for task management.
- Dependencies: SQLAlchemy for ORM, SQLite for database, Uvicorn for ASGI server.
- Systems: Integration with the existing FastAPI backend.