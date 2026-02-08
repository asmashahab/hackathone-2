# Claude Code Instructions - Backend (FastAPI)

**Project:** Todo Full-Stack Web Application - Phase II
**Component:** FastAPI Backend
**Framework:** FastAPI
**Language:** Python 3.13+
**Status:** In Development

---

## Technology Stack

- **Framework:** FastAPI
- **Language:** Python 3.13+
- **ORM:** SQLModel (Pydantic + SQLAlchemy)
- **Database:** Neon Serverless PostgreSQL
- **Authentication:** JWT (python-jose)
- **Password Hashing:** bcrypt (passlib)
- **Validation:** Pydantic
- **Package Manager:** UV
- **Server:** Uvicorn (ASGI)

---

## Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── models/              # SQLModel database models
│   │   ├── __init__.py
│   │   ├── user.py          # User model
│   │   └── task.py          # Task model
│   ├── routes/              # API route handlers
│   │   ├── __init__.py
│   │   ├── auth.py          # Authentication routes
│   │   └── tasks.py         # Task CRUD routes
│   ├── services/            # Business logic layer
│   │   ├── __init__.py
│   │   ├── auth_service.py  # Auth business logic
│   │   └── task_service.py  # Task business logic
│   └── utils/               # Utility functions
│       ├── __init__.py
│       ├── jwt.py           # JWT token handling
│       ├── validators.py    # Pydantic validators
│       └── errors.py        # Custom exceptions
├── main.py                  # FastAPI entry point
├── .env                     # Environment variables (gitignored)
├── .env.example             # Environment template
├── pyproject.toml           # UV dependencies
└── CLAUDE.md                # This file
```

---

## 4-Layer Architecture

### Layer 1: Routes (HTTP Handling)

**Responsibility:** Handle HTTP requests, validate input, return responses

**Location:** `app/routes/`

**Pattern:**
```python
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

### Layer 2: Services (Business Logic)

**Responsibility:** Implement business rules, orchestrate operations

**Location:** `app/services/`

**Pattern:**
```python
from sqlmodel import Session, select
from app.models.task import Task

class TaskService:
    def __init__(self, session: Session = Depends(get_session)):
        self.session = session

    async def list_tasks(self, user_id: str) -> list[Task]:
        """Get all tasks for a user."""
        statement = select(Task).where(Task.user_id == user_id).order_by(Task.created_at.desc())
        tasks = self.session.exec(statement).all()
        return tasks

    def get_summary(self, tasks: list[Task]) -> dict:
        """Calculate task summary statistics."""
        total = len(tasks)
        completed = sum(1 for task in tasks if task.completed)
        pending = total - completed
        return {"total": total, "completed": completed, "pending": pending}
```

### Layer 3: Models (Data Layer)

**Responsibility:** Define data structures, validation, database operations

**Location:** `app/models/`

**Pattern:**
```python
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

### Layer 4: Database (PostgreSQL)

**Responsibility:** Data persistence, transactions, queries

**Connection:**
```python
from sqlmodel import create_engine, Session

engine = create_engine(
    DATABASE_URL,
    echo=DEBUG,
    pool_size=5,
    max_overflow=10
)

def get_session():
    """Dependency for database session."""
    with Session(engine) as session:
        yield session
```

---

## Authentication Patterns

### JWT Token Generation

**Location:** `app/utils/jwt.py`

**Pattern:**
```python
from jose import jwt
from datetime import datetime, timedelta

def create_jwt_token(user_id: str, email: str) -> str:
    """Generate JWT token for user."""
    payload = {
        "user_id": user_id,
        "email": email,
        "exp": datetime.utcnow() + timedelta(days=JWT_EXPIRATION_DAYS),
        "iat": datetime.utcnow()
    }

    token = jwt.encode(payload, BETTER_AUTH_SECRET, algorithm=JWT_ALGORITHM)
    return token

