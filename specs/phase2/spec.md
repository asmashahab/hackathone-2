# Phase II Specification: Todo Full-Stack Web Application

**Project:** Evolution of Todo - Hackathon II
**Phase:** Phase II - Full-Stack Web Application
**Date:** 2026-02-08
**Status:** Draft
**Points:** 150
**Due Date:** December 14, 2025

---

## 1. Overview

### 1.1 Purpose

Transform the Phase I console application into a modern, multi-user web application with persistent database storage, user authentication, and a responsive web interface.

### 1.2 Scope

**In Scope:**
- All 5 Basic Level features from Phase I (Add, View, Update, Delete, Mark Complete)
- User authentication (signup/signin)
- Multi-user support with data isolation
- RESTful API backend
- Responsive web frontend
- PostgreSQL database persistence
- Cloud deployment

**Out of Scope:**
- Intermediate features (priorities, tags, search, filter, sort)
- Advanced features (recurring tasks, reminders)
- Real-time collaboration
- Mobile native apps
- Offline support

### 1.3 Success Criteria

- ✅ All 5 basic features working in web interface
- ✅ User authentication functional
- ✅ Multi-user data isolation enforced
- ✅ Deployed on Vercel (frontend) and cloud (backend)
- ✅ Database persisting data correctly
- ✅ Responsive UI working on desktop and mobile
- ✅ All API endpoints secured with JWT
- ✅ Demo video under 90 seconds

---

## 2. Functional Requirements

### FR-1: User Authentication

**Description:** Users must be able to create accounts and sign in to access their personal todo lists.

