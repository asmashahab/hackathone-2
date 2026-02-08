# Phase II API Contracts

**Project:** Evolution of Todo - Hackathon II
**Phase:** Phase II - Full-Stack Web Application
**Date:** 2026-02-08
**Status:** Final
**Purpose:** Define RESTful API contracts for all endpoints

---

## Overview

This document defines the complete API contract between frontend and backend, including all endpoints, request/response formats, status codes, and error handling.

**Base URL:**
- Development: `http://localhost:8000`
- Production: `https://api.yourdomain.com`

**Authentication:**
All endpoints (except auth endpoints) require JWT token in Authorization header:
```
Authorization: Bearer <jwt_token>
```

---

## 1. Authentication Endpoints

### 1.1 Sign Up

**Endpoint:** `POST /api/auth/signup`

**Description:** Create a new user account

**Authentication:** Not required

**Request Headers:**
```
Content-Type: application/json
```

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securepassword123",
  "name": "John Doe"  // optional
}
```

**Request Validation:**
- `email`: Required, valid email format, max 255 characters
- `password`: Required, min 8 characters, max 128 characters
- `name`: Optional, max 100 characters

**Success Response (201 Created):**
```json
{
  "user": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "email": "user@example.com",
    "name": "John Doe",
    "created_at": "2026-02-08T10:30:00Z"
  },
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

**Error Responses:**

**400 Bad Request - Invalid Email:**
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Please enter a valid email",
    "details": {
      "field": "email",
      "constraint": "format"
    }
  }
}
```

**400 Bad Request - Password Too Short:**
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Password must be at least 8 characters",
    "details": {
      "field": "password",
      "constraint": "min_length"
    }
  }
}
```

**400 Bad Request - Email Already Exists:**
```json
{
  "error": {
    "code": "EMAIL_EXISTS",
    "message": "Email already registered",
    "details": {
      "field": "email"
    }
  }
}
```

---

### 1.2 Sign In

**Endpoint:** `POST /api/auth/signin`

**Description:** Authenticate user and receive JWT token

**Authentication:** Not required

**Request Headers:**
```
Content-Type: application/json
```

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securepassword123"
}
```

**Request Validation:**
- `email`: Required, valid email format
- `password`: Required, not empty

**Success Response (200 OK):**
```json
{
  "user": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "email": "user@example.com",
    "name": "John Doe",
    "created_at": "2026-02-08T10:30:00Z"
  },
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

**Error Responses:**

**401 Unauthorized - Invalid Credentials:**
```json
{
  "error": {
    "code": "INVALID_CREDENTIALS",
    "message": "Invalid email or password",
    "details": {}
  }
}
```

