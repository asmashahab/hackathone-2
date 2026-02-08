# Phase II Technical Plan: Todo Full-Stack Web Application

**Project:** Evolution of Todo - Hackathon II
**Phase:** Phase II - Full-Stack Web Application
**Date:** 2026-02-08
**Status:** Draft
**Based on:** specs/phase2/spec.md

---

## 1. System Architecture Overview

### 1.1 Architecture Pattern

**Monorepo Structure with Clean Architecture**

```
hackathon-2/
├── .specify/
│   └── memory/
│       └── constitution.md
├── specs/
│   ├── phase1/
│   └── phase2/
│       ├── spec.md
│       └── plan.md (this file)
├── phase-1/                    # Phase I (completed)
├── phase-2/                    # Phase II (new)
│   ├── frontend/               # Next.js application
│   │   ├── app/
│   │   ├── components/
│   │   ├── lib/
│   │   └── public/
│   ├── backend/                # FastAPI application
│   │   ├── app/
│   │   │   ├── models/
│   │   │   ├── routes/
│   │   │   ├── services/
│   │   │   └── utils/
│   │   └── main.py
│   ├── CLAUDE.md               # Root instructions
│   ├── docker-compose.yml
│   └── README.md
└── history/
    └── prompts/
```

### 1.2 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         CLIENT LAYER                         │
│  ┌────────────────────────────────────────────────────────┐ │
│  │  Next.js 16+ Frontend (Vercel)                         │ │
│  │  - React Server Components                             │ │
│  │  - Client Components (interactive)                     │ │
│  │  - Better Auth (JWT)                                   │ │
│  └────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
                            │
                            │ HTTPS + JWT
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                         API LAYER                            │
│  ┌────────────────────────────────────────────────────────┐ │
│  │  FastAPI Backend (Cloud)                               │ │
│  │  - JWT Middleware                                      │ │
│  │  - RESTful Endpoints                                   │ │
│  │  - Request Validation                                  │ │
│  └────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
                            │
                            │ SQLModel ORM
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                       DATABASE LAYER                         │
│  ┌────────────────────────────────────────────────────────┐ │
│  │  Neon Serverless PostgreSQL                            │ │
│  │  - users table                                         │ │
│  │  - tasks table                                         │ │
│  └────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Technology Stack Details

### 2.1 Frontend Stack

| Component | Technology | Version | Purpose |
|-----------|-----------|---------|---------|
| **Framework** | Next.js | 16+ | React framework with App Router |
| **Language** | TypeScript | 5+ | Type-safe JavaScript |
| **Styling** | Tailwind CSS | 3+ | Utility-first CSS |
| **Auth** | Better Auth | Latest | Authentication library |
| **HTTP Client** | Fetch API | Native | API requests |
| **State Management** | React Hooks | Native | Local state management |
| **Form Handling** | React Hook Form | 7+ | Form validation |
| **UI Components** | Headless UI | 2+ | Accessible components |

### 2.2 Backend Stack

| Component | Technology | Version | Purpose |
|-----------|-----------|---------|---------|
| **Framework** | FastAPI | 0.100+ | Python web framework |
| **Language** | Python | 3.13+ | Backend language |
| **ORM** | SQLModel | 0.0.14+ | Database ORM |
| **Database** | PostgreSQL | 15+ | Relational database |
| **Auth** | PyJWT | 2+ | JWT token handling |
| **Password** | bcrypt | 4+ | Password hashing |
| **Validation** | Pydantic | 2+ | Data validation |
| **CORS** | FastAPI CORS | Built-in | Cross-origin requests |

### 2.3 Infrastructure Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Frontend Hosting** | Vercel | Next.js deployment |
| **Backend Hosting** | Railway/Render | FastAPI deployment |
| **Database** | Neon | Serverless PostgreSQL |
| **Version Control** | Git/GitHub | Source control |
| **Package Manager (Frontend)** | npm/pnpm | JavaScript packages |
| **Package Manager (Backend)** | UV | Python packages |

---

## 3. Frontend Architecture

### 3.1 Directory Structure

