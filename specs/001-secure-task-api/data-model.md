# Data Model: Secure Task API

## Overview
This document defines the data models for the secure task API using SQLModel.

## Entity Definitions

### User
Represents an authenticated user in the system.

**Fields:**
- `id` (UUID, primary_key): Unique identifier for the user
- `email` (str, unique, index): User's email address
- `hashed_password` (str): Hashed password for authentication
- `created_at` (datetime): Timestamp when the user was created
- `updated_at` (datetime): Timestamp when the user was last updated
- `is_active` (bool): Whether the user account is active

**Relationships:**
- One-to-many relationship with Task (user.tasks)

### Task
Represents a user's task/to-do item.

**Fields:**
- `id` (UUID, primary_key): Unique identifier for the task
- `title` (str): Title of the task
- `description` (str, nullable): Detailed description of the task
- `is_completed` (bool): Whether the task is completed
- `due_date` (datetime, nullable): When the task is due
- `created_at` (datetime): Timestamp when the task was created
- `updated_at` (datetime): Timestamp when the task was last updated
- `user_id` (UUID, foreign_key): Reference to the user who owns the task

**Relationships:**
- Many-to-one relationship with User (task.user)

## Validation Rules

### User Validation
- Email must be a valid email format
- Email must be unique across all users
- Password must meet minimum complexity requirements

### Task Validation
- Title must not be empty
- Due date must be in the future if provided
- User ID must reference an existing, active user

## State Transitions

### Task State Transitions
- `is_completed` can transition from `false` to `true` when task is completed
- `is_completed` can transition from `true` to `false` when task is reopened
- `due_date` can be updated to a future date
- `title` and `description` can be updated anytime

## Indexes

### Optimized Query Performance
- Index on User.email for authentication lookups
- Index on Task.user_id for user-specific queries
- Index on Task.is_completed for filtering completed tasks
- Composite index on Task.user_id and Task.is_completed for combined filtering