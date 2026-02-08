import os
# Set the database URL before importing anything else
os.environ['DATABASE_URL'] = 'sqlite:///./task_api.db'

from src.main import app
import uvicorn

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="debug")