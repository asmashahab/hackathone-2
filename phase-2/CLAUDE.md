# Claude Code Instructions - Phase II: Todo Full-Stack Web Application

**Project:** Evolution of Todo - Hackathon II
**Phase:** Phase II - Full-Stack Web Application
**Development Method:** Spec-Driven Development
**Status:** In Development

---

## Project Overview

This is Phase II of the "Evolution of Todo" hackathon project. It transforms the Phase I console application into a modern, multi-user web application with persistent database storage, user authentication, and a responsive web interface.

**Key Features:**
- User authentication (signup/signin/signout with JWT)
- All 5 CRUD operations (Add, View, Update, Delete, Mark Complete)
- Multi-user support with data isolation
- RESTful API backend
- Responsive web frontend
- PostgreSQL database persistence

**Key Constraint:** All code must be generated via Spec-Driven Development. No manual coding allowed.

---

## Monorepo Structure

```
phase-2/
├── frontend/              # Next.js 16+ application
│   ├── app/              # Next.js App Router
│   ├── components/       # React components
│   ├── lib/              # Utilities (API client, auth, types)
│   ├── public/           # Static assets
│   ├── .env.local        # Environment variables (gitignored)
│   ├── .env.example      # Environment template
│   ├── CLAUDE.md         # Frontend-specific instructions
│   └── package.json      # Dependencies
├── backend/              # FastAPI application
│   ├── app/              # Application code
│   │   ├── models/       # SQLModel database models
│   │   ├── routes/       # API route handlers
│   │   ├── services/     # Business logic
│   │   └── utils/        # Utilities (JWT, validators)
│   ├── main.py           # FastAPI entry point
│   ├── .env              # Environment variables (gitignored)
│   ├── .env.example      # Environment template
│   ├── CLAUDE.md         # Backend-specific instructions
│   └── pyproject.toml    # UV dependencies
├── CLAUDE.md             # This file (root instructions)
└── README.md             # Project documentation
```

---

## Technology Stack

### Frontend
- **Framework:** Next.js 16+ (App Router)
- **Language:** TypeScript
- **Styling:** Tailwind CSS
- **Authentication:** Better Auth
- **HTTP Client:** Fetch API
- **Package Manager:** npm

### Backend
- **Framework:** FastAPI
- **Language:** Python 3.13+
- **ORM:** SQLModel
- **Database:** Neon Serverless PostgreSQL
- **Authentication:** JWT (python-jose)
- **Password Hashing:** bcrypt (passlib)
- **Package Manager:** UV

### Infrastructure
- **Frontend Hosting:** Vercel
- **Backend Hosting:** Railway or Render
- **Database:** Neon Serverless PostgreSQL

---

## Development Workflow

### Starting Development Servers

**Frontend (Next.js):**
```bash
cd frontend
npm run dev
# Runs on http://localhost:3000
```

**Backend (FastAPI):**
```bash
cd backend
uv run uvicorn main:app --reload
# Runs on http://localhost:8000
# API docs: http://localhost:8000/docs
```

### Environment Setup

