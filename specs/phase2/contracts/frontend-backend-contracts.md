# Phase II Frontend-Backend Contracts

**Project:** Evolution of Todo - Hackathon II
**Phase:** Phase II - Full-Stack Web Application
**Date:** 2026-02-08
**Status:** Final
**Purpose:** Define interface contracts between Next.js frontend and FastAPI backend

---

## Overview

This document defines how the frontend and backend communicate, including data flow patterns, type definitions, authentication flow, and error handling.

---

## 1. Communication Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Next.js Frontend                          │
│  ┌────────────────────────────────────────────────────────┐ │
│  │  React Components (Client/Server)                      │ │
│  └────────────────┬───────────────────────────────────────┘ │
│                   │                                          │
│  ┌────────────────▼───────────────────────────────────────┐ │
│  │  API Client (lib/api.ts)                               │ │
│  │  - Adds JWT token                                      │ │
│  │  - Handles errors                                      │ │
│  │  - Parses responses                                    │ │
│  └────────────────┬───────────────────────────────────────┘ │
└───────────────────┼──────────────────────────────────────────┘
                    │
                    │ HTTPS + JSON + JWT
                    │
┌───────────────────▼──────────────────────────────────────────┐
│                    FastAPI Backend                           │
│  ┌────────────────────────────────────────────────────────┐ │
│  │  JWT Middleware                                        │ │
│  │  - Verifies token                                      │ │
│  │  - Extracts user_id                                    │ │
│  └────────────────┬───────────────────────────────────────┘ │
│                   │                                          │
│  ┌────────────────▼───────────────────────────────────────┐ │
│  │  Routes (app/routes/)                                  │ │
│  │  - Validates requests                                  │ │
│  │  - Calls services                                      │ │
│  │  - Returns responses                                   │ │
│  └────────────────┬───────────────────────────────────────┘ │
│                   │                                          │
│  ┌────────────────▼───────────────────────────────────────┐ │
│  │  Services (app/services/)                              │ │
│  │  - Business logic                                      │ │
│  │  - Database operations                                 │ │
│  └────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Type Definitions

### 2.1 Shared Types (Frontend TypeScript)

```typescript
// lib/types.ts

/**
 * User type matching backend User model
 */
export interface User {
  id: string;  // UUID
  email: string;
  name: string | null;
  created_at: string;  // ISO 8601 timestamp
}

/**
 * Task type matching backend Task model
 */
export interface Task {
  id: number;
  user_id: string;  // UUID
  title: string;
  description: string;
  completed: boolean;
  created_at: string;  // ISO 8601 timestamp
  updated_at: string;  // ISO 8601 timestamp
}

/**
 * Task summary statistics
 */
export interface TaskSummary {
  total: number;
  completed: number;
  pending: number;
}

/**
 * Authentication response
 */
export interface AuthResponse {
  user: User;
  token: string;
}

/**
 * Task list response
 */
export interface TaskListResponse {
  tasks: Task[];
  summary: TaskSummary;
}

/**
 * Error response
 */
export interface ErrorResponse {
  error: {
    code: string;
    message: string;
    details: Record<string, any>;
  };
}

/**
 * Create task request
 */
export interface CreateTaskRequest {
  title: string;
  description?: string;
}

/**
 * Update task request
 */
export interface UpdateTaskRequest {
  title?: string;
  description?: string;
}

/**
 * Sign up request
 */
export interface SignUpRequest {
  email: string;
  password: string;
  name?: string;
}

/**
 * Sign in request
 */
export interface SignInRequest {
  email: string;
  password: string;
}
```

### 2.2 Backend Types (Python)

```python
# app/models/user.py
from sqlmodel import SQLModel, Field
from datetime import datetime
from uuid import UUID, uuid4

class User(SQLModel, table=True):
    __tablename__ = "users"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    email: str = Field(unique=True, index=True, max_length=255)
    name: str | None = Field(default=None, max_length=100)
    password_hash: str = Field(max_length=255)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

# app/models/task.py
from sqlmodel import SQLModel, Field
from datetime import datetime
from uuid import UUID

class Task(SQLModel, table=True):
    __tablename__ = "tasks"

    id: int | None = Field(default=None, primary_key=True)
    user_id: UUID = Field(foreign_key="users.id", index=True)
    title: str = Field(max_length=200)
    description: str | None = Field(default=None)
    completed: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
```

