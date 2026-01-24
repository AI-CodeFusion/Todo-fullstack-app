from fastapi import HTTPException, status


class TaskNotFoundException(Exception):
    """Raised when a task is not found"""
    pass


class UserNotFoundException(Exception):
    """Raised when a user is not found"""
    pass


class UnauthorizedAccessException(Exception):
    """Raised when a user tries to access resources they don't have permission to access"""
    pass


def handle_task_not_found():
    """Returns HTTP 404 error for missing tasks"""
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Task not found"
    )


def handle_unauthorized_access():
    """Returns HTTP 403 error for unauthorized access attempts"""
    raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail="Not authorized to perform this action"
    )


def handle_invalid_credentials():
    """Returns HTTP 401 error for invalid credentials"""
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )


def handle_user_not_found():
    """Returns HTTP 404 error for missing users"""
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="User not found"
    )