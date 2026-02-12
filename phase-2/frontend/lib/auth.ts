import type { User } from "./types";

/**
 * Get authentication token from localStorage
 */
export async function getAuthToken(): Promise<string | null> {
  if (typeof window === "undefined") return null;

  try {
    return localStorage.getItem("auth_token");
  } catch (error) {
    console.error("Failed to get auth token:", error);
    return null;
  }
}

/**
 * Get current user from localStorage
 */
export async function getCurrentUser(): Promise<User | null> {
  if (typeof window === "undefined") return null;

  try {
    const userStr = localStorage.getItem("user");
    if (!userStr) return null;
    return JSON.parse(userStr);
  } catch (error) {
    console.error("Failed to get current user:", error);
    return null;
  }
}

/**
 * Check if user is authenticated
 */
export async function isAuthenticated(): Promise<boolean> {
  const token = await getAuthToken();
  return token !== null;
}

/**
 * Sign out user by clearing localStorage
 */
export async function signOut(): Promise<void> {
  if (typeof window === "undefined") return;

  try {
    localStorage.removeItem("auth_token");
    localStorage.removeItem("user");
  } catch (error) {
    console.error("Failed to sign out:", error);
    throw error;
  }
}