---

## 3. API Client Contract (Frontend)

### 3.1 API Client Interface

```typescript
// lib/api.ts

/**
 * Base API request function
 * Adds authentication and handles errors
 */
async function apiRequest<T>(
  endpoint: string,
  options: RequestInit = {}
): Promise<T> {
  const token = await getAuthToken();

  const response = await fetch(`${API_BASE_URL}${endpoint}`, {
    ...options,
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${token}`,
      ...options.headers,
    },
  });

  if (!response.ok) {
    const error: ErrorResponse = await response.json();
    throw new APIError(error.error.message, error.error.code, response.status);
  }

  return response.json();
}

/**
 * API client with all methods
 */
export const api = {
  auth: {
    signUp: (data: SignUpRequest): Promise<AuthResponse> =>
      apiRequest('/api/auth/signup', {
        method: 'POST',
        body: JSON.stringify(data),
      }),

    signIn: (data: SignInRequest): Promise<AuthResponse> =>
      apiRequest('/api/auth/signin', {
        method: 'POST',
        body: JSON.stringify(data),
      }),

    signOut: (): Promise<{ message: string }> =>
      apiRequest('/api/auth/signout', {
        method: 'POST',
      }),
  },

  tasks: {
    list: (userId: string): Promise<TaskListResponse> =>
      apiRequest(`/api/${userId}/tasks`),

    create: (userId: string, data: CreateTaskRequest): Promise<Task> =>
      apiRequest(`/api/${userId}/tasks`, {
        method: 'POST',
        body: JSON.stringify(data),
      }),

    get: (userId: string, taskId: number): Promise<Task> =>
      apiRequest(`/api/${userId}/tasks/${taskId}`),

    update: (userId: string, taskId: number, data: UpdateTaskRequest): Promise<Task> =>
      apiRequest(`/api/${userId}/tasks/${taskId}`, {
        method: 'PUT',
        body: JSON.stringify(data),
      }),

    delete: (userId: string, taskId: number): Promise<{ message: string; deleted_task: { id: number; title: string } }> =>
      apiRequest(`/api/${userId}/tasks/${taskId}`, {
        method: 'DELETE',
      }),

    toggleComplete: (userId: string, taskId: number): Promise<Task> =>
      apiRequest(`/api/${userId}/tasks/${taskId}/complete`, {
        method: 'PATCH',
      }),
  },
};

/**
 * Custom API error class
 */
export class APIError extends Error {
  constructor(
    message: string,
    public code: string,
    public status: number
  ) {
    super(message);
    this.name = 'APIError';
  }
}
```

### 3.2 Authentication Helper

```typescript
// lib/auth.ts

/**
 * Get JWT token from Better Auth session
 */
export async function getAuthToken(): Promise<string | null> {
  const session = await getSession();
  return session?.token || null;
}

/**
 * Get current user from session
 */
export async function getCurrentUser(): Promise<User | null> {
  const session = await getSession();
  return session?.user || null;
}

/**
 * Check if user is authenticated
 */
export async function isAuthenticated(): Promise<boolean> {
  const token = await getAuthToken();
  return token !== null;
}
```

---

## 4. Authentication Flow

### 4.1 Sign Up Flow

```
┌─────────┐                                    ┌─────────┐
│ Frontend│                                    │ Backend │
└────┬────┘                                    └────┬────┘
     │                                              │
     │ 1. User submits signup form                 │
     │    (email, password, name)                  │
     │                                              │
     │ 2. POST /api/auth/signup                    │
     │    {email, password, name}                  │
     ├─────────────────────────────────────────────>│
     │                                              │
     │                                              │ 3. Validate input
     │                                              │ 4. Check email unique
     │                                              │ 5. Hash password (bcrypt)
     │                                              │ 6. Create user in DB
     │                                              │ 7. Generate JWT token
     │                                              │
     │ 8. Return user + token                      │
     │<─────────────────────────────────────────────┤
     │    {user, token}                            │
     │                                              │
     │ 9. Store token in Better Auth session       │
     │ 10. Redirect to /tasks                      │
     │                                              │
