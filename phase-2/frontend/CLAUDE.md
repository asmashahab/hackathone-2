# Claude Code Instructions - Frontend (Next.js)

**Project:** Todo Full-Stack Web Application - Phase II
**Component:** Next.js Frontend
**Framework:** Next.js 16+ with App Router
**Language:** TypeScript
**Status:** In Development

---

## Technology Stack

- **Framework:** Next.js 16+ (App Router)
- **Language:** TypeScript 5+
- **Styling:** Tailwind CSS 3+
- **Authentication:** Better Auth
- **HTTP Client:** Fetch API (native)
- **State Management:** React Hooks (useState, useEffect)
- **Form Handling:** React Hook Form (to be installed)
- **UI Components:** Headless UI (to be installed)
- **Package Manager:** npm

---

## Project Structure

```
frontend/
├── app/
│   ├── (auth)/              # Auth route group
│   │   ├── signin/
│   │   │   └── page.tsx     # Sign in page
│   │   └── signup/
│   │       └── page.tsx     # Sign up page
│   ├── (dashboard)/         # Dashboard route group
│   │   └── tasks/
│   │       └── page.tsx     # Tasks page (main app)
│   ├── layout.tsx           # Root layout
│   ├── page.tsx             # Home page
│   └── globals.css          # Global styles
├── components/
│   ├── auth/
│   │   ├── SignInForm.tsx   # Sign in form component
│   │   └── SignUpForm.tsx   # Sign up form component
│   ├── tasks/
│   │   ├── TaskCard.tsx     # Individual task display
│   │   ├── TaskForm.tsx     # Add/edit task form
│   │   ├── TaskList.tsx     # Task list container
│   │   └── TaskSummary.tsx  # Task statistics
│   ├── ui/
│   │   ├── Button.tsx       # Reusable button
│   │   ├── Input.tsx        # Reusable input
│   │   ├── Modal.tsx        # Modal dialog
│   │   └── Spinner.tsx      # Loading spinner
│   └── Header.tsx           # App header
├── lib/
│   ├── api.ts               # API client
│   ├── auth.ts              # Auth helpers
│   ├── types.ts             # TypeScript types
│   └── validation.ts        # Client-side validation
├── public/                  # Static assets
├── .env.local               # Environment variables (gitignored)
├── .env.example             # Environment template
├── next.config.js           # Next.js configuration
├── tailwind.config.js       # Tailwind configuration
├── tsconfig.json            # TypeScript configuration
└── package.json             # Dependencies
```

---

## Component Patterns

### Server Components vs Client Components

**Use Server Components (default) for:**
- Static content
- Data fetching
- SEO-important content
- Layout components
- Task list display (initial render)

**Use Client Components ('use client') for:**
- Interactive elements (forms, buttons with onClick)
- State management (useState, useReducer)
- Event handlers
- Browser APIs (localStorage, window)
- Real-time updates

**Example:**
```typescript
// Server Component (default)
export default async function TasksPage() {
  const tasks = await fetchTasks(); // Server-side fetch
  return <TaskList initialTasks={tasks} />;
}

// Client Component
'use client';
export function TaskForm() {
  const [title, setTitle] = useState('');
  // ... interactive logic
}
```

---

## API Client Usage

### API Client Structure

**Location:** `lib/api.ts`

**Pattern:**
```typescript
// lib/api.ts
const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL;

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
    const error = await response.json();
    throw new APIError(error.error.message, error.error.code, response.status);
  }

  return response.json();
}

export const api = {
  auth: {
    signUp: (data: SignUpRequest) => apiRequest('/api/auth/signup', {
      method: 'POST',
      body: JSON.stringify(data),
    }),
    signIn: (data: SignInRequest) => apiRequest('/api/auth/signin', {
      method: 'POST',
      body: JSON.stringify(data),
    }),
  },
  tasks: {
    list: (userId: string) => apiRequest(`/api/${userId}/tasks`),
    create: (userId: string, data: CreateTaskRequest) =>
      apiRequest(`/api/${userId}/tasks`, {
        method: 'POST',
        body: JSON.stringify(data),
      }),
    // ... other methods
  },
};
```

### Using the API Client

**In Server Components:**
```typescript
export default async function TasksPage() {
  const user = await getCurrentUser();
  const response = await api.tasks.list(user.id);
  return <TaskList tasks={response.tasks} />;
}
```

**In Client Components:**
```typescript
'use client';
export function TaskForm({ userId }: { userId: string }) {
  const [loading, setLoading] = useState(false);

  async function handleSubmit(data: CreateTaskRequest) {
    setLoading(true);
    try {
      await api.tasks.create(userId, data);
      // Success handling
    } catch (error) {
      // Error handling
    } finally {
      setLoading(false);
    }
  }
}
```