**400 Bad Request - Missing Fields:**
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Email and password are required",
    "details": {
      "fields": ["email", "password"]
    }
  }
}
```

---

### 1.3 Sign Out

**Endpoint:** `POST /api/auth/signout`

**Description:** Sign out user (client-side token removal)

**Authentication:** Required

**Request Headers:**
```
Authorization: Bearer <jwt_token>
```

**Request Body:** None

**Success Response (200 OK):**
```json
{
  "message": "Signed out successfully"
}
```

**Error Responses:**

**401 Unauthorized - Missing Token:**
```json
{
  "error": {
    "code": "UNAUTHORIZED",
    "message": "Authentication required",
    "details": {}
  }
}
```

---

## 2. Task Endpoints

### 2.1 List Tasks

**Endpoint:** `GET /api/{user_id}/tasks`

**Description:** Get all tasks for authenticated user

**Authentication:** Required

**Request Headers:**
```
Authorization: Bearer <jwt_token>
```

**Path Parameters:**
- `user_id`: UUID of the user (must match JWT token user_id)

**Query Parameters:** None

**Success Response (200 OK):**
```json
{
  "tasks": [
    {
      "id": 1,
      "user_id": "550e8400-e29b-41d4-a716-446655440000",
      "title": "Buy groceries",
      "description": "Milk, eggs, bread",
      "completed": false,
      "created_at": "2026-02-08T10:30:00Z",
      "updated_at": "2026-02-08T10:30:00Z"
    },
    {
      "id": 2,
      "user_id": "550e8400-e29b-41d4-a716-446655440000",
      "title": "Complete project",
      "description": "Finish Phase II implementation",
      "completed": true,
      "created_at": "2026-02-08T09:00:00Z",
      "updated_at": "2026-02-08T11:00:00Z"
    }
  ],
  "summary": {
    "total": 2,
    "completed": 1,
    "pending": 1
  }
}
```

**Empty State Response (200 OK):**
```json
{
  "tasks": [],
  "summary": {
    "total": 0,
    "completed": 0,
    "pending": 0
  }
}
```

**Error Responses:**

**401 Unauthorized - Missing Token:**
```json
{
  "error": {
    "code": "UNAUTHORIZED",
    "message": "Authentication required",
    "details": {}
  }
}
```

**403 Forbidden - User ID Mismatch:**
```json
{
  "error": {
    "code": "FORBIDDEN",
    "message": "Access denied",
    "details": {
      "reason": "user_id_mismatch"
    }
  }
}
```

---

### 2.2 Create Task

**Endpoint:** `POST /api/{user_id}/tasks`

**Description:** Create a new task for authenticated user

**Authentication:** Required

**Request Headers:**
```
Authorization: Bearer <jwt_token>
Content-Type: application/json
```

**Path Parameters:**
- `user_id`: UUID of the user (must match JWT token user_id)

**Request Body:**
```json
{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread"  // optional
}
```

**Request Validation:**
- `title`: Required, 1-200 characters after trimming
- `description`: Optional, max 1000 characters

**Success Response (201 Created):**
```json
{
  "id": 1,
  "user_id": "550e8400-e29b-41d4-a716-446655440000",
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false,
  "created_at": "2026-02-08T10:30:00Z",
  "updated_at": "2026-02-08T10:30:00Z"
}
```

**Error Responses:**

**400 Bad Request - Title Empty:**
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

**400 Bad Request - Title Too Long:**
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Title must be 200 characters or less",
    "details": {
      "field": "title",
      "constraint": "max_length",
      "max": 200
    }
  }
}
```

**400 Bad Request - Description Too Long:**
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Description must be 1000 characters or less",
    "details": {
      "field": "description",
      "constraint": "max_length",
      "max": 1000
    }
  }
}
```

**403 Forbidden - User ID Mismatch:**
```json
{
  "error": {
    "code": "FORBIDDEN",
    "message": "Access denied",
    "details": {
      "reason": "user_id_mismatch"
    }
  }
}
```

---

### 2.3 Get Task

**Endpoint:** `GET /api/{user_id}/tasks/{task_id}`

**Description:** Get a specific task by ID

**Authentication:** Required

**Request Headers:**
```
Authorization: Bearer <jwt_token>
```

**Path Parameters:**
- `user_id`: UUID of the user (must match JWT token user_id)
- `task_id`: Integer ID of the task

**Success Response (200 OK):**
```json
{
  "id": 1,
  "user_id": "550e8400-e29b-41d4-a716-446655440000",
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false,
  "created_at": "2026-02-08T10:30:00Z",
  "updated_at": "2026-02-08T10:30:00Z"
}
```

**Error Responses:**

**404 Not Found - Task Not Found:**
```json
{
  "error": {
    "code": "NOT_FOUND",
    "message": "Task not found",
    "details": {
      "task_id": 1
    }
  }
}
```

**403 Forbidden - Not Task Owner:**
```json
{
  "error": {
    "code": "FORBIDDEN",
    "message": "Access denied",
    "details": {
      "reason": "not_task_owner"
    }
  }
}
```

---

### 2.4 Update Task

**Endpoint:** `PUT /api/{user_id}/tasks/{task_id}`

**Description:** Update task title and/or description

**Authentication:** Required

**Request Headers:**
```
Authorization: Bearer <jwt_token>
Content-Type: application/json
```

**Path Parameters:**
- `user_id`: UUID of the user (must match JWT token user_id)
- `task_id`: Integer ID of the task

**Request Body:**
```json
{
  "title": "Buy groceries and supplies",  // optional
  "description": "Milk, eggs, bread, and cleaning supplies"  // optional
}
```

**Request Validation:**
- At least one field must be provided
- `title`: If provided, 1-200 characters after trimming
- `description`: If provided, max 1000 characters

**Success Response (200 OK):**
```json
{
  "id": 1,
  "user_id": "550e8400-e29b-41d4-a716-446655440000",
  "title": "Buy groceries and supplies",
  "description": "Milk, eggs, bread, and cleaning supplies",
  "completed": false,
  "created_at": "2026-02-08T10:30:00Z",
  "updated_at": "2026-02-08T11:00:00Z"
}
```

**Error Responses:**

**400 Bad Request - No Fields Provided:**
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Please provide at least one field to update",
    "details": {
      "fields": ["title", "description"]
    }
  }
}
```