```

### 4.2 Sign In Flow

```
┌─────────┐                                    ┌─────────┐
│ Frontend│                                    │ Backend │
└────┬────┘                                    └────┬────┘
     │                                              │
     │ 1. User submits signin form                 │
     │    (email, password)                        │
     │                                              │
     │ 2. POST /api/auth/signin                    │
     │    {email, password}                        │
     ├─────────────────────────────────────────────>│
     │                                              │
     │                                              │ 3. Find user by email
     │                                              │ 4. Verify password (bcrypt)
     │                                              │ 5. Generate JWT token
     │                                              │
     │ 6. Return user + token                      │
     │<─────────────────────────────────────────────┤
     │    {user, token}                            │
     │                                              │
     │ 7. Store token in Better Auth session       │
     │ 8. Redirect to /tasks                       │
     │                                              │
```

### 4.3 Authenticated Request Flow

```
┌─────────┐                                    ┌─────────┐
│ Frontend│                                    │ Backend │
└────┬────┘                                    └────┬────┘
     │                                              │
     │ 1. User performs action (e.g., create task) │
     │                                              │
     │ 2. Get JWT token from session               │
     │                                              │
     │ 3. POST /api/{user_id}/tasks                │
     │    Authorization: Bearer <token>            │
     │    {title, description}                     │
     ├─────────────────────────────────────────────>│
     │                                              │
     │                                              │ 4. Extract token from header
     │                                              │ 5. Verify JWT signature
     │                                              │ 6. Decode token payload
     │                                              │ 7. Verify user_id matches
     │                                              │ 8. Process request
     │                                              │ 9. Return response
     │                                              │
     │ 10. Return task                             │
     │<─────────────────────────────────────────────┤
     │     {id, user_id, title, ...}               │
     │                                              │
     │ 11. Update UI                               │
     │                                              │
```

---

## 5. Error Handling Contract

### 5.1 Frontend Error Handling

```typescript
// lib/api.ts

/**
 * Handle API errors consistently
 */
export async function handleAPIError(error: unknown): Promise<string> {
  if (error instanceof APIError) {
    switch (error.code) {
      case 'UNAUTHORIZED':
      case 'TOKEN_EXPIRED':
        // Redirect to sign in
        await signOut();
        window.location.href = '/signin';
        return 'Session expired. Please sign in again.';

      case 'FORBIDDEN':
        return 'Access denied.';

      case 'NOT_FOUND':
        return 'Resource not found.';

      case 'VALIDATION_ERROR':
        return error.message;

      case 'EMAIL_EXISTS':
        return 'Email already registered.';

      case 'INVALID_CREDENTIALS':
        return 'Invalid email or password.';

      default:
        return 'An unexpected error occurred.';
    }
  }

  return 'Network error. Please try again.';
}
```

### 5.2 Backend Error Handling

```python
# app/utils/errors.py

from fastapi import HTTPException

class APIException(HTTPException):
    """Base API exception"""

    def __init__(self, status_code: int, code: str, message: str, details: dict = None):
        super().__init__(
            status_code=status_code,
            detail={
                "error": {
                    "code": code,
                    "message": message,
                    "details": details or {}
                }
            }
        )

class ValidationError(APIException):
    """Validation error (400)"""
    def __init__(self, message: str, field: str = None):
        super().__init__(
            status_code=400,
            code="VALIDATION_ERROR",
            message=message,
            details={"field": field} if field else {}
        )

class UnauthorizedError(APIException):
    """Unauthorized error (401)"""
    def __init__(self, message: str = "Authentication required"):
        super().__init__(
            status_code=401,
            code="UNAUTHORIZED",
            message=message
        )

class ForbiddenError(APIException):
    """Forbidden error (403)"""
    def __init__(self, reason: str = "access_denied"):
        super().__init__(
            status_code=403,
            code="FORBIDDEN",
            message="Access denied",
            details={"reason": reason}
        )

class NotFoundError(APIException):
    """Not found error (404)"""
    def __init__(self, resource: str, resource_id: any = None):
        super().__init__(
            status_code=404,
            code="NOT_FOUND",
            message=f"{resource} not found",
            details={"resource_id": resource_id} if resource_id else {}
        )
