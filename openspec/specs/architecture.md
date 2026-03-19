# Technical Specification: Core To-Do List Application

## Overview
This document outlines the technical architecture of the Core To-Do List Application. The application is built using FastAPI for the backend, SQLite for the database, and a simple HTML/JavaScript frontend served directly by FastAPI. The application allows users to manage tasks and displays the current date dynamically.

## Technology Stack
- **Backend:** FastAPI (Python 3.10+)
- **Server:** Uvicorn (ASGI)
- **Database:** SQLite with SQLAlchemy ORM
- **Frontend:** Vanilla HTML, CSS, and JavaScript

## Backend Architecture

### FastAPI Application
The backend is implemented using FastAPI, which provides RESTful APIs for managing tasks and serving the frontend. Key routes include:

- **`POST /api/todos/`**: Creates a new task.
- **`GET /api/todos/`**: Retrieves all tasks.
- **`GET /api/date/`**: Returns the current date in `YYYY-MM-DD` format.
- **`GET /`**: Serves the HTML frontend.

### Database
The application uses SQLite as the database, with SQLAlchemy ORM for database interactions. The `todos` table schema is as follows:

| Column    | Type    | Description             |
|-----------|---------|-------------------------|
| `id`      | Integer | Primary key             |
| `title`   | String  | Task title              |
| `completed` | Boolean | Task completion status |

### Pydantic Models
Pydantic models are used for data validation:
- **`TodoCreate`**: Validates incoming task creation requests.
- **`TodoResponse`**: Formats task data for API responses.

## Frontend Architecture

### HTML Template
The frontend is a single HTML file (`index.html`) served by FastAPI. It includes:
- A header displaying "My Tasks" and the current date.
- An input field and button for adding tasks.
- A dynamically updated task list.

### JavaScript
The frontend uses JavaScript to interact with the backend:
- **`fetchTodos()`**: Fetches and displays tasks from the `/api/todos/` endpoint.
- **`addTodo()`**: Sends new tasks to the backend via the `/api/todos/` endpoint.
- **`fetchDate()`**: Fetches and displays the current date from the `/api/date/` endpoint.
- **`setInterval(fetchDate, 86400000)`**: Ensures the date updates dynamically every 24 hours.

### CSS
The application uses inline CSS for styling. Key styles include:
- Centered layout with a card-like container.
- Styled input field, button, and task list.
- Smaller, distinct styling for the date.

## Deployment
The application is served using Uvicorn. The command to start the server is:
```
uvicorn main:app --reload
```

## Future Enhancements
- Add task editing and deletion functionality.
- Implement user authentication.
- Enhance the UI with a modern framework like React or Vue.js.

---