---

## Authentication Patterns

### Better Auth Setup

**Installation:**
```bash
npm install better-auth
```

**Configuration:** `lib/auth.ts`
```typescript
import { createAuth } from 'better-auth';

export const auth = createAuth({
  secret: process.env.BETTER_AUTH_SECRET!,
  database: {
    url: process.env.DATABASE_URL!,
  },
  jwt: {
    enabled: true,
    expiresIn: '7d',
  },
});

export async function getAuthToken(): Promise<string | null> {
  const session = await auth.getSession();
  return session?.token || null;
}

export async function getCurrentUser(): Promise<User | null> {
  const session = await auth.getSession();
  return session?.user || null;
}

export async function isAuthenticated(): Promise<boolean> {
  const token = await getAuthToken();
  return token !== null;
}
```

### Protected Routes

**Pattern:**
```typescript
// app/(dashboard)/tasks/page.tsx
export default async function TasksPage() {
  const user = await getCurrentUser();

  if (!user) {
    redirect('/signin');
  }

  // Render protected content
  return <TaskList userId={user.id} />;
}
```

### Sign In/Sign Up Forms

**Pattern:**
```typescript
'use client';
export function SignInForm() {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      const response = await api.auth.signIn({ email, password });
      // Store token in Better Auth session
      await auth.setSession(response);
      // Redirect to tasks
      window.location.href = '/tasks';
    } catch (error) {
      setError(error.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <form onSubmit={handleSubmit}>
      {/* Form fields */}
    </form>
  );
}
```

---

## Styling Guidelines

### Tailwind CSS Conventions

**Use Tailwind utility classes:**
```typescript
<button className="bg-blue-500 hover:bg-blue-600 text-white font-semibold py-2 px-4 rounded">
  Submit
</button>
```

**Responsive design:**
```typescript
<div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
  {/* Content */}
</div>
```

**Dark mode (if implemented):**
```typescript
<div className="bg-white dark:bg-gray-800 text-gray-900 dark:text-white">
  {/* Content */}
</div>
```

### Component Styling Pattern

**Reusable components with variants:**
```typescript
interface ButtonProps {
  variant?: 'primary' | 'secondary' | 'danger';
  children: React.ReactNode;
  onClick?: () => void;
}

export function Button({ variant = 'primary', children, onClick }: ButtonProps) {
  const baseClasses = 'font-semibold py-2 px-4 rounded transition';
  const variantClasses = {
    primary: 'bg-blue-500 hover:bg-blue-600 text-white',
    secondary: 'bg-gray-200 hover:bg-gray-300 text-gray-800',
    danger: 'bg-red-500 hover:bg-red-600 text-white',
  };

  return (
    <button
      className={`${baseClasses} ${variantClasses[variant]}`}
      onClick={onClick}
    >
      {children}
    </button>
  );
}
```

---

## State Management Patterns

### Local State (useState)

**For component-specific state:**
```typescript
'use client';
export function TaskForm() {
  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  // Component logic
}
```

### Optimistic UI Updates

**Pattern for better UX:**
```typescript
'use client';
export function TaskCard({ task }: { task: Task }) {
  const [completed, setCompleted] = useState(task.completed);

  async function handleToggle() {
    // Update UI immediately (optimistic)
    setCompleted(!completed);

    try {
      // Call API
      await api.tasks.toggleComplete(task.user_id, task.id);
    } catch (error) {
      // Rollback on error
      setCompleted(completed);
      alert('Failed to update task');
    }
  }

  return (
    <div>
      <input
        type="checkbox"
        checked={completed}
        onChange={handleToggle}
      />
      {/* Rest of task display */}
    </div>
  );
}
```

---

## Error Handling Patterns

### API Error Handling

**Custom Error Class:**
```typescript
// lib/api.ts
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

export async function handleAPIError(error: unknown): Promise<string> {
  if (error instanceof APIError) {
    switch (error.code) {
      case 'UNAUTHORIZED':
      case 'TOKEN_EXPIRED':
        await signOut();
        window.location.href = '/signin';
        return 'Session expired. Please sign in again.';
      case 'FORBIDDEN':
        return 'Access denied.';
      case 'NOT_FOUND':
        return 'Resource not found.';
      case 'VALIDATION_ERROR':
        return error.message;
      default:
        return 'An unexpected error occurred.';
    }
  }
  return 'Network error. Please try again.';
}
```

### Component Error Handling