```

---

## 6. Data Flow Patterns

### 6.1 Create Task Flow

```
┌─────────────┐                                ┌─────────────┐
│  Component  │                                │   Backend   │
└──────┬──────┘                                └──────┬──────┘
       │                                              │
       │ 1. User submits form                        │
       │    {title, description}                     │
       │                                              │
       │ 2. Validate input (client-side)             │
       │                                              │
       │ 3. Call api.tasks.create()                  │
       │    - Get JWT token                          │
       │    - POST /api/{user_id}/tasks              │
       ├─────────────────────────────────────────────>│
       │                                              │
       │                                              │ 4. Verify JWT
       │                                              │ 5. Validate input
       │                                              │ 6. Create task in DB
       │                                              │ 7. Return task
       │                                              │
       │ 8. Receive task                             │
       │<─────────────────────────────────────────────┤
       │    {id, user_id, title, ...}                │
       │                                              │
       │ 9. Update UI (add to list)                  │
       │ 10. Show success message                    │
       │ 11. Clear form                              │
       │                                              │
```

### 6.2 Update Task Flow (Optimistic UI)

```
┌─────────────┐                                ┌─────────────┐
│  Component  │                                │   Backend   │
└──────┬──────┘                                └──────┬──────┘
       │                                              │
       │ 1. User clicks edit, modifies task          │
       │    {title, description}                     │
       │                                              │
       │ 2. Update UI immediately (optimistic)       │
       │                                              │
       │ 3. Call api.tasks.update()                  │
       │    - PUT /api/{user_id}/tasks/{id}          │
       ├─────────────────────────────────────────────>│
       │                                              │
       │                                              │ 4. Verify JWT
       │                                              │ 5. Validate input
       │                                              │ 6. Update task in DB
       │                                              │ 7. Return updated task
       │                                              │
       │ 8. Receive updated task                     │
       │<─────────────────────────────────────────────┤
       │    {id, user_id, title, ...}                │
       │                                              │
       │ 9. Confirm UI update                        │
       │ 10. Show success message                    │
       │                                              │
       │ (If error)                                  │
       │ 11. Rollback UI change                      │
       │ 12. Show error message                      │
       │                                              │
```

### 6.3 Toggle Complete Flow (Optimistic UI)

```
┌─────────────┐                                ┌─────────────┐
│  Component  │                                │   Backend   │
└──────┬──────┘                                └──────┬──────┘
       │                                              │
       │ 1. User clicks checkbox                     │
       │                                              │
       │ 2. Toggle UI immediately (optimistic)       │
       │    - Change checkbox state                  │
       │    - Update styling (strikethrough, etc.)   │
       │                                              │
       │ 3. Call api.tasks.toggleComplete()          │
       │    - PATCH /api/{user_id}/tasks/{id}/complete│
       ├─────────────────────────────────────────────>│
       │                                              │
       │                                              │ 4. Verify JWT
       │                                              │ 5. Toggle completed field
       │                                              │ 6. Update updated_at
       │                                              │ 7. Return updated task
       │                                              │
       │ 8. Receive updated task                     │
       │<─────────────────────────────────────────────┤
       │    {id, completed: true, ...}               │
       │                                              │
       │ 9. Confirm UI state                         │
       │                                              │
       │ (If error)                                  │
       │ 10. Rollback UI change                      │
       │ 11. Show error message                      │
       │                                              │
```

---

## 7. State Management Contract

### 7.1 Client State (React)

```typescript
// components/tasks/TaskList.tsx

/**
 * Task list state management
 */
interface TaskListState {
  tasks: Task[];
  loading: boolean;
  error: string | null;
}

/**
 * Task list component with state
 */
export function TaskList() {
  const [state, setState] = useState<TaskListState>({
    tasks: [],
    loading: true,
    error: null,
  });

  // Fetch tasks on mount
  useEffect(() => {
    fetchTasks();
  }, []);

  async function fetchTasks() {
    try {
      setState(prev => ({ ...prev, loading: true, error: null }));
      const user = await getCurrentUser();
      const response = await api.tasks.list(user.id);
      setState({ tasks: response.tasks, loading: false, error: null });
    } catch (error) {
      const message = await handleAPIError(error);
      setState(prev => ({ ...prev, loading: false, error: message }));
    }
  }

  // ... rest of component
}
```

### 7.2 Server State (Next.js Server Components)

```typescript
// app/(dashboard)/tasks/page.tsx

