from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import HTMLResponse
from sqlalchemy import create_engine, Column, Integer, String, Boolean, DateTime
from datetime import datetime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles
import os
from fastapi.logger import logger

# Initialize FastAPI app
app = FastAPI()

# Database setup
DATABASE_URL = "sqlite:///./todo.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# SQLAlchemy models for task management
class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String, nullable=True)
    completed = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

# Create database tables
Base.metadata.create_all(bind=engine)

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Pydantic model for task input
class TaskCreate(BaseModel):
    title: str
    description: str | None = None

# Mount static files directory
app.mount("/static", StaticFiles(directory="."), name="static")

# Root endpoint
@app.get("/", response_class=HTMLResponse)
async def read_root():
    with open(os.path.join(os.getcwd(), "index.html"), "r", encoding="utf-8") as file:
        return file.read()

# Endpoint to get all tasks
@app.get("/tasks")
def get_tasks(db: Session = Depends(get_db)):
    tasks = db.query(Task).all()
    return tasks

# Endpoint to add a task
@app.post("/tasks")
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    db_task = Task(title=task.title, description=task.description)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

# Endpoint to delete a task
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    db.delete(task)
    db.commit()
    return {"message": "Task deleted"}

# Endpoint to clear all tasks
@app.delete("/tasks/clear")
def clear_tasks(db: Session = Depends(get_db)):
    deleted_count = db.query(Task).delete()
    db.commit()
    logger.info(f"Deleted {deleted_count} tasks.")
    return {"message": "All tasks cleared", "deleted_count": deleted_count}

# Alembic migration setup (if needed)
# Ensure Alembic is installed and initialized in the project
# Example commands to initialize Alembic:
# alembic init alembic
# alembic revision --autogenerate -m "Initial migration"
# alembic upgrade head