```
frontend/
├── app/
│   ├── (auth)/
│   │   ├── signin/
│   │   │   └── page.tsx
│   │   └── signup/
│   │       └── page.tsx
│   ├── (dashboard)/
│   │   └── tasks/
│   │       └── page.tsx
│   ├── layout.tsx
│   └── page.tsx
├── components/
│   ├── auth/
│   │   ├── SignInForm.tsx
│   │   └── SignUpForm.tsx
│   ├── tasks/
│   │   ├── TaskCard.tsx
│   │   ├── TaskForm.tsx
│   │   ├── TaskList.tsx
│   │   └── TaskSummary.tsx
│   ├── ui/
│   │   ├── Button.tsx
│   │   ├── Input.tsx
│   │   ├── Modal.tsx
│   │   └── Spinner.tsx
│   └── Header.tsx
├── lib/
│   ├── api.ts
│   ├── auth.ts
│   └── types.ts
├── public/
├── .env.local
├── next.config.js
├── package.json
├── tailwind.config.js
└── tsconfig.json
```

### 3.2 Component Architecture

**Component Hierarchy:**
```
App Layout
├── Header
│   ├── Logo
│   ├── UserMenu
│   └── SignOutButton
└── Page Content
    ├── TaskForm (Client Component)
    ├── TaskList (Server Component)
    │   └── TaskCard (Client Component)
    │       ├── Checkbox
    │       ├── EditButton
    │       └── DeleteButton
    └── TaskSummary (Server Component)
```

### 3.3 Data Flow (Frontend)

**Authentication Flow:**
```
1. User submits credentials
2. SignInForm validates input
3. Call POST /api/auth/signin
4. Receive JWT token
5. Store token in Better Auth session
6. Redirect to /tasks
```

**Task Operations Flow:**
```
1. User interacts with UI
2. Client component handles event
3. Call API with JWT token
4. Receive response
5. Update UI optimistically
6. Revalidate server component
```

### 3.4 API Client Pattern

```typescript
// lib/api.ts
const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL;

async function apiRequest(
  endpoint: string,
  options: RequestInit = {}
): Promise<Response> {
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
    throw new Error(`API Error: ${response.statusText}`);
  }

  return response;
}

export const api = {
  tasks: {
    list: (userId: string) =>
      apiRequest(`/api/${userId}/tasks`).then(r => r.json()),
    create: (userId: string, data: CreateTaskData) =>
      apiRequest(`/api/${userId}/tasks`, {
        method: 'POST',
        body: JSON.stringify(data),
      }).then(r => r.json()),
    // ... other methods
  },
};
```

---

## 4. Backend Architecture

### 4.1 Directory Structure

```
backend/
├── app/
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   └── task.py
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   └── tasks.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── auth_service.py
│   │   └── task_service.py
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── jwt.py
│   │   └── validators.py
│   ├── __init__.py
│   ├── config.py
│   └── database.py
├── tests/
├── .env
├── main.py
├── pyproject.toml
└── README.md
```

### 4.2 Layer Architecture

**4-Layer Clean Architecture:**

```
┌─────────────────────────────────────┐
│   Routes Layer (routes/)            │
│   - HTTP request handling           │
│   - Request validation              │
│   - Response formatting             │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│   Services Layer (services/)        │
│   - Business logic                  │
│   - Orchestration                   │
│   - Transaction management          │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│   Models Layer (models/)            │
│   - SQLModel definitions            │
│   - Database operations             │
│   - Data validation                 │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│   Database Layer                    │
│   - PostgreSQL                      │
│   - Connection pooling              │
└─────────────────────────────────────┘
```

### 4.3 Authentication Middleware

```python
# app/utils/jwt.py
from fastapi import HTTPException, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import jwt

security = HTTPBearer()

async def verify_jwt(
    credentials: HTTPAuthorizationCredentials = Security(security)
) -> dict:
    """Verify JWT token and return payload."""
    try:
        token = credentials.credentials
        payload = jwt.decode(
            token,
            settings.BETTER_AUTH_SECRET,
            algorithms=[settings.JWT_ALGORITHM]
        )
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")
```

### 4.4 API Route Pattern

