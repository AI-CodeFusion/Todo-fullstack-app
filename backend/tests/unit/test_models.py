import pytest
from datetime import datetime
from uuid import UUID

from src.models.task import Task, TaskCreate
from src.models.user import User, UserCreate


def test_task_creation():
    """Test creating a Task instance"""
    task_data = {
        "title": "Test Task",
        "description": "This is a test task",
        "is_completed": False,
        "due_date": datetime.now()
    }
    
    task_create = TaskCreate(**task_data)
    assert task_create.title == "Test Task"
    assert task_create.description == "This is a test task"
    assert task_create.is_completed is False


def test_user_creation():
    """Test creating a User instance"""
    user_data = {
        "email": "test@example.com",
        "password": "securepassword123"
    }
    
    user_create = UserCreate(**user_data)
    assert user_create.email == "test@example.com"
    assert user_create.password == "securepassword123"


def test_task_model_attributes():
    """Test Task model attributes"""
    task = Task(
        title="Sample Task",
        description="Sample Description",
        is_completed=False,
        due_date=datetime.now(),
        user_id=UUID(int=1)  # Just for testing purposes
    )
    
    assert task.title == "Sample Task"
    assert task.description == "Sample Description"
    assert task.is_completed is False
    assert isinstance(task.created_at, datetime)
    assert isinstance(task.updated_at, datetime)