**400 Bad Request - Title Empty:**
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Title cannot be empty",
    "details": {
      "field": "title",
      "constraint": "not_empty"
    }
  }
}
```

**404 Not Found - Task Not Found:**
```json
{
  "error": {
    "code": "NOT_FOUND",
    "message": "Task not found",
    "details": {
      "task_id": 1
    }
  }
}
```

**403 Forbidden - Not Task Owner:**
```json
{
  "error": {
    "code": "FORBIDDEN",
    "message": "Access denied",
    "details": {
      "reason": "not_task_owner"
    }
  }
}
```

---

### 2.5 Delete Task

**Endpoint:** `DELETE /api/{user_id}/tasks/{task_id}`

**Description:** Permanently delete a task

**Authentication:** Required

**Request Headers:**
```
Authorization: Bearer <jwt_token>
```

**Path Parameters:**
- `user_id`: UUID of the user (must match JWT token user_id)
- `task_id`: Integer ID of the task

**Success Response (200 OK):**
```json
{
  "message": "Task deleted successfully",
  "deleted_task": {
    "id": 1,
    "title": "Buy groceries"
  }
}
```

**Error Responses:**

**404 Not Found - Task Not Found:**
```json
{
  "error": {
    "code": "NOT_FOUND",
    "message": "Task not found",
    "details": {
      "task_id": 1
    }
  }
}
```

**403 Forbidden - Not Task Owner:**
```json
{
  "error": {
    "code": "FORBIDDEN",
    "message": "Access denied",
    "details": {
      "reason": "not_task_owner"
    }
  }
}
```

---

### 2.6 Toggle Task Completion

**Endpoint:** `PATCH /api/{user_id}/tasks/{task_id}/complete`

**Description:** Toggle task completion status (pending ↔ completed)

**Authentication:** Required

**Request Headers:**
```
Authorization: Bearer <jwt_token>
```

**Path Parameters:**
- `user_id`: UUID of the user (must match JWT token user_id)
- `task_id`: Integer ID of the task

**Request Body:** None

**Success Response (200 OK):**
```json
{
  "id": 1,
  "user_id": "550e8400-e29b-41d4-a716-446655440000",
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": true,
  "created_at": "2026-02-08T10:30:00Z",
  "updated_at": "2026-02-08T11:30:00Z"
}
```

**Error Responses:**

**404 Not Found - Task Not Found:**
```json
{
  "error": {
    "code": "NOT_FOUND",
    "message": "Task not found",
    "details": {
      "task_id": 1
    }
  }
}
```

**403 Forbidden - Not Task Owner:**
```json
{
  "error": {
    "code": "FORBIDDEN",
    "message": "Access denied",
    "details": {
      "reason": "not_task_owner"
    }
  }
}
```

---

## 3. Common Error Responses

### 3.1 Authentication Errors

**401 Unauthorized - Missing Token:**
```json
{
  "error": {
    "code": "UNAUTHORIZED",
    "message": "Authentication required",
    "details": {}
  }
}
```

**401 Unauthorized - Invalid Token:**
```json
{
  "error": {
    "code": "INVALID_TOKEN",
    "message": "Invalid authentication token",
    "details": {}
  }
}
```

**401 Unauthorized - Expired Token:**
```json
{
  "error": {
    "code": "TOKEN_EXPIRED",
    "message": "Authentication token has expired",
    "details": {
      "expired_at": "2026-02-01T10:30:00Z"
    }
  }
}
```

---

### 3.2 Authorization Errors

**403 Forbidden - User ID Mismatch:**
```json
{
  "error": {
    "code": "FORBIDDEN",
    "message": "Access denied",
    "details": {
      "reason": "user_id_mismatch"
    }
  }
}
```

**403 Forbidden - Not Resource Owner:**
```json
{
  "error": {
    "code": "FORBIDDEN",
    "message": "Access denied",
    "details": {
      "reason": "not_resource_owner"
    }
  }
}
```

---

### 3.3 Server Errors

**500 Internal Server Error:**
```json
{
  "error": {
    "code": "INTERNAL_ERROR",
    "message": "An unexpected error occurred",
    "details": {
      "request_id": "req_123456789"
    }
  }
}
```

**503 Service Unavailable:**
```json
{
  "error": {
    "code": "SERVICE_UNAVAILABLE",
    "message": "Service temporarily unavailable",
    "details": {
      "retry_after": 60
    }
  }
}
```

---

## 4. HTTP Status Codes

| Status Code | Meaning | Usage |
|-------------|---------|-------|
| **200 OK** | Success | GET, PUT, PATCH, DELETE successful |
| **201 Created** | Resource created | POST successful |
| **400 Bad Request** | Invalid input | Validation errors |
| **401 Unauthorized** | Authentication required | Missing/invalid token |
| **403 Forbidden** | Access denied | User ID mismatch, not resource owner |
| **404 Not Found** | Resource not found | Task/user doesn't exist |
| **500 Internal Server Error** | Server error | Unexpected errors |
| **503 Service Unavailable** | Service down | Temporary outage |

---

## 5. Request/Response Headers

### 5.1 Common Request Headers

```
Authorization: Bearer <jwt_token>
Content-Type: application/json
Accept: application/json
```

### 5.2 Common Response Headers

```
Content-Type: application/json
X-Request-ID: req_123456789
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1609459200
```

---

## 6. Rate Limiting

**Limits:**
- Authentication endpoints: 10 requests per minute per IP
- Task endpoints: 100 requests per minute per user

**Headers:**
```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1609459200
```

**Error Response (429 Too Many Requests):**
```json
{
  "error": {
    "code": "RATE_LIMIT_EXCEEDED",
    "message": "Too many requests",
    "details": {
      "retry_after": 60
    }
  }
}
```

---

## 7. CORS Configuration

**Allowed Origins:**
- Development: `http://localhost:3000`
- Production: `https://yourdomain.vercel.app`

