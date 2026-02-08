"""Pydantic request and response models for API validation."""

from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional
from datetime import datetime


# Authentication Models

class SignUpRequest(BaseModel):
    """Sign up request validation."""
    email: EmailStr = Field(..., max_length=255)
    password: str = Field(..., min_length=8, max_length=128)
    name: Optional[str] = Field(None, max_length=100)

    @field_validator('email')
    @classmethod
    def email_lowercase(cls, v: str) -> str:
        """Convert email to lowercase."""
        return v.lower()

    @field_validator('name')
    @classmethod
    def name_strip(cls, v: Optional[str]) -> Optional[str]:
        """Strip whitespace from name."""
        return v.strip() if v else None


class SignInRequest(BaseModel):
    """Sign in request validation."""
    email: EmailStr = Field(..., max_length=255)
    password: str = Field(..., min_length=8, max_length=128)

    @field_validator('email')
    @classmethod
    def email_lowercase(cls, v: str) -> str:
        """Convert email to lowercase."""
        return v.lower()


class UserResponse(BaseModel):
    """User response model."""
    id: str
    email: str
    name: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


class AuthResponse(BaseModel):
    """Authentication response with user and token."""
    user: UserResponse
    token: str


# Task Models

class CreateTaskRequest(BaseModel):
    """Create task request validation."""
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=1000)

    @field_validator('title')
    @classmethod
    def title_not_empty(cls, v: str) -> str:
        """Validate title is not empty after stripping."""
        stripped = v.strip()
        if not stripped:
            raise ValueError('Title cannot be empty')
        return stripped

    @field_validator('description')
    @classmethod
    def description_strip(cls, v: Optional[str]) -> str:
        """Strip whitespace from description."""
        return v.strip() if v else ""


class UpdateTaskRequest(BaseModel):
    """Update task request validation."""
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=1000)

    @field_validator('title')
    @classmethod
    def title_not_empty(cls, v: Optional[str]) -> Optional[str]:
        """Validate title is not empty after stripping."""
        if v is not None:
            stripped = v.strip()
            if not stripped:
                raise ValueError('Title cannot be empty')
            return stripped
        return None

    @field_validator('description')
    @classmethod
    def description_strip(cls, v: Optional[str]) -> Optional[str]:
        """Strip whitespace from description."""
        return v.strip() if v else None


class TaskResponse(BaseModel):
    """Task response model."""
    id: int
    user_id: str
    title: str
    description: str
    completed: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class TaskSummary(BaseModel):
    """Task summary statistics."""
    total: int
    completed: int
    pending: int


class TaskListResponse(BaseModel):
    """Task list response with summary."""
    tasks: list[TaskResponse]
    summary: TaskSummary


class MessageResponse(BaseModel):
    """Generic message response."""
    message: str
