import os
from dotenv import load_dotenv
from alembic.config import Config
from alembic import command

# Load environment variables
load_dotenv()

# Set online migration mode
os.environ['ONLINE_MIGRATION'] = 'true'

# Create Alembic configuration
alembic_cfg = Config("alembic.ini")

# Run the migration
try:
    command.upgrade(alembic_cfg, "head")
    print("Migration completed successfully!")
except Exception as e:
    print(f"Error running migration: {e}")
    import traceback
    traceback.print_exc()