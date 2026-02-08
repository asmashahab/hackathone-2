# Phase II Database Contracts

**Project:** Evolution of Todo - Hackathon II
**Phase:** Phase II - Full-Stack Web Application
**Date:** 2026-02-08
**Status:** Final
**Purpose:** Define database schema, constraints, and data contracts

---

## Overview

This document defines the complete database schema for Phase II, including table structures, relationships, constraints, indexes, and data integrity rules.

**Database:** Neon Serverless PostgreSQL 15+
**ORM:** SQLModel (Pydantic + SQLAlchemy)

---

## 1. Database Schema

### 1.1 Entity Relationship Diagram

```
┌─────────────────────────────────────┐
│             users                    │
├─────────────────────────────────────┤
│ id (UUID, PK)                       │
│ email (VARCHAR(255), UNIQUE)        │
│ name (VARCHAR(100), NULL)           │
│ password_hash (VARCHAR(255))        │
│ created_at (TIMESTAMP)              │
│ updated_at (TIMESTAMP)              │
└──────────────┬──────────────────────┘
               │
               │ 1:N
               │
┌──────────────▼──────────────────────┐
│             tasks                    │
├─────────────────────────────────────┤
│ id (SERIAL, PK)                     │
│ user_id (UUID, FK → users.id)      │
│ title (VARCHAR(200))                │
│ description (TEXT, NULL)            │
│ completed (BOOLEAN)                 │
│ created_at (TIMESTAMP)              │
│ updated_at (TIMESTAMP)              │
└─────────────────────────────────────┘
```

---

## 2. Table Definitions

### 2.1 users Table

**Purpose:** Store user account information

**SQL Definition:**
```sql
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    name VARCHAR(100),
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Indexes
CREATE INDEX idx_users_email ON users(email);

-- Trigger for updated_at
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ language 'plpgsql';

CREATE TRIGGER update_users_updated_at
    BEFORE UPDATE ON users
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();
```

**SQLModel Definition:**
```python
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

**Columns:**

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | UUID | PRIMARY KEY, DEFAULT gen_random_uuid() | Unique user identifier |
| `email` | VARCHAR(255) | UNIQUE, NOT NULL, INDEX | User email address |
| `name` | VARCHAR(100) | NULL | User display name (optional) |
| `password_hash` | VARCHAR(255) | NOT NULL | Bcrypt hashed password |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Account creation timestamp |
| `updated_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Last update timestamp |

**Constraints:**
- PRIMARY KEY on `id`
- UNIQUE constraint on `email`
- NOT NULL on `email`, `password_hash`
- CHECK constraint: `email` must match email format (application-level)
- CHECK constraint: `password_hash` must be bcrypt format (application-level)

**Indexes:**
- `idx_users_email` on `email` (for fast lookup during sign in)

**Triggers:**
- `update_users_updated_at` - Automatically updates `updated_at` on row update

---

### 2.2 tasks Table

**Purpose:** Store todo tasks for users

**SQL Definition:**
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

-- Indexes
CREATE INDEX idx_tasks_user_id ON tasks(user_id);
CREATE INDEX idx_tasks_completed ON tasks(completed);
CREATE INDEX idx_tasks_created_at ON tasks(created_at DESC);
CREATE INDEX idx_tasks_user_completed ON tasks(user_id, completed);

-- Trigger for updated_at
CREATE TRIGGER update_tasks_updated_at
    BEFORE UPDATE ON tasks
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();
```

**SQLModel Definition:**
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

**Columns:**

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | SERIAL | PRIMARY KEY | Auto-incrementing task ID |
| `user_id` | UUID | FOREIGN KEY → users.id, NOT NULL, INDEX | Owner of the task |
| `title` | VARCHAR(200) | NOT NULL | Task title |
| `description` | TEXT | NULL | Task description (optional) |
| `completed` | BOOLEAN | DEFAULT FALSE | Completion status |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Task creation timestamp |
| `updated_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Last update timestamp |

**Constraints:**
- PRIMARY KEY on `id`
- FOREIGN KEY `user_id` REFERENCES `users(id)` ON DELETE CASCADE
- NOT NULL on `user_id`, `title`
- DEFAULT FALSE on `completed`
- CHECK constraint: `title` length 1-200 characters (application-level)
- CHECK constraint: `description` max 1000 characters (application-level)

**Indexes:**
- `idx_tasks_user_id` on `user_id` (for filtering by user)
- `idx_tasks_completed` on `completed` (for filtering by status)
- `idx_tasks_created_at` on `created_at DESC` (for sorting by date)
- `idx_tasks_user_completed` on `(user_id, completed)` (composite index for common query)

**Triggers:**
- `update_tasks_updated_at` - Automatically updates `updated_at` on row update

---

## 3. Relationships

### 3.1 User → Tasks (One-to-Many)