def verify_jwt_token(token: str) -> dict:
    """Verify JWT token and return payload."""
    try:
        payload = jwt.decode(token, BETTER_AUTH_SECRET, algorithms=[JWT_ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")
```

### JWT Verification Middleware

**Pattern:**
```python
from fastapi import Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

security = HTTPBearer()

async def verify_jwt(
    credentials: HTTPAuthorizationCredentials = Security(security)
) -> dict:
    """Verify JWT token and return payload."""
    token = credentials.credentials
    payload = verify_jwt_token(token)
    return payload
```

### Password Hashing

**Pattern:**
```python
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    """Hash password using bcrypt."""
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify password against hash."""
    return pwd_context.verify(plain_password, hashed_password)
```

---

## API Route Patterns

### Authentication Routes

**Location:** `app/routes/auth.py`

**Sign Up Pattern:**
```python
from pydantic import BaseModel, EmailStr

class SignUpRequest(BaseModel):
    email: EmailStr
    password: str
    name: str | None = None

@router.post("/api/auth/signup")
async def signup(
    request: SignUpRequest,
    session: Session = Depends(get_session)
):
    """Create new user account."""
    # Check if email exists
    existing_user = session.exec(
        select(User).where(User.email == request.email)
    ).first()

    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    # Hash password
    password_hash = hash_password(request.password)

    # Create user
    user = User(
        email=request.email,
        name=request.name,
        password_hash=password_hash
    )
    session.add(user)
    session.commit()
    session.refresh(user)

    # Generate JWT token
    token = create_jwt_token(str(user.id), user.email)

    return {
        "user": {
            "id": str(user.id),
            "email": user.email,
            "name": user.name,
            "created_at": user.created_at.isoformat()
        },
        "token": token
    }
```

### Task CRUD Routes

**Location:** `app/routes/tasks.py`

**Create Task Pattern:**
```python
class CreateTaskRequest(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: str | None = Field(None, max_length=1000)

    @validator('title')
    def title_not_empty(cls, v):
        if not v.strip():
            raise ValueError('Title cannot be empty')
        return v.strip()

@router.post("/api/{user_id}/tasks")
async def create_task(
    user_id: str,
    request: CreateTaskRequest,
    current_user: dict = Depends(verify_jwt),
    session: Session = Depends(get_session)
):
    """Create new task for user."""
    # Verify user_id matches JWT
    if current_user["user_id"] != user_id:
        raise HTTPException(status_code=403, detail="Forbidden")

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

    return task
```

---

## Validation Patterns

### Pydantic Request Models

**Location:** `app/utils/validators.py`

**Pattern:**
```python
from pydantic import BaseModel, Field, validator, EmailStr

class CreateTaskRequest(BaseModel):
    """Create task request validation."""
    title: str = Field(..., min_length=1, max_length=200)
    description: str | None = Field(None, max_length=1000)

    @validator('title')
    def title_not_empty(cls, v):
        if not v.strip():
            raise ValueError('Title cannot be empty')
        return v.strip()

class UpdateTaskRequest(BaseModel):
    """Update task request validation."""
    title: str | None = Field(None, min_length=1, max_length=200)
    description: str | None = Field(None, max_length=1000)

    @validator('title')
    def title_not_empty(cls, v):
        if v is not None and not v.strip():
            raise ValueError('Title cannot be empty')
        return v.strip() if v else None

class SignUpRequest(BaseModel):
    """Sign up request validation."""
    email: EmailStr = Field(..., max_length=255)
    password: str = Field(..., min_length=8, max_length=128)
    name: str | None = Field(None, max_length=100)

    @validator('email')
    def email_lowercase(cls, v):
        return v.lower()
```

---

## Error Handling Patterns

### Custom Exceptions

**Location:** `app/utils/errors.py`

**Pattern:**
```python
from fastapi import HTTPException

class APIException(HTTPException):
    """Base API exception."""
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
    """Validation error (400)."""
    def __init__(self, message: str, field: str = None):
        super().__init__(
            status_code=400,
            code="VALIDATION_ERROR",
            message=message,
            details={"field": field} if field else {}
        )

class UnauthorizedError(APIException):
    """Unauthorized error (401)."""
    def __init__(self, message: str = "Authentication required"):
        super().__init__(
            status_code=401,
            code="UNAUTHORIZED",
            message=message
        )

class ForbiddenError(APIException):
    """Forbidden error (403)."""
    def __init__(self, reason: str = "access_denied"):
        super().__init__(
            status_code=403,
            code="FORBIDDEN",
            message="Access denied",
            details={"reason": reason}
        )

class NotFoundError(APIException):
    """Not found error (404)."""
    def __init__(self, resource: str, resource_id: any = None):
        super().__init__(
            status_code=404,
            code="NOT_FOUND",
            message=f"{resource} not found",
            details={"resource_id": resource_id} if resource_id else {}
        )
```

### Using Custom Exceptions

**Pattern:**
```python
@router.get("/api/{user_id}/tasks/{task_id}")
async def get_task(
    user_id: str,
    task_id: int,
    current_user: dict = Depends(verify_jwt),
    session: Session = Depends(get_session)
):
    """Get task by ID."""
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

    return task
```

---

## Database Patterns

### SQLModel Model Definition

**Pattern:**
```python
from sqlmodel import SQLModel, Field, Relationship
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

    # Relationship
    tasks: list["Task"] = Relationship(back_populates="user")

class Task(SQLModel, table=True):
    __tablename__ = "tasks"

    id: int | None = Field(default=None, primary_key=True)
    user_id: UUID = Field(foreign_key="users.id", index=True)
    title: str = Field(max_length=200)
    description: str | None = Field(default=None)
    completed: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationship
    user: User = Relationship(back_populates="tasks")
```

### Query Patterns

**List with filtering:**
```python
from sqlmodel import select

# List all tasks for user
statement = select(Task).where(Task.user_id == user_id).order_by(Task.created_at.desc())
tasks = session.exec(statement).all()

# Filter by completion status
statement = select(Task).where(
    Task.user_id == user_id,
    Task.completed == True
).order_by(Task.created_at.desc())
completed_tasks = session.exec(statement).all()
```

**Get single record:**
```python
# Get by primary key
task = session.get(Task, task_id)

# Get by condition
statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
task = session.exec(statement).first()
```

**Create record:**
```python
task = Task(
    user_id=user_id,
    title=title,
    description=description,
    completed=False
)
session.add(task)
session.commit()
session.refresh(task)  # Get auto-generated fields
```

**Update record:**
```python
task = session.get(Task, task_id)
if task:
    task.title = new_title
    task.description = new_description
    task.updated_at = datetime.utcnow()
    session.add(task)
    session.commit()
    session.refresh(task)
```

**Delete record:**
```python
task = session.get(Task, task_id)
if task:
    session.delete(task)
    session.commit()
```

---

## Configuration Patterns

### Environment Variables

**Location:** `app/config.py`

**Pattern:**
```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """Application settings."""
    # Database
    DATABASE_URL: str

    # Authentication
    BETTER_AUTH_SECRET: str
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRATION_DAYS: int = 7

    # CORS
    CORS_ORIGINS: str = "http://localhost:3000"

    # Application
    DEBUG: bool = False

    class Config:
        env_file = ".env"

    @property
    def cors_origins_list(self) -> list[str]:
        """Parse CORS origins from comma-separated string."""
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",")]

settings = Settings()
```

### Using Settings

**Pattern:**
```python
from app.config import settings

# In main.py
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In jwt.py
token = jwt.encode(payload, settings.BETTER_AUTH_SECRET, algorithm=settings.JWT_ALGORITHM)
```

---

## Testing Patterns

### Manual Testing with cURL

**Sign Up:**
```bash
curl -X POST http://localhost:8000/api/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123","name":"Test User"}'
```

**Sign In:**
```bash
curl -X POST http://localhost:8000/api/auth/signin \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123"}'
```

**Create Task:**
```bash
curl -X POST http://localhost:8000/api/{user_id}/tasks \
  -H "Authorization: Bearer {token}" \
  -H "Content-Type: application/json" \
  -d '{"title":"Buy groceries","description":"Milk, eggs, bread"}'
```

**List Tasks:**
```bash
curl -X GET http://localhost:8000/api/{user_id}/tasks \
  -H "Authorization: Bearer {token}"
```

### Testing with Swagger UI

**Access:** http://localhost:8000/docs

**Steps:**
1. Click "Authorize" button
2. Enter JWT token: `Bearer {token}`
3. Click "Authorize"
4. Test endpoints interactively

---

## Common Tasks

### Adding a New Route

1. Create route function in `app/routes/`
2. Add to router with decorator
3. Define request/response models
4. Implement business logic
5. Add error handling

### Adding a New Model

1. Create model class in `app/models/`
2. Inherit from `SQLModel` with `table=True`
3. Define fields with `Field()`
4. Add relationships if needed
5. Create database migration

### Adding a New Service

1. Create service class in `app/services/`
2. Inject dependencies (session, etc.)
3. Implement business logic methods
4. Use in routes via `Depends()`

---

## Database Migrations

### Using Alembic

**Initialize:**
```bash
uv add alembic
uv run alembic init alembic
```

**Create Migration:**
```bash
uv run alembic revision --autogenerate -m "Initial schema"
```

**Apply Migration:**
```bash
uv run alembic upgrade head
```

**Rollback Migration:**
```bash
uv run alembic downgrade -1
```

---

## Running the Application

### Development Server

```bash
cd backend
uv run uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Production Server

```bash
uv run uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

---

## Troubleshooting

### Import Errors

```bash
# Reinstall dependencies
uv sync
```

### Database Connection Errors

- Verify DATABASE_URL in .env
- Check Neon database is running
- Test connection with psql

### Port Already in Use

```bash
# Kill process on port 8000
npx kill-port 8000
# Or on Linux/Mac
lsof -ti:8000 | xargs kill -9
```

### UV Not Found

```bash
# Install UV
curl -LsSf https://astral.sh/uv/install.sh | sh
```

---

## Environment Variables

**Required Variables:**
```
DATABASE_URL=postgresql://user:password@host:5432/database
BETTER_AUTH_SECRET=your-secret-key-min-32-characters
JWT_ALGORITHM=HS256
JWT_EXPIRATION_DAYS=7
CORS_ORIGINS=http://localhost:3000,http://localhost:3001
DEBUG=True
```

---

## Resources

- **FastAPI Docs:** https://fastapi.tiangolo.com
- **SQLModel Docs:** https://sqlmodel.tiangolo.com
- **Pydantic Docs:** https://docs.pydantic.dev
- **Python-JOSE Docs:** https://python-jose.readthedocs.io
- **Passlib Docs:** https://passlib.readthedocs.io

---

**Status:** Project Setup Complete
**Next:** Implement authentication (JWT utils, auth routes, password hashing)
