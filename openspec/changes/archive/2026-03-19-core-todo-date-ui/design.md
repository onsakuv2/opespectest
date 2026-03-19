# Design: Add Date to UI Next to "My Task" Header

## Overview
This design outlines the implementation of a feature to display the current date next to the "My Task" header in the core To-Do list application.

## Components

### Backend
- **FastAPI**:
  - Add a route to serve the current date if needed.
  - Ensure the route returns the date in `YYYY-MM-DD` format.

### Frontend
- **HTML Template**:
  - Update the `index.html` template to include a placeholder for the date.
  - Use a `<span>` element to display the date next to the "My Task" header.
- **CSS**:
  - Style the date to match the application's design.

### Server
- **Uvicorn**:
  - Serve the updated FastAPI application.

### Database
- No changes required.

## Sequence Diagram
```mermaid
graph TD
A[User Opens App] --> B[FastAPI Serves HTML]
B --> C[HTML Displays Date]
```

## Risks
- None identified.

## Testing
- Verify the date is displayed correctly in the UI.
- Ensure the date updates dynamically based on the system date.

## Timeline
- Backend: 1 day.
- Frontend: 1 day.

---