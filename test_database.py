import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from main import Base, Task

# Setup test database
TEST_DATABASE_URL = "sqlite:///./test_todo.db"
engine = create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture(scope="module")
def test_db():
    # Create test database
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)

def test_add_task(test_db):
    task = Task(title="Test Task", description="Test Description")
    test_db.add(task)
    test_db.commit()
    test_db.refresh(task)
    assert task.id is not None

def test_get_tasks(test_db):
    tasks = test_db.query(Task).all()
    assert len(tasks) > 0

def test_delete_task(test_db):
    task = test_db.query(Task).first()
    test_db.delete(task)
    test_db.commit()
    tasks = test_db.query(Task).all()
    assert len(tasks) == 0