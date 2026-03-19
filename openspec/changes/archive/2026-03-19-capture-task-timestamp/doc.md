# Change Documentation: Capture Task Timestamp

## Summary
This change adds a timestamp to each task when it is created, storing the value in the database and displaying it in the UI.

## Implementation Steps
1. Added `created_at` field to the Task model in main.py using SQLAlchemy's DateTime and defaulting to `datetime.utcnow`.
2. Task creation logic automatically sets the timestamp.
3. Database schema updated by recreating the SQLite database to include the new field.
4. Verified task creation and confirmed timestamp storage via API and database.
5. Updated index.html to show the created_at timestamp for each task in the UI.

## Testing
- Created a task via API and confirmed the timestamp is present in the response and database.
- UI displays the creation timestamp for each task.

## Notes
- No migration tool was used; the database was recreated for schema changes.
- Timestamp is shown in local time format in the UI.

## Related Files
- main.py
- index.html
- todo.db (SQLite)

## Date Completed
March 19, 2026
