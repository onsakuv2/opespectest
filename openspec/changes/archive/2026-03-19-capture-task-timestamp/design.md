# Design: Capture Task Timestamp

## Overview
Add a timestamp field to the task model and ensure it is stored in the database when a task is created. Optionally, display the timestamp in the UI.

## Steps
1. Update task model to include a timestamp field (e.g., `created_at`)
2. Modify task creation logic to set the timestamp to the current time
3. Update database schema to store the timestamp
4. (Optional) Update UI to display the timestamp

## Technology
- Backend: Python 3.10+ with FastAPI
- Database: SQLite with SQLAlchemy ORM
- Frontend: Vanilla HTML/JS/CSS

## Details
- Use `datetime.utcnow()` for timestamp
- Store as ISO 8601 string or native datetime in DB
- Ensure backward compatibility for existing tasks

## Example
```python
from datetime import datetime

class Task(Base):
    __tablename__ = 'tasks'
    id = Column(Integer, primary_key=True)
    description = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
```

## Testing
- Verify timestamp is set on task creation
- Check DB records for correct timestamp
- (Optional) Confirm timestamp is shown in UI