```python
# app/routes/tasks.py
from fastapi import APIRouter, Depends, HTTPException
from app.utils.jwt import verify_jwt
from app.services.task_service import TaskService

router = APIRouter(prefix="/api/{user_id}/tasks")

@router.get("")
async def list_tasks(
    user_id: str,
    current_user: dict = Depends(verify_jwt),
    task_service: TaskService = Depends()
):
    """List all tasks for authenticated user."""
    # Verify user_id matches JWT
    if current_user["user_id"] != user_id:
        raise HTTPException(status_code=403, detail="Forbidden")

    tasks = await task_service.list_tasks(user_id)
    return {"tasks": tasks, "summary": task_service.get_summary(tasks)}
```

---

## 5. Database Architecture

### 5.1 Schema Design

**users table:**
```sql
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    name VARCHAR(100),
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_users_email ON users(email);
```

**tasks table:**
```sql
CREATE TABLE tasks (
    id SERIAL PRIMARY KEY,
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_tasks_user_id ON tasks(user_id);
CREATE INDEX idx_tasks_completed ON tasks(completed);
CREATE INDEX idx_tasks_created_at ON tasks(created_at DESC);
```

### 5.2 SQLModel Definitions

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
```

```python
# app/models/task.py
from sqlmodel import SQLModel, Field, Relationship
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

### 5.3 Database Connection

```python
# app/database.py
from sqlmodel import create_engine, Session
from app.config import settings

engine = create_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,
    pool_size=5,
    max_overflow=10
)

def get_session():
    """Dependency for database session."""
    with Session(engine) as session:
        yield session
```

---

## 6. Authentication Architecture

### 6.1 Better Auth + JWT Flow

```
┌─────────────┐
│   Frontend  │
│  (Next.js)  │
└──────┬──────┘
       │
       │ 1. POST /api/auth/signin
       │    {email, password}
       ▼
┌─────────────┐
│   Backend   │
│  (FastAPI)  │
└──────┬──────┘
       │
       │ 2. Verify credentials
       │ 3. Generate JWT token
       │
       ▼
┌─────────────┐
│  Database   │
│ (PostgreSQL)│
└──────┬──────┘
       │
       │ 4. Return JWT token
       ▼
┌─────────────┐
│   Frontend  │
│  Store token│
└──────┬──────┘
       │
       │ 5. All API requests
       │    Authorization: Bearer <token>
       ▼
┌─────────────┐
│   Backend   │
│ Verify JWT  │
└─────────────┘
```

### 6.2 JWT Token Structure

```json
{
  "user_id": "uuid",
  "email": "user@example.com",
  "exp": 1234567890,
  "iat": 1234567890
}
```

### 6.3 Password Hashing

```python
# app/services/auth_service.py
import bcrypt

def hash_password(password: str) -> str:
    """Hash password using bcrypt."""
    salt = bcrypt.gensalt(rounds=10)
    return bcrypt.hashpw(password.encode(), salt).decode()

def verify_password(password: str, hashed: str) -> bool:
    """Verify password against hash."""
    return bcrypt.checkpw(password.encode(), hashed.encode())
```

---

## 7. API Design Patterns

### 7.1 Request/Response Patterns

**Success Response:**
```json
{
  "id": 1,
  "user_id": "uuid",
  "title": "Task title",
  "description": "Task description",
  "completed": false,
  "created_at": "2026-02-08T10:30:00Z",
  "updated_at": "2026-02-08T10:30:00Z"
}
```

**Error Response:**
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Title is required",
    "details": {
      "field": "title",
      "constraint": "required"
    }
  }
}
```

### 7.2 Validation Pattern

```python
# app/utils/validators.py
from pydantic import BaseModel, Field, validator

