import os
import sys
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Add the backend directory to the path so we can import from src
sys.path.insert(0, '.')

# Import the models to ensure they're registered with SQLModel
from src.models.task import Task
from src.models.user import User

# Now run alembic programmatically
from alembic.config import Config
from alembic import command

# Create Alembic configuration
alembic_cfg = Config("alembic.ini")

# Generate the migration
try:
    command.revision(alembic_cfg, autogenerate=True, message="Initial migration for Task and User models")
    print("Migration generated successfully!")
except Exception as e:
    print(f"Error generating migration: {e}")
    import traceback
    traceback.print_exc()