**User Stories:**
- As a new user, I can sign up with email and password
- As a returning user, I can sign in with my credentials
- As a signed-in user, I can sign out
- As a user, I only see my own tasks (not other users' tasks)

**Acceptance Criteria:**
1. Sign up form accepts email and password
2. Email validation enforced (valid email format)
3. Password validation enforced (minimum 8 characters)
4. Duplicate email registration prevented
5. Sign in validates credentials
6. Invalid credentials show error message
7. Successful sign in redirects to task list
8. Sign out clears session and redirects to sign in
9. JWT token issued on successful authentication
10. JWT token expires after 7 days
11. Protected routes redirect to sign in if not authenticated

**Data Model:**
```typescript
User {
  id: string (UUID, primary key)
  email: string (unique, not null)
  name: string (nullable)
  password_hash: string (not null)
  created_at: timestamp
  updated_at: timestamp
}
```

**Validation Rules:**
- Email: Valid email format, max 255 characters
- Password: Minimum 8 characters, max 128 characters
- Name: Max 100 characters (optional)

**Error Handling:**
- Email already exists → "Email already registered"
- Invalid email format → "Please enter a valid email"
- Password too short → "Password must be at least 8 characters"
- Invalid credentials → "Invalid email or password"
- Session expired → Redirect to sign in with message

---

### FR-2: Add Task (Web Version)

**Description:** Authenticated users can create new tasks through a web form.

**User Stories:**
- As a signed-in user, I can add a new task with a title
- As a signed-in user, I can optionally add a description
- As a signed-in user, I see my new task appear immediately in the list

**Acceptance Criteria:**
1. Add task form visible on main page
2. Title input field required
3. Description input field optional
4. Submit button creates task via API
5. Success shows task in list immediately
6. Form clears after successful submission
7. Validation errors displayed inline
8. Task associated with authenticated user
9. Loading state shown during API call
10. Error state shown if API fails

**API Endpoint:**
```
POST /api/{user_id}/tasks
Authorization: Bearer <jwt_token>

Request Body:
{
  "title": "string (required, 1-200 chars)",
  "description": "string (optional, max 1000 chars)"
}

Response (201 Created):
{
  "id": 1,
  "user_id": "uuid",
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false,
  "created_at": "2026-02-08T10:30:00Z",
  "updated_at": "2026-02-08T10:30:00Z"
}
```

**Validation Rules:**
- Title: Required, 1-200 characters after trimming
- Description: Optional, max 1000 characters
- User must be authenticated
- User ID in URL must match JWT token user ID

**Error Handling:**
- Title empty → "Title is required"
- Title too long → "Title must be 200 characters or less"
- Description too long → "Description must be 1000 characters or less"
- Unauthorized → 401 with "Authentication required"
- User ID mismatch → 403 with "Forbidden"

---

### FR-3: View Tasks (Web Version)

**Description:** Authenticated users can view all their tasks in a responsive web interface.

**User Stories:**
- As a signed-in user, I can see all my tasks
- As a signed-in user, I can see task status (pending/completed)
- As a signed-in user, I can see task descriptions
- As a signed-in user, I see a summary of my tasks

**Acceptance Criteria:**
1. Task list displays all user's tasks
2. Each task shows: ID, title, description, status
3. Status shown with visual indicator (checkbox or icon)
4. Tasks sorted by creation date (newest first)
5. Empty state shown when no tasks exist
6. Summary shows: total tasks, completed count, pending count
7. Responsive layout works on mobile and desktop
8. Loading state shown while fetching
9. Error state shown if fetch fails
10. Only authenticated user's tasks displayed

**API Endpoint:**
```
GET /api/{user_id}/tasks
Authorization: Bearer <jwt_token>

Response (200 OK):
{
  "tasks": [
    {
      "id": 1,
      "user_id": "uuid",
      "title": "Buy groceries",
      "description": "Milk, eggs, bread",
      "completed": false,
      "created_at": "2026-02-08T10:30:00Z",
      "updated_at": "2026-02-08T10:30:00Z"
    }
  ],
  "summary": {
    "total": 10,
    "completed": 3,
    "pending": 7
  }
}
```

**UI Requirements:**
- Responsive grid/list layout
- Clear visual distinction between completed and pending
- Readable typography
- Accessible (ARIA labels, keyboard navigation)
- Mobile-friendly touch targets

**Error Handling:**
- Unauthorized → Redirect to sign in
- User ID mismatch → 403 Forbidden
- Network error → Show retry button
- Empty state → "No tasks yet. Add your first task!"

---

### FR-4: Update Task (Web Version)

**Description:** Authenticated users can edit task title and/or description through a web form.

**User Stories:**
- As a signed-in user, I can edit a task's title
- As a signed-in user, I can edit a task's description
- As a signed-in user, I can update both fields at once
- As a signed-in user, I see my changes reflected immediately

**Acceptance Criteria:**
1. Edit button/icon visible on each task
2. Click edit opens edit form (modal or inline)
3. Form pre-populated with current values
4. Title field required
5. Description field optional
6. Save button updates task via API
7. Cancel button discards changes
8. Success updates task in list immediately
9. Validation errors displayed inline
10. Only task owner can edit

**API Endpoint:**
```
PUT /api/{user_id}/tasks/{task_id}
Authorization: Bearer <jwt_token>

Request Body:
{
  "title": "string (optional)",
  "description": "string (optional)"
}

Response (200 OK):
{
  "id": 1,
  "user_id": "uuid",
  "title": "Updated title",
  "description": "Updated description",
  "completed": false,
  "created_at": "2026-02-08T10:30:00Z",
  "updated_at": "2026-02-08T11:00:00Z"
}
```

**Validation Rules:**
- At least one field must be provided
- Title: 1-200 characters if provided
- Description: Max 1000 characters if provided
- User must own the task
- Task must exist

**Error Handling:**
- No fields provided → "Please provide at least one field to update"
- Title empty → "Title cannot be empty"
- Title too long → "Title must be 200 characters or less"
- Description too long → "Description must be 1000 characters or less"
- Task not found → 404 "Task not found"
- Not task owner → 403 "Forbidden"

---

### FR-5: Delete Task (Web Version)

**Description:** Authenticated users can permanently delete tasks through the web interface.

**User Stories:**
- As a signed-in user, I can delete a task
- As a signed-in user, I see confirmation before deletion
- As a signed-in user, I see the task removed immediately after deletion

**Acceptance Criteria:**
1. Delete button/icon visible on each task
2. Click delete shows confirmation dialog
3. Confirm deletes task via API
4. Cancel closes dialog without deleting
5. Success removes task from list immediately
6. Deleted task ID never reused
7. Only task owner can delete
8. Loading state shown during deletion
9. Error state shown if deletion fails

**API Endpoint:**
```
DELETE /api/{user_id}/tasks/{task_id}
Authorization: Bearer <jwt_token>

Response (200 OK):
{
  "message": "Task deleted successfully",
  "deleted_task": {
    "id": 1,
    "title": "Deleted task title"
  }
}
```

**UI Requirements:**
- Confirmation dialog with task title
- Clear "Delete" and "Cancel" buttons
- Destructive action styling (red/warning color)
- Accessible dialog (focus trap, ESC to close)

**Error Handling:**
- Task not found → 404 "Task not found"
- Not task owner → 403 "Forbidden"
- Network error → Show retry option
- Unauthorized → Redirect to sign in

---

### FR-6: Mark Complete (Web Version)

**Description:** Authenticated users can toggle task completion status through the web interface.

**User Stories:**
- As a signed-in user, I can mark a task as complete
- As a signed-in user, I can mark a completed task as incomplete
- As a signed-in user, I see the status change immediately

**Acceptance Criteria:**
1. Checkbox or toggle button visible on each task
2. Click toggles completion status via API
3. Visual feedback shows status change immediately
4. Completed tasks styled differently (strikethrough, dimmed, etc.)
5. Can toggle multiple times
6. Only task owner can toggle status
7. Loading state shown during toggle
8. Error state shown if toggle fails

**API Endpoint:**
```
PATCH /api/{user_id}/tasks/{task_id}/complete
Authorization: Bearer <jwt_token>

Response (200 OK):
{
  "id": 1,
  "user_id": "uuid",
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": true,
  "created_at": "2026-02-08T10:30:00Z",
  "updated_at": "2026-02-08T11:30:00Z"
}
```

**UI Requirements:**
- Clear visual distinction between completed and pending
- Smooth transition animation
- Accessible (keyboard operable, screen reader friendly)
- Optimistic UI update (update immediately, rollback on error)

**Error Handling:**
- Task not found → 404 "Task not found"
- Not task owner → 403 "Forbidden"
- Network error → Rollback UI change, show error
- Unauthorized → Redirect to sign in

---

## 3. Non-Functional Requirements

### NFR-1: Performance

- Page load time < 2 seconds on 3G connection
- API response time < 500ms for CRUD operations
- Database query time < 100ms
- Frontend bundle size < 500KB (gzipped)

### NFR-2: Security

- All passwords hashed with bcrypt (cost factor 10)
- JWT tokens signed with HS256 algorithm
- HTTPS enforced in production
- CORS configured to allow only frontend domain
- SQL injection prevention via parameterized queries
- XSS prevention via input sanitization
- CSRF protection via SameSite cookies

### NFR-3: Scalability

- Support 100 concurrent users
- Database connection pooling
- Stateless API (horizontal scaling ready)
- CDN for static assets

### NFR-4: Reliability

- 99% uptime target
- Graceful error handling (no crashes)
- Database transactions for data consistency
- Automatic retry for transient failures

### NFR-5: Usability

- Responsive design (mobile, tablet, desktop)
- Accessible (WCAG 2.1 Level AA)
- Intuitive UI (no training required)
- Clear error messages
- Loading states for all async operations

### NFR-6: Maintainability

- Clean code following PEP 8 (Python) and ESLint (TypeScript)
- Type hints throughout (Python and TypeScript)
- Comprehensive docstrings
- Modular architecture
- Environment-based configuration

---

## 4. Data Model

### 4.1 Database Schema

**users table** (managed by Better Auth)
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

**tasks table**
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

### 4.2 Data Relationships

- One user has many tasks (1:N)
- Tasks belong to one user
- Cascade delete: Deleting user deletes all their tasks

### 4.3 Data Constraints

- User email must be unique
- Task title cannot be null
- Task must have valid user_id (foreign key constraint)
- Completed defaults to false
- Timestamps auto-managed by database

---

## 5. API Specification

### 5.1 Base URL

- Development: `http://localhost:8000`
- Production: `https://api.yourdomain.com`

### 5.2 Authentication

All endpoints (except auth endpoints) require JWT token:
```
Authorization: Bearer <jwt_token>
```

### 5.3 Endpoints Summary

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/api/auth/signup` | Create new user | No |
| POST | `/api/auth/signin` | Sign in user | No |
| POST | `/api/auth/signout` | Sign out user | Yes |
| GET | `/api/{user_id}/tasks` | List all tasks | Yes |
| POST | `/api/{user_id}/tasks` | Create task | Yes |
| GET | `/api/{user_id}/tasks/{id}` | Get task details | Yes |
| PUT | `/api/{user_id}/tasks/{id}` | Update task | Yes |
| DELETE | `/api/{user_id}/tasks/{id}` | Delete task | Yes |
| PATCH | `/api/{user_id}/tasks/{id}/complete` | Toggle completion | Yes |

### 5.4 Error Response Format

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

### 5.5 HTTP Status Codes

- 200 OK - Successful GET, PUT, PATCH, DELETE
- 201 Created - Successful POST
- 400 Bad Request - Validation error
- 401 Unauthorized - Missing or invalid JWT
- 403 Forbidden - User ID mismatch
- 404 Not Found - Resource not found
- 500 Internal Server Error - Server error

---

## 6. UI/UX Requirements

### 6.1 Pages

1. **Sign Up Page** (`/signup`)
   - Email input
   - Password input
   - Name input (optional)
   - Sign up button
   - Link to sign in page

2. **Sign In Page** (`/signin`)
   - Email input
   - Password input
   - Sign in button
   - Link to sign up page

3. **Task List Page** (`/tasks`)
   - Header with user name and sign out button
   - Add task form (title, description, submit)
   - Task list (all user's tasks)
   - Summary statistics
   - Empty state

4. **404 Page** (`/404`)
   - Not found message
   - Link to home

### 6.2 Components

1. **TaskCard**
   - Title display
   - Description display
   - Completion checkbox
   - Edit button
   - Delete button

2. **TaskForm**
   - Title input
   - Description textarea
   - Submit button
   - Cancel button (for edit mode)

3. **Header**
   - App logo/title
   - User name
   - Sign out button

4. **EmptyState**
   - Icon
   - Message
   - Call to action

5. **LoadingSpinner**
   - Centered spinner
   - Loading message

6. **ErrorMessage**
   - Error icon
   - Error text
   - Retry button (optional)

### 6.3 Design System

**Colors:**
- Primary: #3B82F6 (blue)
- Success: #10B981 (green)
- Error: #EF4444 (red)
- Warning: #F59E0B (amber)
- Neutral: #6B7280 (gray)

**Typography:**
- Font family: Inter, system-ui, sans-serif
- Heading: 24px, 600 weight
- Body: 16px, 400 weight
- Small: 14px, 400 weight

**Spacing:**
- Base unit: 4px
- Small: 8px
- Medium: 16px
- Large: 24px
- XLarge: 32px

**Breakpoints:**
- Mobile: < 640px
- Tablet: 640px - 1024px
- Desktop: > 1024px

---

## 7. Deployment Requirements

### 7.1 Frontend (Vercel)

- Deploy Next.js app to Vercel
- Environment variables configured
- Custom domain (optional)
- HTTPS enabled
- CDN enabled

### 7.2 Backend (Cloud)

- Deploy FastAPI to cloud platform (Railway, Render, or similar)
- Environment variables configured
- HTTPS enabled
- CORS configured for frontend domain

### 7.3 Database (Neon)

- Neon Serverless PostgreSQL
- Connection pooling enabled
- Backups enabled
- SSL connection required

### 7.4 Environment Variables

**Frontend (.env.local):**
```
NEXT_PUBLIC_API_URL=https://api.yourdomain.com
BETTER_AUTH_SECRET=your-secret-key
BETTER_AUTH_URL=https://yourdomain.com
```

**Backend (.env):**
```
DATABASE_URL=postgresql://user:pass@host/db
BETTER_AUTH_SECRET=your-secret-key
CORS_ORIGINS=https://yourdomain.com
JWT_ALGORITHM=HS256
JWT_EXPIRATION_DAYS=7
```

---

## 8. Testing Requirements

### 8.1 Manual Testing

- All 5 features tested in browser
- Authentication flow tested
- Multi-user isolation tested
- Responsive design tested on mobile and desktop
- Error handling tested
- Edge cases tested

### 8.2 Test Scenarios

1. **Authentication:**
   - Sign up with valid credentials
   - Sign up with duplicate email (should fail)
   - Sign in with valid credentials
   - Sign in with invalid credentials (should fail)
   - Access protected route without auth (should redirect)
   - Sign out and verify session cleared

2. **Add Task:**
   - Add task with title only
   - Add task with title and description
   - Add task with empty title (should fail)
   - Add task with title > 200 chars (should fail)
   - Add task with description > 1000 chars (should fail)

3. **View Tasks:**
   - View empty task list
   - View task list with multiple tasks
   - Verify only own tasks visible
   - Verify summary statistics correct

4. **Update Task:**
   - Update title only
   - Update description only
   - Update both fields
   - Update with empty title (should fail)
   - Update another user's task (should fail)

5. **Delete Task:**
   - Delete own task
   - Cancel deletion
   - Delete another user's task (should fail)
   - Verify task removed from list

6. **Mark Complete:**
   - Mark pending task as complete
   - Mark completed task as incomplete
   - Toggle multiple times
   - Mark another user's task (should fail)

---

## 9. Migration from Phase I

### 9.1 Data Migration

- Export Phase I JSON data
- Transform to SQL INSERT statements
- Import into PostgreSQL database
- Assign all tasks to test user

### 9.2 Code Reuse

- Reuse validation logic from Phase I
- Reuse business rules from Phase I
- Adapt data models for SQLModel
- Adapt error handling patterns

### 9.3 Architecture Evolution

| Aspect | Phase I | Phase II |
|--------|---------|----------|
| Interface | CLI | Web UI |
| Storage | JSON file | PostgreSQL |
| Users | Single | Multiple |
| Auth | None | JWT |
| Deployment | Local | Cloud |

---

## 10. Acceptance Criteria Summary

**Phase II is complete when:**

1. ✅ All 5 basic features working in web interface
2. ✅ User authentication (signup/signin/signout) functional
3. ✅ Multi-user support with data isolation
4. ✅ All API endpoints secured with JWT
5. ✅ Database persisting data correctly
6. ✅ Frontend deployed on Vercel
7. ✅ Backend deployed on cloud
8. ✅ Responsive UI working on mobile and desktop
9. ✅ All validation rules enforced
10. ✅ All error cases handled gracefully
11. ✅ Demo video recorded (< 90 seconds)
12. ✅ GitHub repository complete with specs
13. ✅ README with setup instructions
14. ✅ CLAUDE.md files for all components

---

## 11. References

- Phase I Specification: `../specs.md`
- Phase I Constitution: `../.specify/memory/constitution.md`
- Hackathon Requirements: `../../Hackathon II - Todo Spec-Driven Development.md`
- Better Auth Documentation: https://www.better-auth.com/docs
- Next.js Documentation: https://nextjs.org/docs
- FastAPI Documentation: https://fastapi.tiangolo.com
- SQLModel Documentation: https://sqlmodel.tiangolo.com
- Neon Documentation: https://neon.tech/docs

---

**Status:** Ready for Planning Phase
**Next Step:** Create `plan.md` with technical architecture and implementation approach