**Relationship:** One user has many tasks

**Foreign Key:** `tasks.user_id` → `users.id`

**Cascade Behavior:** ON DELETE CASCADE
- When a user is deleted, all their tasks are automatically deleted
- Ensures no orphaned task records

**SQLModel Relationship:**
```python
from sqlmodel import Relationship

class User(SQLModel, table=True):
    # ... other fields
    tasks: list["Task"] = Relationship(back_populates="user")

class Task(SQLModel, table=True):
    # ... other fields
    user: User = Relationship(back_populates="tasks")
```

**Query Examples:**
```python
# Get all tasks for a user
user = session.get(User, user_id)
tasks = user.tasks

# Get user from task
task = session.get(Task, task_id)
user = task.user
```

---

## 4. Data Integrity Rules

### 4.1 User Data Integrity

**Email Uniqueness:**
- Enforced by UNIQUE constraint on `email` column
- Prevents duplicate accounts
- Case-insensitive comparison (application-level: lowercase before insert)

**Password Security:**
- Never store plain text passwords
- Always hash with bcrypt (cost factor 10)
- `password_hash` column stores bcrypt hash (60 characters)

**Timestamps:**
- `created_at` set on insert, never updated
- `updated_at` automatically updated on every update via trigger

### 4.2 Task Data Integrity

**User Ownership:**
- Every task must have a valid `user_id`
- Enforced by FOREIGN KEY constraint
- Cannot create task without valid user

**Title Requirements:**
- Cannot be NULL (enforced by NOT NULL constraint)
- Must be 1-200 characters (enforced by application)
- Whitespace trimmed before insert (application-level)

**Description:**
- Optional (NULL allowed)
- Max 1000 characters (enforced by application)
- Whitespace preserved

**Completion Status:**
- Defaults to FALSE (pending)
- Can be toggled multiple times
- Boolean type ensures only TRUE/FALSE values

**Timestamps:**
- `created_at` set on insert, never updated
- `updated_at` automatically updated on every update via trigger

---

## 5. Query Patterns

### 5.1 Common Queries

**List all tasks for a user (sorted by creation date):**
```sql
SELECT * FROM tasks
WHERE user_id = $1
ORDER BY created_at DESC;
```

**SQLModel:**
```python
tasks = session.exec(
    select(Task)
    .where(Task.user_id == user_id)
    .order_by(Task.created_at.desc())
).all()
```

**Get task by ID (with user verification):**
```sql
SELECT * FROM tasks
WHERE id = $1 AND user_id = $2;
```

**SQLModel:**
```python
task = session.exec(
    select(Task)
    .where(Task.id == task_id, Task.user_id == user_id)
).first()
```

**Count tasks by status:**
```sql
SELECT
    COUNT(*) as total,
    COUNT(*) FILTER (WHERE completed = TRUE) as completed,
    COUNT(*) FILTER (WHERE completed = FALSE) as pending
FROM tasks
WHERE user_id = $1;
```

**SQLModel:**
```python
from sqlalchemy import func

result = session.exec(
    select(
        func.count(Task.id).label('total'),
        func.count(Task.id).filter(Task.completed == True).label('completed'),
        func.count(Task.id).filter(Task.completed == False).label('pending')
    )
    .where(Task.user_id == user_id)
).first()
```

**Create task:**
```sql
INSERT INTO tasks (user_id, title, description, completed)
VALUES ($1, $2, $3, FALSE)
RETURNING *;
```

**SQLModel:**
```python
task = Task(
    user_id=user_id,
    title=title,
    description=description,
    completed=False
)
session.add(task)
session.commit()
session.refresh(task)
```

**Update task:**
```sql
UPDATE tasks
SET title = $1, description = $2, updated_at = CURRENT_TIMESTAMP
WHERE id = $3 AND user_id = $4
RETURNING *;
```

**SQLModel:**
```python
task = session.get(Task, task_id)
if task and task.user_id == user_id:
    task.title = new_title
    task.description = new_description
    session.add(task)
    session.commit()
    session.refresh(task)
```

**Toggle completion:**
```sql
UPDATE tasks
SET completed = NOT completed, updated_at = CURRENT_TIMESTAMP
WHERE id = $1 AND user_id = $2
RETURNING *;
```

**SQLModel:**
```python
task = session.get(Task, task_id)
if task and task.user_id == user_id:
    task.completed = not task.completed
    session.add(task)
    session.commit()
    session.refresh(task)
```

**Delete task:**
```sql
DELETE FROM tasks
WHERE id = $1 AND user_id = $2
RETURNING id, title;
```

**SQLModel:**
```python
task = session.get(Task, task_id)
if task and task.user_id == user_id:
    session.delete(task)
    session.commit()
```

---

## 6. Performance Considerations

### 6.1 Index Strategy