1. **Frontend Environment Variables:**
   - Copy `.env.example` to `.env.local`
   - Update `NEXT_PUBLIC_API_URL` (default: http://localhost:8000)
   - Update `BETTER_AUTH_SECRET` (min 32 characters)
   - Update `DATABASE_URL` (Neon PostgreSQL connection string)

2. **Backend Environment Variables:**
   - Copy `.env.example` to `.env`
   - Update `DATABASE_URL` (Neon PostgreSQL connection string)
   - Update `BETTER_AUTH_SECRET` (same as frontend)
   - Update `CORS_ORIGINS` if needed

### Database Setup

1. Create Neon account at https://neon.tech
2. Create new project and database
3. Copy connection string to both frontend and backend `.env` files
4. Run database migrations (when implemented)

---

## Architecture

### System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Next.js Frontend                          │
│  - React Server Components + Client Components              │
│  - Better Auth (JWT)                                         │
│  - API Client (lib/api.ts)                                   │
└──────────────────┬──────────────────────────────────────────┘
                   │
                   │ HTTPS + JSON + JWT
                   │
┌──────────────────▼──────────────────────────────────────────┐
│                    FastAPI Backend                           │
│  - JWT Middleware                                            │
│  - RESTful API Endpoints                                     │
│  - 4-Layer Architecture                                      │
└──────────────────┬──────────────────────────────────────────┘
                   │
                   │ SQLModel ORM
                   │
┌──────────────────▼──────────────────────────────────────────┐
│              Neon Serverless PostgreSQL                      │
│  - users table                                               │
│  - tasks table                                               │
└─────────────────────────────────────────────────────────────┘
```

### Backend 4-Layer Architecture

1. **Routes Layer** (`app/routes/`) - HTTP request handling, validation
2. **Services Layer** (`app/services/`) - Business logic, orchestration
3. **Models Layer** (`app/models/`) - SQLModel definitions, data validation
4. **Database Layer** - PostgreSQL via SQLModel/SQLAlchemy

---

## API Endpoints

### Authentication
- `POST /api/auth/signup` - Create new user
- `POST /api/auth/signin` - Sign in and get JWT token
- `POST /api/auth/signout` - Sign out

### Tasks (all require JWT authentication)
- `GET /api/{user_id}/tasks` - List all tasks for user
- `POST /api/{user_id}/tasks` - Create new task
- `GET /api/{user_id}/tasks/{id}` - Get task details
- `PUT /api/{user_id}/tasks/{id}` - Update task
- `DELETE /api/{user_id}/tasks/{id}` - Delete task
- `PATCH /api/{user_id}/tasks/{id}/complete` - Toggle completion

**Authentication:** All task endpoints require `Authorization: Bearer <jwt_token>` header

---

## Key Design Decisions

### Authentication Strategy
- **JWT tokens** for stateless authentication
- **Better Auth** on frontend for session management
- **JWT verification** on backend for API security
- **User isolation** enforced at database query level

### Data Model
- **User ID:** UUID (globally unique, not predictable)
- **Task ID:** Auto-increment integer (human-readable, sequential)
- **Cascade Delete:** Deleting user deletes all their tasks
- **Timestamps:** Both created_at and updated_at for audit trail

### Security
- **Password Hashing:** bcrypt with cost factor 10
- **CORS:** Specific origins only (no wildcard)
- **HTTPS:** Required in production
- **User Isolation:** Every query filters by user_id

### Performance
- **Connection Pooling:** Database connections reused
- **Server Components:** Reduce client-side JavaScript
- **Optimistic UI:** Update UI before API response
- **Indexes:** On user_id, completed, created_at

---

## Specifications Reference

All specifications are located in `../../specs/phase2/`:

- **spec.md** - Functional requirements (WHAT to build)
- **plan.md** - Technical architecture (HOW to build)
- **tasks.md** - Implementation breakdown (35 atomic tasks)
- **research.md** - Design decisions and alternatives
- **contracts/api-contracts.md** - RESTful API contracts
- **contracts/frontend-backend-contracts.md** - Interface contracts
- **contracts/database-contracts.md** - Database schema

**Always refer to specifications before implementing features.**

---

## Implementation Guidelines

### Spec-Driven Development Rules

1. **No Manual Coding:** All code must be generated from specifications
2. **Specifications First:** Update specs before implementing
3. **Follow Architecture:** Maintain 4-layer backend, component structure frontend
4. **Type Safety:** Use TypeScript (frontend) and type hints (backend) throughout
5. **Error Handling:** Use consistent error patterns from contracts
6. **Testing:** Test after each phase, not just at the end

### Code Quality Standards

**Frontend:**
- Use TypeScript for all files
- Follow Next.js App Router conventions
- Use Server Components by default, Client Components only when needed
- Implement optimistic UI updates for better UX
- Handle loading and error states
- Use Tailwind CSS for styling

**Backend:**
- Use type hints for all functions
- Write docstrings for all public functions
- Follow 4-layer architecture strictly
- Validate all inputs with Pydantic
- Return consistent error responses
- Use async/await throughout

### Git Workflow

1. Commit after completing each phase
2. Write descriptive commit messages
3. Include "Co-Authored-By: Claude Sonnet 4.5 <noreply@anthropic.com>"
4. Create PHRs (Prompt History Records) for major work

---

## Testing Strategy

### Manual Testing Checklist

**Authentication:**
- [ ] Sign up with valid credentials
- [ ] Sign up with duplicate email (should fail)
- [ ] Sign in with valid credentials
- [ ] Sign in with invalid credentials (should fail)
- [ ] Access protected route without auth (should redirect)
- [ ] Sign out

**Task Operations:**
- [ ] Add task with title only
- [ ] Add task with title and description
- [ ] View all tasks
- [ ] Update task title
- [ ] Update task description
- [ ] Delete task
- [ ] Mark task as complete
- [ ] Mark task as incomplete

**Multi-User Isolation:**
- [ ] Create two users
- [ ] Verify user A cannot see user B's tasks
- [ ] Verify user A cannot edit user B's tasks

**Responsive Design:**
- [ ] Test on mobile (< 640px)
- [ ] Test on tablet (640px - 1024px)
- [ ] Test on desktop (> 1024px)

---

## Troubleshooting

### Frontend Issues

**Port already in use:**
```bash
# Kill process on port 3000
npx kill-port 3000
```

**Dependencies not installing:**
```bash
rm -rf node_modules package-lock.json
npm install
```

**Environment variables not loading:**
- Ensure file is named `.env.local` (not `.env`)
- Restart dev server after changing .env files
- Check variables start with `NEXT_PUBLIC_` for client-side access

### Backend Issues

**Port already in use:**
```bash
# Kill process on port 8000
npx kill-port 8000
```

**UV not found:**
```bash
# Install UV
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Database connection errors:**
- Verify DATABASE_URL is correct
- Check Neon database is running
- Verify network connectivity

**Import errors:**
```bash
# Reinstall dependencies
cd backend
uv sync
```

---

## Next Steps

### Current Phase: Project Setup (Tasks 1-7)

**Completed:**
- [x] Task 1: Create Monorepo Structure
- [x] Task 2: Initialize Next.js Frontend
- [x] Task 3: Initialize FastAPI Backend
- [ ] Task 4: Set Up Neon Database (requires manual setup)
- [x] Task 5: Configure Environment Variables
- [x] Task 6: Create CLAUDE.md Files (in progress)
- [ ] Task 7: Set Up Git Repository

**Next Phase: Authentication (Tasks 8-14)**
- Install Better Auth
- Create signup/signin pages
- Implement JWT generation and verification
- Create auth routes
- Test authentication flow

---

## Resources

- **Phase II Specifications:** `../../specs/phase2/`
- **Phase I Implementation:** `../../phase-1/` (reference for business logic)
- **Next.js Docs:** https://nextjs.org/docs
- **FastAPI Docs:** https://fastapi.tiangolo.com
- **SQLModel Docs:** https://sqlmodel.tiangolo.com
- **Better Auth Docs:** https://www.better-auth.com/docs
- **Neon Docs:** https://neon.tech/docs

---

**For detailed frontend instructions, see:** `frontend/CLAUDE.md`
**For detailed backend instructions, see:** `backend/CLAUDE.md`

**Status:** Project Setup Phase (5/7 tasks complete)
**Next:** Complete Neon database setup, commit initial setup, begin authentication implementation
