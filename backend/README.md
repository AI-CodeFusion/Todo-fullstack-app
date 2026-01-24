# Secure Task API

A secure, user-specific RESTful API for managing tasks using FastAPI and SQLModel ORM. The API provides CRUD operations for tasks with JWT-based authentication and authorization to ensure users can only access their own data. Data is stored persistently in Neon Serverless PostgreSQL.

## Features

- Secure JWT-based authentication
- User-specific data isolation
- Full CRUD operations for tasks
- Proper error handling with appropriate HTTP status codes
- Comprehensive API documentation via Swagger UI
- Serverless PostgreSQL with Neon for efficient scaling

## Tech Stack

- Python 3.11+
- FastAPI
- SQLModel
- Neon Serverless PostgreSQL (with asyncpg driver)
- Alembic for migrations
- PyJWT for authentication
- uvicorn for ASGI server

## Setup

1. Clone the repository
2. Navigate to the backend directory:
   ```bash
   cd backend
   ```
3. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Set up environment variables by editing the .env file:
   ```bash
   # Update the DATABASE_URL with your Neon PostgreSQL connection string
   # Update the SECRET_KEY with a strong, random secret
   ```
6. Run database migrations:
   ```bash
   alembic upgrade head
   ```
7. Start the development server:
   ```bash
   uvicorn src.main:app --reload
   ```

## API Endpoints

The API provides the following endpoints:

- `POST /api/v1/users/{user_id}/tasks` - Create a new task
- `GET /api/v1/users/{user_id}/tasks` - Get all tasks for a user
- `GET /api/v1/users/{user_id}/tasks/{task_id}` - Get a specific task
- `PUT /api/v1/users/{user_id}/tasks/{task_id}` - Update a specific task
- `DELETE /api/v1/users/{user_id}/tasks/{task_id}` - Delete a specific task
- `GET /health` - Health check endpoint

Authentication is required for all task-related endpoints using a Bearer token in the Authorization header.

## Environment Variables

- `DATABASE_URL`: Neon PostgreSQL database URL (format: postgresql+asyncpg://username:password@ep-xxx.us-east-1.aws.neon.tech/dbname)
- `SECRET_KEY`: Secret key for JWT signing (use a strong, random string)
- `ALGORITHM`: Algorithm for JWT (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time in minutes (default: 30)

## Neon PostgreSQL Setup

1. Create a Neon account at https://neon.tech/
2. Create a new project
3. Get your connection string from the Neon dashboard
4. Update the DATABASE_URL in your .env file with the connection string

## Running Tests

To run the tests:

```bash
pytest
```

## License

[Specify your license here]