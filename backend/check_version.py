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

# Check the current version
try:
    command.current(alembic_cfg)
    print("\nAlembic current version checked successfully!")
except Exception as e:
    print(f"Error checking current version: {e}")
    import traceback
    traceback.print_exc()