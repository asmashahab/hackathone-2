import { getAuthToken } from "./auth";
import type {
  SignUpRequest,
  SignInRequest,
  AuthResponse,
  CreateTaskRequest,
  UpdateTaskRequest,
  TaskListResponse,
  Task,
  APIErrorResponse,
} from "./types";

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export class APIError extends Error {
  constructor(
    message: string,
    public code: string,
    public status: number,
    public details?: Record<string, any>
  ) {
    super(message);
    this.name = "APIError";
  }
}

async function apiRequest<T>(
  endpoint: string,
  options: RequestInit = {}
): Promise<T> {
  const token = await getAuthToken();

  const headers: HeadersInit = {
    "Content-Type": "application/json",
    ...options.headers,
  };

  if (token) {
    headers["Authorization"] = `Bearer ${token}`;
  }

  const response = await fetch(`${API_BASE_URL}${endpoint}`, {
    ...options,
    headers,
  });

  if (!response.ok) {
    try {
      const error: APIErrorResponse = await response.json();
      throw new APIError(
        error.error.message,
        error.error.code,
        response.status,
        error.error.details
      );
    } catch (e) {
      if (e instanceof APIError) throw e;
      throw new APIError(
        "An unexpected error occurred",
        "UNKNOWN_ERROR",
        response.status
      );
    }
  }

  return response.json();
}

export const api = {
  auth: {
    signUp: (data: SignUpRequest) =>
      apiRequest<AuthResponse>("/api/auth/signup", {
        method: "POST",
        body: JSON.stringify(data),
      }),

    signIn: (data: SignInRequest) =>
      apiRequest<AuthResponse>("/api/auth/signin", {
        method: "POST",
        body: JSON.stringify(data),
      }),

    signOut: () =>
      apiRequest<{ message: string }>("/api/auth/signout", {
        method: "POST",
      }),
  },

  tasks: {
    list: (userId: string) =>
      apiRequest<TaskListResponse>(`/api/${userId}/tasks`),

    create: (userId: string, data: CreateTaskRequest) =>
      apiRequest<Task>(`/api/${userId}/tasks`, {
        method: "POST",
        body: JSON.stringify(data),
      }),

    get: (userId: string, taskId: number) =>
      apiRequest<Task>(`/api/${userId}/tasks/${taskId}`),

    update: (userId: string, taskId: number, data: UpdateTaskRequest) =>
      apiRequest<Task>(`/api/${userId}/tasks/${taskId}`, {
        method: "PUT",
        body: JSON.stringify(data),
      }),

    delete: (userId: string, taskId: number) =>
      apiRequest<{ message: string }>(`/api/${userId}/tasks/${taskId}`, {
        method: "DELETE",
      }),

    toggleComplete: (userId: string, taskId: number) =>
      apiRequest<Task>(`/api/${userId}/tasks/${taskId}/complete`, {
        method: "PATCH",
      }),
  },
};

export async function handleAPIError(error: unknown): Promise<string> {
  if (error instanceof APIError) {
    switch (error.code) {
      case "UNAUTHORIZED":
      case "TOKEN_EXPIRED":
        return "Session expired. Please sign in again.";
      case "FORBIDDEN":
        return "Access denied.";
      case "NOT_FOUND":
        return "Resource not found.";
      case "VALIDATION_ERROR":
        return error.message;
      default:
        return error.message || "An unexpected error occurred.";
    }
  }
  return "Network error. Please try again.";
}
