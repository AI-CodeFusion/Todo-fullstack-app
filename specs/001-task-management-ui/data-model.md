# Data Model: Task Management UI

## Entities

### User
Represents an authenticated individual with unique credentials and personal task lists

**Fields**:
- `id` (string): Unique identifier for the user
- `email` (string): User's email address (unique, required)
- `name` (string): User's display name (optional)
- `createdAt` (datetime): Timestamp when the user account was created
- `updatedAt` (datetime): Timestamp when the user account was last updated

**Validation Rules**:
- Email must be a valid email format
- Email must be unique across all users
- Name must not exceed 100 characters if provided

### Task
Represents a user-defined item with properties like title, description, due date, completion status, and creation date

**Fields**:
- `id` (string): Unique identifier for the task
- `userId` (string): Reference to the user who owns this task (foreign key)
- `title` (string): Brief title of the task (required)
- `description` (string): Detailed description of the task (optional)
- `dueDate` (datetime): Date when the task is due (optional)
- `isCompleted` (boolean): Flag indicating if the task is completed (default: false)
- `createdAt` (datetime): Timestamp when the task was created
- `updatedAt` (datetime): Timestamp when the task was last updated

**Validation Rules**:
- Title must be between 1-200 characters
- Description must not exceed 1000 characters if provided
- Due date must be in the future if provided
- User ID must reference an existing user

**State Transitions**:
- `active` → `completed`: When user marks task as complete
- `completed` → `active`: When user unmarks task as complete

## Relationships

### User → Task (One-to-Many)
- A user can own many tasks
- Each task belongs to exactly one user
- When a user is deleted, all their tasks should be deleted (cascade delete)

## API Endpoints

### Authentication Endpoints
- `POST /api/auth/signup` - Create new user account
- `POST /api/auth/signin` - Authenticate user and return JWT
- `POST /api/auth/signout` - Invalidate user session
- `GET /api/auth/me` - Get current user info (requires valid JWT)

### Task Endpoints
- `GET /api/tasks` - Retrieve all tasks for authenticated user
- `POST /api/tasks` - Create a new task for authenticated user
- `GET /api/tasks/{id}` - Retrieve a specific task by ID
- `PUT /api/tasks/{id}` - Update a specific task by ID
- `DELETE /api/tasks/{id}` - Delete a specific task by ID
- `PATCH /api/tasks/{id}/toggle-complete` - Toggle completion status of a task

## Request/Response Formats

### User Signup Request
```json
{
  "email": "user@example.com",
  "password": "securePassword123",
  "name": "John Doe"
}
```

### User Signup Response (Success)
```json
{
  "success": true,
  "user": {
    "id": "user-uuid",
    "email": "user@example.com",
    "name": "John Doe"
  },
  "token": "jwt-token-string"
}
```

### Task Creation Request
```json
{
  "title": "Complete project proposal",
  "description": "Finish the project proposal document and submit to manager",
  "dueDate": "2024-12-31T23:59:59Z"
}
```

### Task Response
```json
{
  "id": "task-uuid",
  "userId": "user-uuid",
  "title": "Complete project proposal",
  "description": "Finish the project proposal document and submit to manager",
  "dueDate": "2024-12-31T23:59:59Z",
  "isCompleted": false,
  "createdAt": "2024-01-24T10:30:00Z",
  "updatedAt": "2024-01-24T10:30:00Z"
}
```