/**
 * Server component that fetches tasks
 */
export default async function TasksPage() {
  const user = await getCurrentUser();

  if (!user) {
    redirect('/signin');
  }

  // Fetch tasks on server
  const response = await api.tasks.list(user.id);

  return (
    <div>
      <TaskForm userId={user.id} />
      <TaskList initialTasks={response.tasks} userId={user.id} />
    </div>
  );
}
```

---

## 8. Validation Contract

### 8.1 Frontend Validation

```typescript
// lib/validation.ts

/**
 * Validate task title
 */
export function validateTitle(title: string): string | null {
  const trimmed = title.trim();

  if (trimmed.length === 0) {
    return 'Title is required';
  }

  if (trimmed.length > 200) {
    return 'Title must be 200 characters or less';
  }

  return null;
}

/**
 * Validate task description
 */
export function validateDescription(description: string): string | null {
  if (description.length > 1000) {
    return 'Description must be 1000 characters or less';
  }

  return null;
}

/**
 * Validate email
 */
export function validateEmail(email: string): string | null {
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

  if (!emailRegex.test(email)) {
    return 'Please enter a valid email';
  }

  return null;
}

/**
 * Validate password
 */
export function validatePassword(password: string): string | null {
  if (password.length < 8) {
    return 'Password must be at least 8 characters';
  }

  return null;
}
```

### 8.2 Backend Validation

```python
# app/utils/validators.py

from pydantic import BaseModel, Field, validator

class CreateTaskRequest(BaseModel):
    """Create task request validation"""
    title: str = Field(..., min_length=1, max_length=200)
    description: str | None = Field(None, max_length=1000)

    @validator('title')
    def title_not_empty(cls, v):
        if not v.strip():
            raise ValueError('Title cannot be empty')
        return v.strip()

class UpdateTaskRequest(BaseModel):
    """Update task request validation"""
    title: str | None = Field(None, min_length=1, max_length=200)
    description: str | None = Field(None, max_length=1000)

    @validator('title')
    def title_not_empty(cls, v):
        if v is not None and not v.strip():
            raise ValueError('Title cannot be empty')
        return v.strip() if v else None

class SignUpRequest(BaseModel):
    """Sign up request validation"""
    email: str = Field(..., max_length=255)
    password: str = Field(..., min_length=8, max_length=128)
    name: str | None = Field(None, max_length=100)

    @validator('email')
    def email_valid(cls, v):
        import re
        if not re.match(r'^[^\s@]+@[^\s@]+\.[^\s@]+$', v):
            raise ValueError('Invalid email format')
        return v.lower()
```

---

## 9. Performance Optimizations

### 9.1 Frontend Optimizations

**Optimistic UI Updates:**
- Update UI immediately before API call
- Rollback on error
- Improves perceived performance

**Server Components:**
- Fetch data on server
- Reduce client-side JavaScript
- Faster initial page load

**Caching:**
- Cache API responses (React Query or SWR)
- Revalidate on mutations
- Reduce unnecessary requests

### 9.2 Backend Optimizations

**Connection Pooling:**
- Reuse database connections
- Faster query execution
- Better scalability

**Async Operations:**
- Use async/await throughout
- Non-blocking I/O
- Better concurrency

**Query Optimization:**
- Use indexes on frequently queried fields
- Limit result sets
- Avoid N+1 queries

---

## 10. Security Contract

### 10.1 Frontend Security

**Token Storage:**
- Store JWT in Better Auth session (httpOnly cookie)
- Never store in localStorage (XSS risk)
- Clear on sign out

**Input Sanitization:**
- Validate all user input
- Escape HTML in user-generated content
- Prevent XSS attacks

**HTTPS Only:**
- All API calls over HTTPS in production
- Secure cookie flag enabled

### 10.2 Backend Security

**JWT Verification:**
- Verify signature on every request
- Check expiration
- Validate user_id matches

**User Isolation:**
- Always filter by user_id
- Verify ownership before mutations
- Prevent unauthorized access

**Password Security:**
- Hash with bcrypt (cost factor 10)
- Never log passwords
- Never return password hashes

---

**Status:** Complete
**Last Updated:** 2026-02-08
**Version:** 1.0
