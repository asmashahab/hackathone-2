// Client-side validation functions

export function validateTitle(title: string): string | null {
  const trimmed = title.trim();

  if (trimmed.length === 0) {
    return "Title is required";
  }

  if (trimmed.length > 200) {
    return "Title must be 200 characters or less";
  }

  return null;
}

export function validateDescription(description: string): string | null {
  if (description.length > 1000) {
    return "Description must be 1000 characters or less";
  }

  return null;
}

export function validateEmail(email: string): string | null {
  const trimmed = email.trim();

  if (trimmed.length === 0) {
    return "Email is required";
  }

  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  if (!emailRegex.test(trimmed)) {
    return "Please enter a valid email address";
  }

  if (trimmed.length > 255) {
    return "Email must be 255 characters or less";
  }

  return null;
}

export function validatePassword(password: string): string | null {
  if (password.length === 0) {
    return "Password is required";
  }

  if (password.length < 8) {
    return "Password must be at least 8 characters";
  }

  if (password.length > 128) {
    return "Password must be 128 characters or less";
  }

  return null;
}

export function validateName(name: string): string | null {
  if (name.length > 100) {
    return "Name must be 100 characters or less";
  }

  return null;
}
