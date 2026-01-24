# Quickstart Guide: Secure Task API

## Overview
This guide provides instructions for setting up and running the Secure Task API locally.

## Prerequisites
- Python 3.11+
- pip package manager
- Git
- Neon PostgreSQL account (free tier available)

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd backend
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables
Create a `.env` file in the root directory with the following variables:

```bash
DATABASE_URL=postgresql+asyncpg://username:password@ep-xxx.us-east-1.aws.neon.tech/dbname
SECRET_KEY=your-super-secret-key-here-make-it-long-and-random
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 5. Run Database Migrations
```bash
alembic upgrade head
```

### 6. Start the Development Server
```bash
uvicorn src.main:app --reload
```

The API will be available at `http://localhost:8000`.

## API Usage

### Authentication
1. Register a new user: `POST /api/v1/auth/register`
2. Login to get JWT token: `POST /api/v1/auth/login`
3. Include token in headers for protected endpoints: `Authorization: Bearer <token>`

### Basic Operations
- Create a task: `POST /api/v1/users/{user_id}/tasks`
- Get user's tasks: `GET /api/v1/users/{user_id}/tasks`
- Update a task: `PUT /api/v1/users/{user_id}/tasks/{task_id}`
- Delete a task: `DELETE /api/v1/users/{user_id}/tasks/{task_id}`

## Testing
Run the test suite with:
```bash
pytest
```

## Troubleshooting
- If you get database connection errors, verify your Neon PostgreSQL connection string
- If authentication fails, ensure SECRET_KEY is properly set
- For migration issues, try running `alembic downgrade base` followed by `alembic upgrade head`