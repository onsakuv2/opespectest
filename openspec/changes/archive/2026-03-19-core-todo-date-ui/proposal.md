# Proposal: Add Date to UI Next to "My Task" Header

## Background
The core To-Do list application currently displays a "My Task" header in the UI. To enhance user experience and provide context, we propose adding the current date next to the "My Task" header. This feature aligns with the application's goal of being user-friendly and informative.

## Goals
- Display the current date in the format `YYYY-MM-DD` next to the "My Task" header.
- Ensure the date updates dynamically based on the system date.

## Non-Goals
- Implementing time display.
- Adding user-configurable date formats.

## Motivation
Users often need to associate tasks with specific dates. Displaying the current date prominently in the UI improves usability and context awareness.

## Technical Details
- **Backend:** Use FastAPI to serve the date dynamically if needed.
- **Frontend:** Update the HTML template to include a placeholder for the date.
- **Database:** No database changes are required.
- **Server:** Uvicorn will serve the updated FastAPI application.

## Alternatives Considered
- Hardcoding the date in the HTML template: Rejected as it does not update dynamically.
- Using JavaScript to fetch the date from the backend: Rejected for simplicity; the date can be rendered directly in the template.

## Risks
- None identified.

## Success Metrics
- The date is displayed correctly and updates dynamically.
- No performance degradation is observed.

## Dependencies
- FastAPI, Uvicorn, SQLite, Vanilla HTML/JS/CSS.

## Timeline
- Estimated completion: 2 days.

---