class CreateTaskRequest(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: str | None = Field(None, max_length=1000)

    @validator('title')
    def title_not_empty(cls, v):
        if not v.strip():
            raise ValueError('Title cannot be empty')
        return v.strip()
```

### 7.3 Error Handling Pattern

```python
# app/routes/tasks.py
from fastapi import HTTPException

try:
    task = await task_service.get_task(task_id, user_id)
    if not task:
        raise HTTPException(
            status_code=404,
            detail={
                "error": {
                    "code": "NOT_FOUND",
                    "message": "Task not found"
                }
            }
        )
except Exception as e:
    raise HTTPException(
        status_code=500,
        detail={
            "error": {
                "code": "INTERNAL_ERROR",
                "message": str(e)
            }
        }
    )
```

---

## 8. Implementation Phases

### Phase 1: Project Setup (Day 1)

**Tasks:**
1. Create monorepo structure
2. Initialize Next.js frontend
3. Initialize FastAPI backend
4. Set up Neon database
5. Configure environment variables
6. Create CLAUDE.md files
7. Set up Git repository

**Deliverables:**
- Working development environment
- Database schema created
- Basic project structure

### Phase 2: Authentication (Day 2-3)

**Tasks:**
1. Implement Better Auth in frontend
2. Create signup page
3. Create signin page
4. Implement JWT generation in backend
5. Implement JWT verification middleware
6. Create auth routes
7. Test authentication flow

**Deliverables:**
- Working signup/signin
- JWT token generation
- Protected routes

### Phase 3: Task CRUD - Backend (Day 4-5)

**Tasks:**
1. Create Task model
2. Implement task service
3. Create task routes
4. Add validation
5. Add error handling
6. Test all endpoints

**Deliverables:**
- All 5 API endpoints working
- Data persisting to database
- Validation enforced

### Phase 4: Task CRUD - Frontend (Day 6-7)

**Tasks:**
1. Create TaskForm component
2. Create TaskCard component
3. Create TaskList component
4. Implement API client
5. Add loading states
6. Add error handling
7. Test all features

**Deliverables:**
- All 5 features working in UI
- Responsive design
- Error handling

### Phase 5: Deployment (Day 8-9)

**Tasks:**
1. Deploy frontend to Vercel
2. Deploy backend to Railway/Render
3. Configure environment variables
4. Test production deployment
5. Create demo video
6. Update documentation

**Deliverables:**
- Live application
- Demo video
- Complete documentation

### Phase 6: Testing & Polish (Day 10)

**Tasks:**
1. Manual testing all features
2. Test multi-user isolation
3. Test responsive design
4. Fix bugs
5. Polish UI
6. Final documentation review

**Deliverables:**
- Bug-free application
- Polished UI
- Complete documentation

---

## 9. Deployment Strategy

### 9.1 Frontend Deployment (Vercel)

**Steps:**
1. Connect GitHub repository to Vercel
2. Configure build settings:
   - Framework: Next.js
   - Root directory: phase-2/frontend
   - Build command: `npm run build`
   - Output directory: `.next`
3. Set environment variables:
   - `NEXT_PUBLIC_API_URL`
   - `BETTER_AUTH_SECRET`
   - `BETTER_AUTH_URL`
4. Deploy

**Vercel Configuration:**
```json
{
  "buildCommand": "npm run build",
  "outputDirectory": ".next",
  "framework": "nextjs",
  "installCommand": "npm install"
}
```

### 9.2 Backend Deployment (Railway/Render)

**Steps:**
1. Connect GitHub repository
2. Configure build settings:
   - Root directory: phase-2/backend
   - Build command: `uv sync`
   - Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
3. Set environment variables:
   - `DATABASE_URL`
   - `BETTER_AUTH_SECRET`
   - `CORS_ORIGINS`
   - `JWT_ALGORITHM`
   - `JWT_EXPIRATION_DAYS`
4. Deploy

**Dockerfile (optional):**
```dockerfile
FROM python:3.13-slim

WORKDIR /app

COPY pyproject.toml .
RUN pip install uv && uv sync

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 9.3 Database Setup (Neon)

**Steps:**
1. Create Neon project
2. Create database
3. Run migrations:
   ```sql
   -- Create users table
   CREATE TABLE users (...);

   -- Create tasks table
   CREATE TABLE tasks (...);

   -- Create indexes
   CREATE INDEX ...;
   ```
4. Copy connection string
5. Add to backend environment variables

---

## 10. Testing Strategy

### 10.1 Manual Testing Checklist

**Authentication:**
- [ ] Sign up with valid credentials
- [ ] Sign up with duplicate email (should fail)
- [ ] Sign in with valid credentials
- [ ] Sign in with invalid credentials (should fail)
- [ ] Access protected route without auth (should redirect)
- [ ] Sign out

**Add Task:**
- [ ] Add task with title only
- [ ] Add task with title and description
- [ ] Add task with empty title (should fail)
- [ ] Add task with title > 200 chars (should fail)

**View Tasks:**
- [ ] View empty task list
- [ ] View task list with multiple tasks
- [ ] Verify only own tasks visible
- [ ] Verify summary statistics correct

**Update Task:**
- [ ] Update title only
- [ ] Update description only
- [ ] Update both fields
- [ ] Update with empty title (should fail)

**Delete Task:**
- [ ] Delete own task
- [ ] Cancel deletion
- [ ] Verify task removed from list

**Mark Complete:**
- [ ] Mark pending task as complete
- [ ] Mark completed task as incomplete
- [ ] Toggle multiple times

**Multi-User:**
- [ ] Create two users
- [ ] Add tasks for each user
- [ ] Verify user A cannot see user B's tasks
- [ ] Verify user A cannot edit user B's tasks

**Responsive Design:**
- [ ] Test on mobile (< 640px)
- [ ] Test on tablet (640px - 1024px)
- [ ] Test on desktop (> 1024px)

### 10.2 Performance Testing

- [ ] Page load time < 2 seconds
- [ ] API response time < 500ms
- [ ] Database query time < 100ms
- [ ] Frontend bundle size < 500KB

---

## 11. Security Considerations

### 11.1 Security Checklist

- [ ] All passwords hashed with bcrypt
- [ ] JWT tokens signed with HS256
- [ ] HTTPS enforced in production
- [ ] CORS configured correctly
- [ ] SQL injection prevented (parameterized queries)
- [ ] XSS prevention (input sanitization)
- [ ] CSRF protection (SameSite cookies)
- [ ] Rate limiting on auth endpoints
- [ ] Environment variables secured
- [ ] No secrets in code

### 11.2 Security Best Practices

**Password Security:**
- Minimum 8 characters
- Bcrypt with cost factor 10
- Never log passwords
- Never return password hashes

**JWT Security:**
- Short expiration (7 days)
- Secure secret key (32+ characters)
- Verify signature on every request
- Include user_id in payload

**API Security:**
- Validate all inputs
- Sanitize all outputs
- Use HTTPS only
- Implement rate limiting
- Log security events

---

## 12. Monitoring & Logging

### 12.1 Logging Strategy

**Frontend Logging:**
- API errors
- Authentication failures
- User actions (optional)

**Backend Logging:**
- All API requests
- Authentication attempts
- Database errors
- Validation failures

**Log Format:**
```json
{
  "timestamp": "2026-02-08T10:30:00Z",
  "level": "INFO",
  "message": "User authenticated",
  "user_id": "uuid",
  "endpoint": "/api/auth/signin"
}
```

### 12.2 Monitoring Metrics

- API response times
- Error rates
- Database query times
- Active users
- Task creation rate

---

## 13. Documentation Requirements

### 13.1 README.md Structure

```markdown
# Phase II: Todo Full-Stack Web Application

## Overview
[Brief description]

## Features
[List of features]

## Technology Stack
[Technologies used]

## Setup Instructions
[Step-by-step setup]

## Environment Variables
[Required variables]

## Deployment
[Deployment instructions]

## API Documentation
[API endpoints]

## Testing
[Testing instructions]

## Troubleshooting
[Common issues]
```

### 13.2 CLAUDE.md Structure

```markdown
# Claude Code Instructions - Phase II

## Project Overview
[Description]

## Architecture
[Architecture diagram]

## Development Workflow
[How to develop]

## Key Patterns
[Patterns to follow]

## Testing
[How to test]
```

---

## 14. Success Criteria

**Phase II is complete when:**

1. ✅ All 5 basic features working in web interface
2. ✅ User authentication functional
3. ✅ Multi-user data isolation enforced
4. ✅ All API endpoints secured with JWT
5. ✅ Database persisting data correctly
6. ✅ Frontend deployed on Vercel
7. ✅ Backend deployed on cloud
8. ✅ Responsive UI working on all devices
9. ✅ All validation rules enforced
10. ✅ All error cases handled gracefully
11. ✅ Demo video recorded (< 90 seconds)
12. ✅ GitHub repository complete
13. ✅ Documentation complete
14. ✅ Manual testing passed

---

## 15. References

- Phase II Specification: `spec.md`
- Phase I Implementation: `../../phase-1/`
- Constitution: `../../.specify/memory/constitution.md`
- Hackathon Requirements: `../../Hackathon II - Todo Spec-Driven Development.md`

---

**Status:** Ready for Task Breakdown
**Next Step:** Create `tasks.md` with atomic, testable work units
