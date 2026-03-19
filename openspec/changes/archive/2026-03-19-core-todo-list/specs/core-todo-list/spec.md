## ADDED Requirements

### Requirement: Manage tasks
The system SHALL allow users to manage tasks, including adding, completing, deleting, and clearing tasks.

#### Scenario: Add a task
- **WHEN** the user enters a task title and clicks the "Add" button
- **THEN** the system SHALL save the task to the database and display it in the UI.

#### Scenario: Complete a task
- **WHEN** the user clicks the "Complete" checkbox for a task
- **THEN** the system SHALL mark the task as completed in the database and update the UI.

#### Scenario: Delete a task
- **WHEN** the user clicks the "Delete" button for a task
- **THEN** the system SHALL remove the task from the database and the UI.

#### Scenario: Clear all tasks
- **WHEN** the user clicks the "Clear All" button
- **THEN** the system SHALL delete all tasks from the database and remove them from the UI.