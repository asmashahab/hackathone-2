"""Task routes for CRUD operations."""

from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from uuid import UUID
from datetime import datetime
from app.models.task import Task
from app.utils.database import get_session
from app.utils.jwt import verify_jwt
from app.utils.validators import (
    CreateTaskRequest,
    UpdateTaskRequest,
    TaskResponse,
    TaskListResponse,
    TaskSummary,
    MessageResponse
)
from app.utils.errors import ForbiddenError, NotFoundError

router = APIRouter(prefix="/api/{user_id}/tasks", tags=["Tasks"])


@router.get("", response_model=TaskListResponse)
async def list_tasks(
    user_id: str,
    current_user: dict = Depends(verify_jwt),
    session: Session = Depends(get_session)
):
    """
    List all tasks for authenticated user.

    Args:
        user_id: User ID from URL path
        current_user: Current user from JWT token
        session: Database session

    Returns:
        TaskListResponse with tasks and summary

    Raises:
        ForbiddenError: If user_id doesn't match JWT
    """
    # Verify user_id matches JWT
    if current_user["user_id"] != user_id:
        raise ForbiddenError("user_id_mismatch")

    # Get all tasks for user
    statement = select(Task).where(Task.user_id == UUID(user_id)).order_by(Task.created_at.desc())
    tasks = session.exec(statement).all()

    # Calculate summary
    total = len(tasks)
    completed = sum(1 for task in tasks if task.completed)
    pending = total - completed

    summary = TaskSummary(total=total, completed=completed, pending=pending)

    # Convert tasks to response models
    task_responses = [
        TaskResponse(
            id=task.id,
            user_id=str(task.user_id),
            title=task.title,
            description=task.description,
            completed=task.completed,
            created_at=task.created_at,
            updated_at=task.updated_at
        )
        for task in tasks
    ]

    return TaskListResponse(tasks=task_responses, summary=summary)


@router.post("", response_model=TaskResponse)
async def create_task(
    user_id: str,
    request: CreateTaskRequest,
    current_user: dict = Depends(verify_jwt),
    session: Session = Depends(get_session)
):
    """
    Create new task for user.

    Args:
        user_id: User ID from URL path
        request: Create task request
        current_user: Current user from JWT token
        session: Database session

    Returns:
        Created task

    Raises:
        ForbiddenError: If user_id doesn't match JWT
    """
    # Verify user_id matches JWT
    if current_user["user_id"] != user_id:
        raise ForbiddenError("user_id_mismatch")

    # Create task
    task = Task(
        user_id=UUID(user_id),
        title=request.title,
        description=request.description or "",
        completed=False
    )
    session.add(task)
    session.commit()
    session.refresh(task)

    return TaskResponse(
        id=task.id,
        user_id=str(task.user_id),
        title=task.title,
        description=task.description,
        completed=task.completed,
        created_at=task.created_at,
        updated_at=task.updated_at
    )


@router.get("/{task_id}", response_model=TaskResponse)
async def get_task(
    user_id: str,
    task_id: int,
    current_user: dict = Depends(verify_jwt),
    session: Session = Depends(get_session)
):
    """
    Get task by ID.

    Args:
        user_id: User ID from URL path
        task_id: Task ID
        current_user: Current user from JWT token
        session: Database session

    Returns:
        Task details

    Raises:
        ForbiddenError: If user_id doesn't match JWT or task ownership
        NotFoundError: If task not found
    """
    # Verify user_id matches JWT
    if current_user["user_id"] != user_id:
        raise ForbiddenError("user_id_mismatch")

    # Get task
    task = session.get(Task, task_id)
    if not task:
        raise NotFoundError("Task", task_id)

    # Verify ownership
    if str(task.user_id) != user_id:
        raise ForbiddenError("not_task_owner")

    return TaskResponse(
        id=task.id,
        user_id=str(task.user_id),
        title=task.title,
        description=task.description,
        completed=task.completed,
        created_at=task.created_at,
        updated_at=task.updated_at
    )


@router.put("/{task_id}", response_model=TaskResponse)
async def update_task(
    user_id: str,
    task_id: int,
    request: UpdateTaskRequest,
    current_user: dict = Depends(verify_jwt),
    session: Session = Depends(get_session)
):
    """
    Update task.

    Args:
        user_id: User ID from URL path
        task_id: Task ID
        request: Update task request
        current_user: Current user from JWT token
        session: Database session

    Returns:
        Updated task

    Raises:
        ForbiddenError: If user_id doesn't match JWT or task ownership
        NotFoundError: If task not found
    """
    # Verify user_id matches JWT
    if current_user["user_id"] != user_id:
        raise ForbiddenError("user_id_mismatch")

    # Get task
    task = session.get(Task, task_id)
    if not task:
        raise NotFoundError("Task", task_id)

    # Verify ownership
    if str(task.user_id) != user_id:
        raise ForbiddenError("not_task_owner")

    # Update fields
    if request.title is not None:
        task.title = request.title
    if request.description is not None:
        task.description = request.description
    task.updated_at = datetime.utcnow()

    session.add(task)
    session.commit()
    session.refresh(task)

    return TaskResponse(
        id=task.id,
        user_id=str(task.user_id),
        title=task.title,
        description=task.description,
        completed=task.completed,
        created_at=task.created_at,
        updated_at=task.updated_at
    )


@router.delete("/{task_id}", response_model=MessageResponse)
async def delete_task(
    user_id: str,
    task_id: int,
    current_user: dict = Depends(verify_jwt),
    session: Session = Depends(get_session)
):
    """
    Delete task.

    Args:
        user_id: User ID from URL path
        task_id: Task ID
        current_user: Current user from JWT token
        session: Database session

    Returns:
        Success message

    Raises:
        ForbiddenError: If user_id doesn't match JWT or task ownership
        NotFoundError: If task not found
    """
    # Verify user_id matches JWT
    if current_user["user_id"] != user_id:
        raise ForbiddenError("user_id_mismatch")

    # Get task
    task = session.get(Task, task_id)
    if not task:
        raise NotFoundError("Task", task_id)

    # Verify ownership
    if str(task.user_id) != user_id:
        raise ForbiddenError("not_task_owner")

    # Delete task
    session.delete(task)
    session.commit()

    return MessageResponse(message="Task deleted successfully")


@router.patch("/{task_id}/complete", response_model=TaskResponse)
async def toggle_complete(
    user_id: str,
    task_id: int,
    current_user: dict = Depends(verify_jwt),
    session: Session = Depends(get_session)
):
    """
    Toggle task completion status.

    Args:
        user_id: User ID from URL path
        task_id: Task ID
        current_user: Current user from JWT token
        session: Database session

    Returns:
        Updated task

    Raises:
        ForbiddenError: If user_id doesn't match JWT or task ownership
        NotFoundError: If task not found
    """
    # Verify user_id matches JWT
    if current_user["user_id"] != user_id:
        raise ForbiddenError("user_id_mismatch")

    # Get task
    task = session.get(Task, task_id)
    if not task:
        raise NotFoundError("Task", task_id)

    # Verify ownership
    if str(task.user_id) != user_id:
        raise ForbiddenError("not_task_owner")

    # Toggle completion
    task.completed = not task.completed
    task.updated_at = datetime.utcnow()

    session.add(task)
    session.commit()
    session.refresh(task)

    return TaskResponse(
        id=task.id,
        user_id=str(task.user_id),
        title=task.title,
        description=task.description,
        completed=task.completed,
        created_at=task.created_at,
        updated_at=task.updated_at
    )