**Pattern:**
```typescript
'use client';
export function TaskList({ userId }: { userId: string }) {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    async function fetchTasks() {
      try {
        setLoading(true);
        setError(null);
        const response = await api.tasks.list(userId);
        setTasks(response.tasks);
      } catch (error) {
        const message = await handleAPIError(error);
        setError(message);
      } finally {
        setLoading(false);
      }
    }

    fetchTasks();
  }, [userId]);

  if (loading) return <Spinner />;
  if (error) return <ErrorMessage message={error} />;
  if (tasks.length === 0) return <EmptyState />;

  return (
    <div>
      {tasks.map(task => <TaskCard key={task.id} task={task} />)}
    </div>
  );
}
```

---

## Validation Patterns

### Client-Side Validation

**Location:** `lib/validation.ts`

**Pattern:**
```typescript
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

export function validateEmail(email: string): string | null {
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

  if (!emailRegex.test(email)) {
    return 'Please enter a valid email';
  }

  return null;
}
```

**Usage in Forms:**
```typescript
'use client';
export function TaskForm() {
  const [title, setTitle] = useState('');
  const [titleError, setTitleError] = useState<string | null>(null);

  function handleTitleChange(value: string) {
    setTitle(value);
    setTitleError(validateTitle(value));
  }

  function handleSubmit(e: React.FormEvent) {
    e.preventDefault();

    const error = validateTitle(title);
    if (error) {
      setTitleError(error);
      return;
    }

    // Submit form
  }

  return (
    <form onSubmit={handleSubmit}>
      <input
        value={title}
        onChange={(e) => handleTitleChange(e.target.value)}
      />
      {titleError && <p className="text-red-500">{titleError}</p>}
    </form>
  );
}
```

---

## TypeScript Types

### Type Definitions

**Location:** `lib/types.ts`

**Pattern:**
```typescript
export interface User {
  id: string;
  email: string;
  name: string | null;
  created_at: string;
}

export interface Task {
  id: number;
  user_id: string;
  title: string;
  description: string;
  completed: boolean;
  created_at: string;
  updated_at: string;
}

export interface TaskSummary {
  total: number;
  completed: number;
  pending: number;
}

export interface CreateTaskRequest {
  title: string;
  description?: string;
}

export interface UpdateTaskRequest {
  title?: string;
  description?: string;
}
```

---

## Testing Guidelines

### Manual Testing Checklist

**Component Testing:**
- [ ] Component renders without errors
- [ ] Loading state displays correctly
- [ ] Error state displays correctly
- [ ] Empty state displays correctly
- [ ] Success state displays correctly

**Form Testing:**
- [ ] Form validation works
- [ ] Error messages display
- [ ] Submit button disabled during loading
- [ ] Form clears after successful submit

**Responsive Testing:**
- [ ] Mobile layout (< 640px)
- [ ] Tablet layout (640px - 1024px)
- [ ] Desktop layout (> 1024px)

---

## Common Tasks

### Adding a New Page

1. Create file in `app/` directory
2. Export default async function (Server Component) or 'use client' function (Client Component)
3. Add to navigation if needed

### Adding a New Component

1. Create file in `components/` directory
2. Define TypeScript interface for props
3. Implement component with proper typing
4. Export component

### Adding a New API Endpoint Call

1. Add method to `lib/api.ts`
2. Define request/response types in `lib/types.ts`
3. Use in components with proper error handling

---

## Environment Variables

**Required Variables:**
```
NEXT_PUBLIC_API_URL=http://localhost:8000
BETTER_AUTH_SECRET=your-secret-key-min-32-characters
BETTER_AUTH_URL=http://localhost:3000
DATABASE_URL=postgresql://user:password@host:5432/database
```

**Accessing in Code:**
```typescript
// Client-side (must start with NEXT_PUBLIC_)
const apiUrl = process.env.NEXT_PUBLIC_API_URL;

// Server-side (any variable)
const secret = process.env.BETTER_AUTH_SECRET;
```

---

## Troubleshooting

**Build errors:**
```bash
rm -rf .next node_modules
npm install
npm run build
```

**Type errors:**
```bash
npx tsc --noEmit
```

**Linting errors:**
```bash
npm run lint
```

---

## Resources

- **Next.js Docs:** https://nextjs.org/docs
- **TypeScript Docs:** https://www.typescriptlang.org/docs
- **Tailwind CSS Docs:** https://tailwindcss.com/docs
- **Better Auth Docs:** https://www.better-auth.com/docs
- **React Docs:** https://react.dev

---

**Status:** Project Setup Complete
**Next:** Implement authentication (Better Auth setup, signup/signin pages)
