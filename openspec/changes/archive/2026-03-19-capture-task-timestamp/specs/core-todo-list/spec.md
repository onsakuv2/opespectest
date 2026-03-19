# core-todo-list Specification (Delta)

## Purpose
Add timestamp tracking for task creation.

## Requirements
### Requirement: Capture task creation timestamp
The system SHALL record the timestamp when a task is entered and store it in the database along with the task.

#### Scenario: Add a task with timestamp
- **WHEN** the user enters a task title and clicks the "Add" button
- **THEN** the system SHALL save the task and its creation timestamp to the database and display both in the UI.

---
This delta spec is intended to be merged into the main core-todo-list spec.
