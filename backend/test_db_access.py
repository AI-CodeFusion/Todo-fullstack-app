from uuid import uuid4
from datetime import datetime
from sqlmodel import Session, select
from src.core.database import engine
from src.models.user import User, UserCreate
from src.models.task import Task, TaskCreate
from src.services.users import get_password_hash

def test_database_access():
    print("Testing database access...")
    
    # Create a user
    user_data = UserCreate(email="test@example.com", password="testpassword123")
    hashed_password = get_password_hash(user_data.password)
    
    new_user = User(
        email=user_data.email,
        hashed_password=hashed_password
    )
    
    with Session(engine) as session:
        # Add user to database
        session.add(new_user)
        session.commit()
        session.refresh(new_user)
        
        print(f"Created user with ID: {new_user.id}")
        
        # Create a task for the user
        task_data = TaskCreate(
            title="Test Task",
            description="This is a test task",
            is_completed=False,
            due_date=datetime.now()
        )
        
        new_task = Task(
            title=task_data.title,
            description=task_data.description,
            is_completed=task_data.is_completed,
            due_date=task_data.due_date,
            user_id=new_user.id
        )
        
        session.add(new_task)
        session.commit()
        session.refresh(new_task)
        
        print(f"Created task with ID: {new_task.id}")
        
        # Retrieve the user and their tasks
        statement = select(User).where(User.id == new_user.id)
        user = session.exec(statement).first()
        print(f"Retrieved user: {user.email}")
        
        # Retrieve tasks for the user
        task_statement = select(Task).where(Task.user_id == new_user.id)
        tasks = session.exec(task_statement).all()
        print(f"Found {len(tasks)} task(s) for the user")
        
        for task in tasks:
            print(f"  - Task: {task.title}, Completed: {task.is_completed}")
    
    print("Database access test completed successfully!")

if __name__ == "__main__":
    test_database_access()