**Primary Indexes:**
- `users.id` (PRIMARY KEY) - Clustered index for fast user lookup
- `tasks.id` (PRIMARY KEY) - Clustered index for fast task lookup

**Secondary Indexes:**
- `users.email` - Fast lookup during sign in (most common query)
- `tasks.user_id` - Fast filtering by user (every task query)
- `tasks.completed` - Fast filtering by status
- `tasks.created_at` - Fast sorting by date
- `tasks.(user_id, completed)` - Composite index for common query pattern

**Index Usage:**
- List tasks: Uses `idx_tasks_user_id` + `idx_tasks_created_at`
- Filter by status: Uses `idx_tasks_user_completed`
- Sign in: Uses `idx_users_email`

### 6.2 Query Optimization

**Connection Pooling:**
- Pool size: 5 connections
- Max overflow: 10 connections
- Total max: 15 concurrent connections
- Reuse connections for better performance

**Prepared Statements:**
- SQLModel/SQLAlchemy uses prepared statements by default
- Prevents SQL injection
- Better performance for repeated queries

**Batch Operations:**
- Use `session.add_all()` for multiple inserts
- Use bulk update operations when possible
- Commit once per transaction

**Avoid N+1 Queries:**
- Use eager loading with `selectinload()` or `joinedload()`
- Example: Load user with tasks in single query

```python
from sqlmodel import select
from sqlalchemy.orm import selectinload

user = session.exec(
    select(User)
    .where(User.id == user_id)
    .options(selectinload(User.tasks))
).first()
```

---

## 7. Data Migration Strategy

### 7.1 Initial Schema Creation

**Using SQLModel:**
```python
from sqlmodel import SQLModel, create_engine

engine = create_engine(DATABASE_URL)

# Create all tables
SQLModel.metadata.create_all(engine)
```

**Using SQL Script:**
```sql
-- Create users table
CREATE TABLE users (...);
CREATE INDEX idx_users_email ON users(email);
CREATE TRIGGER update_users_updated_at ...;

-- Create tasks table
CREATE TABLE tasks (...);
CREATE INDEX idx_tasks_user_id ON tasks(user_id);
CREATE INDEX idx_tasks_completed ON tasks(completed);
CREATE INDEX idx_tasks_created_at ON tasks(created_at DESC);
CREATE INDEX idx_tasks_user_completed ON tasks(user_id, completed);
CREATE TRIGGER update_tasks_updated_at ...;
```

### 7.2 Schema Migrations

**Using Alembic (recommended for production):**
```bash
# Initialize Alembic
alembic init alembic

# Create migration
alembic revision --autogenerate -m "Initial schema"

# Apply migration
alembic upgrade head

# Rollback migration
alembic downgrade -1
```

**Migration File Example:**
```python
# alembic/versions/001_initial_schema.py

def upgrade():
    op.create_table(
        'users',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('email', sa.String(255), nullable=False),
        # ... other columns
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('email')
    )
    op.create_index('idx_users_email', 'users', ['email'])

    op.create_table(
        'tasks',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.UUID(), nullable=False),
        # ... other columns
        sa.PrimaryKeyConstraint('id'),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE')
    )
    op.create_index('idx_tasks_user_id', 'tasks', ['user_id'])
    # ... other indexes

def downgrade():
    op.drop_table('tasks')
    op.drop_table('users')
```

### 7.3 Data Migration from Phase I

**Export Phase I JSON data:**
```python
import json

with open('phase-1/tasks.json', 'r') as f:
    phase1_data = json.load(f)

tasks = phase1_data['tasks']
```

**Import to PostgreSQL:**
```python
from sqlmodel import Session, create_engine
from app.models import User, Task
from datetime import datetime

engine = create_engine(DATABASE_URL)

with Session(engine) as session:
    # Create test user
    user = User(
        email="test@example.com",
        name="Test User",
        password_hash="$2b$10$..."  # bcrypt hash
    )
    session.add(user)
    session.commit()
    session.refresh(user)

    # Import tasks
    for task_data in tasks:
        task = Task(
            user_id=user.id,
            title=task_data['title'],
            description=task_data.get('description', ''),
            completed=task_data.get('completed', False),
            created_at=datetime.fromisoformat(task_data['created_at'])
        )
        session.add(task)

    session.commit()
```

---

## 8. Backup and Recovery

### 8.1 Backup Strategy

**Neon Automatic Backups:**
- Point-in-time recovery (PITR)
- Retention: 7 days (free tier)
- Automatic daily backups

**Manual Backup:**
```bash
# Export database to SQL file
pg_dump $DATABASE_URL > backup.sql

# Export specific table
pg_dump $DATABASE_URL -t tasks > tasks_backup.sql
```

### 8.2 Recovery Strategy

**Restore from Neon Backup:**
- Use Neon console to restore to specific point in time
- Creates new branch with restored data

