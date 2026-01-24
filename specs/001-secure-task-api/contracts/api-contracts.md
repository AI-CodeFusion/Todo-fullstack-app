# API Contracts: Secure Task API

## Overview
This document defines the API contracts for the secure task API using OpenAPI specification patterns.

## Authentication Endpoints

### POST /api/v1/auth/register
Register a new user account.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

**Responses:**
- 201 Created: User registered successfully
- 400 Bad Request: Invalid input data
- 409 Conflict: Email already registered

### POST /api/v1/auth/login
Authenticate user and return JWT token.

**Request Body:**
```json
{
  "username": "user@example.com",
  "password": "securePassword123"
}
```

**Responses:**
- 200 OK: Authentication successful, returns access token
- 401 Unauthorized: Invalid credentials

## Task Management Endpoints

### GET /api/v1/users/{user_id}/tasks
Retrieve all tasks for the specified user.

**Headers:**
- Authorization: Bearer {access_token}

**Parameters:**
- user_id: UUID of the user whose tasks to retrieve
- completed (optional): boolean to filter by completion status
- limit (optional): integer for pagination
- offset (optional): integer for pagination

**Responses:**
- 200 OK: List of tasks for the user
- 401 Unauthorized: Invalid or missing token
- 403 Forbidden: User doesn't have access to this user's tasks
- 404 Not Found: User doesn't exist

### POST /api/v1/users/{user_id}/tasks
Create a new task for the specified user.

**Headers:**
- Authorization: Bearer {access_token}

**Parameters:**
- user_id: UUID of the user to create task for

**Request Body:**
```json
{
  "title": "Complete project proposal",
  "description": "Finish the project proposal document and submit for review",
  "due_date": "2023-12-31T23:59:59"
}
```

**Responses:**
- 201 Created: Task created successfully
- 400 Bad Request: Invalid input data
- 401 Unauthorized: Invalid or missing token
- 403 Forbidden: User doesn't have access to create tasks for this user

### GET /api/v1/users/{user_id}/tasks/{task_id}
Retrieve a specific task for the specified user.

**Headers:**
- Authorization: Bearer {access_token}

**Parameters:**
- user_id: UUID of the user
- task_id: UUID of the task to retrieve

**Responses:**
- 200 OK: Task details
- 401 Unauthorized: Invalid or missing token
- 403 Forbidden: User doesn't have access to this task
- 404 Not Found: Task doesn't exist

### PUT /api/v1/users/{user_id}/tasks/{task_id}
Update a specific task for the specified user.

**Headers:**
- Authorization: Bearer {access_token}

**Parameters:**
- user_id: UUID of the user
- task_id: UUID of the task to update

**Request Body:**
```json
{
  "title": "Updated task title",
  "description": "Updated task description",
  "is_completed": true,
  "due_date": "2023-12-31T23:59:59"
}
```

**Responses:**
- 200 OK: Task updated successfully
- 400 Bad Request: Invalid input data
- 401 Unauthorized: Invalid or missing token
- 403 Forbidden: User doesn't have access to update this task
- 404 Not Found: Task doesn't exist

### DELETE /api/v1/users/{user_id}/tasks/{task_id}
Delete a specific task for the specified user.

**Headers:**
- Authorization: Bearer {access_token}

**Parameters:**
- user_id: UUID of the user
- task_id: UUID of the task to delete

**Responses:**
- 204 No Content: Task deleted successfully
- 401 Unauthorized: Invalid or missing token
- 403 Forbidden: User doesn't have access to delete this task
- 404 Not Found: Task doesn't exist