**Allowed Methods:**
```
GET, POST, PUT, PATCH, DELETE, OPTIONS
```

**Allowed Headers:**
```
Authorization, Content-Type, Accept
```

**Exposed Headers:**
```
X-Request-ID, X-RateLimit-Limit, X-RateLimit-Remaining, X-RateLimit-Reset
```

---

## 8. Versioning

**Current Version:** v1

**Version Strategy:** URL-based versioning (future)
- Current: `/api/...`
- Future: `/api/v2/...`

**Deprecation Policy:**
- 6 months notice before deprecation
- Maintain old version for 12 months after deprecation notice

---

## 9. Testing

### 9.1 Example cURL Commands

**Sign Up:**
```bash
curl -X POST http://localhost:8000/api/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"password123","name":"John Doe"}'
```

**Sign In:**
```bash
curl -X POST http://localhost:8000/api/auth/signin \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"password123"}'
```

**List Tasks:**
```bash
curl -X GET http://localhost:8000/api/550e8400-e29b-41d4-a716-446655440000/tasks \
  -H "Authorization: Bearer <jwt_token>"
```

**Create Task:**
```bash
curl -X POST http://localhost:8000/api/550e8400-e29b-41d4-a716-446655440000/tasks \
  -H "Authorization: Bearer <jwt_token>" \
  -H "Content-Type: application/json" \
  -d '{"title":"Buy groceries","description":"Milk, eggs, bread"}'
```

**Update Task:**
```bash
curl -X PUT http://localhost:8000/api/550e8400-e29b-41d4-a716-446655440000/tasks/1 \
  -H "Authorization: Bearer <jwt_token>" \
  -H "Content-Type: application/json" \
  -d '{"title":"Buy groceries and supplies"}'
```

**Delete Task:**
```bash
curl -X DELETE http://localhost:8000/api/550e8400-e29b-41d4-a716-446655440000/tasks/1 \
  -H "Authorization: Bearer <jwt_token>"
```

**Toggle Complete:**
```bash
curl -X PATCH http://localhost:8000/api/550e8400-e29b-41d4-a716-446655440000/tasks/1/complete \
  -H "Authorization: Bearer <jwt_token>"
```

---

## 10. OpenAPI/Swagger Documentation

**Swagger UI URL:**
- Development: `http://localhost:8000/docs`
- Production: `https://api.yourdomain.com/docs`

**OpenAPI JSON:**
- Development: `http://localhost:8000/openapi.json`
- Production: `https://api.yourdomain.com/openapi.json`

---

**Status:** Complete
**Last Updated:** 2026-02-08
**Version:** 1.0