**Restore from SQL File:**
```bash
# Restore entire database
psql $DATABASE_URL < backup.sql

# Restore specific table
psql $DATABASE_URL < tasks_backup.sql
```

---

## 9. Security Considerations

### 9.1 SQL Injection Prevention

**Use Parameterized Queries:**
```python
# GOOD - Parameterized query (SQLModel)
task = session.exec(
    select(Task).where(Task.id == task_id)
).first()

# BAD - String concatenation (vulnerable to SQL injection)
query = f"SELECT * FROM tasks WHERE id = {task_id}"
```

**SQLModel/SQLAlchemy Protection:**
- All queries use parameterized statements by default
- Automatic escaping of user input
- No raw SQL string concatenation

### 9.2 Data Access Control

**Row-Level Security:**
- Always filter by `user_id` in queries
- Verify ownership before mutations
- Enforce at application level (not database level for simplicity)

**Example:**
```python
# Always include user_id in WHERE clause
task = session.exec(
    select(Task)
    .where(Task.id == task_id, Task.user_id == user_id)
).first()

if not task:
    raise NotFoundError("Task not found")
```

### 9.3 Password Security

**Never Query Passwords:**
```python
# GOOD - Only query password_hash for verification
user = session.exec(
    select(User).where(User.email == email)
).first()

if user and bcrypt.checkpw(password.encode(), user.password_hash.encode()):
    # Valid credentials
    pass

# BAD - Never return password_hash to client
# Never log password_hash
```

---

## 10. Monitoring and Maintenance

### 10.1 Query Performance Monitoring

**Slow Query Log:**
- Enable in Neon console
- Monitor queries > 100ms
- Optimize with indexes

**Query Analysis:**
```sql
-- Explain query plan
EXPLAIN ANALYZE
SELECT * FROM tasks
WHERE user_id = '...'
ORDER BY created_at DESC;
```

### 10.2 Index Maintenance

**Check Index Usage:**
```sql
-- View index usage statistics
SELECT
    schemaname,
    tablename,
    indexname,
    idx_scan,
    idx_tup_read,
    idx_tup_fetch
FROM pg_stat_user_indexes
WHERE schemaname = 'public';
```

**Rebuild Indexes (if needed):**
```sql
REINDEX TABLE tasks;
REINDEX TABLE users;
```

### 10.3 Database Statistics

**Table Statistics:**
```sql
-- View table sizes
SELECT
    tablename,
    pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) AS size
FROM pg_tables
WHERE schemaname = 'public';

-- View row counts
SELECT
    'users' as table_name,
    COUNT(*) as row_count
FROM users
UNION ALL
SELECT
    'tasks' as table_name,
    COUNT(*) as row_count
FROM tasks;
```

---

## 11. Testing Strategy

### 11.1 Database Testing

**Test Database Setup:**
```python
import pytest
from sqlmodel import create_engine, Session, SQLModel

@pytest.fixture
def test_db():
    """Create test database"""
    engine = create_engine("sqlite:///:memory:")
    SQLModel.metadata.create_all(engine)
    yield engine
    SQLModel.metadata.drop_all(engine)

@pytest.fixture
def session(test_db):
    """Create database session"""
    with Session(test_db) as session:
        yield session
```

**Test Data Integrity:**
```python
def test_user_email_unique(session):
    """Test email uniqueness constraint"""
    user1 = User(email="test@example.com", password_hash="hash1")
    session.add(user1)
    session.commit()

    user2 = User(email="test@example.com", password_hash="hash2")
    session.add(user2)

    with pytest.raises(IntegrityError):
        session.commit()

def test_task_cascade_delete(session):
    """Test cascade delete when user is deleted"""
    user = User(email="test@example.com", password_hash="hash")
    session.add(user)
    session.commit()

    task = Task(user_id=user.id, title="Test Task")
    session.add(task)
    session.commit()

    session.delete(user)
    session.commit()

    # Task should be deleted
    assert session.get(Task, task.id) is None
```

---

## 12. Summary

### 12.1 Schema Overview

| Table | Rows (Est.) | Size (Est.) | Indexes | Relationships |
|-------|-------------|-------------|---------|---------------|
| users | 100-1000 | < 1 MB | 1 | 1:N → tasks |
| tasks | 1000-10000 | < 10 MB | 4 | N:1 → users |

### 12.2 Key Constraints

- User emails must be unique
- Tasks must have valid user_id
- Cascade delete: user deletion removes all tasks
- Timestamps automatically managed
- Password hashes never exposed

### 12.3 Performance Targets

- Query response time: < 100ms
- Connection pool: 5-15 connections
- Index coverage: 100% of common queries
- Backup frequency: Daily (automatic)

---

**Status:** Complete
**Last Updated:** 2026-02-08
**Version:** 1.0
