// lib/auth.ts
import { getCookie, setCookie, deleteCookie } from 'cookies-next';
import { API_BASE_URL } from './config';

// Authentication utility functions
export const authUtils = {
  // Store authentication token
  setToken(token: string) {
    setCookie('auth_token', token, {
      maxAge: 30 * 24 * 60 * 60, // 30 days
      sameSite: true,
      path: '/',
    });
  },

  // Get authentication token
  getToken(): string | undefined {
    return getCookie('auth_token')?.toString();
  },

  // Remove authentication token
  removeToken() {
    deleteCookie('auth_token');
  },

  // Check if user is authenticated
  isAuthenticated(): boolean {
    const token = this.getToken();
    return !!token;
  },

  // Get user info from token (basic decoding - in real app, verify with backend)
  getUserFromToken(): any | null {
    const token = this.getToken();
    if (!token) return null;

    try {
      const base64Url = token.split('.')[1];
      const base64 = base64Url.replace(/-/g, '+').replace(/_/g, '/');
      const jsonPayload = decodeURIComponent(
        atob(base64)
          .split('')
          .map((c) => '%' + ('00' + c.charCodeAt(0).toString(16)).slice(-2))
          .join('')
      );

      return JSON.parse(jsonPayload);
    } catch (error) {
      console.error('Error decoding token:', error);
      return null;
    }
  },

  // API call for user signup
  async signup(email: string, password: string, name: string): Promise<{ success: boolean; user?: any; token?: string; error?: string }> {
    try {
      const response = await fetch(`${API_BASE_URL}/auth/signup`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ email, password, name }),
      });

      const data = await response.json();

      if (response.ok) {
        // Store the token
        this.setToken(data.token);
        return { success: true, user: data.user, token: data.token };
      } else {
        return { success: false, error: data.error || 'Signup failed' };
      }
    } catch (error) {
      console.error('Signup error:', error);
      return { success: false, error: 'Network error during signup' };
    }
  },

  // API call for user login
  async login(email: string, password: string): Promise<{ success: boolean; user?: any; token?: string; error?: string }> {
    try {
      const response = await fetch(`${API_BASE_URL}/auth/signin`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ email, password }),
      });

      const data = await response.json();

      if (response.ok) {
        // Store the token
        this.setToken(data.token);
        return { success: true, user: data.user, token: data.token };
      } else {
        return { success: false, error: data.error || 'Login failed' };
      }
    } catch (error) {
      console.error('Login error:', error);
      return { success: false, error: 'Network error during login' };
    }
  },

  // API call for user logout
  async logout(): Promise<boolean> {
    try {
      const token = this.getToken();
      if (!token) {
        // No token, already logged out
        this.removeToken();
        return true;
      }

      const response = await fetch(`${API_BASE_URL}/auth/signout`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        }
      });

      // Remove token regardless of API response
      this.removeToken();

      return response.ok;
    } catch (error) {
      console.error('Logout error:', error);
      // Still remove the token locally even if API call fails
      this.removeToken();
      return true;
    }
  },

  // API call to get current user info
  async getCurrentUser(): Promise<{ success: boolean; user?: any; error?: string }> {
    try {
      const token = this.getToken();
      if (!token) {
        return { success: false, error: 'Not authenticated' };
      }

      const response = await fetch(`${API_BASE_URL}/auth/me`, {
        method: 'GET',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        }
      });

      const data = await response.json();

      if (response.ok) {
        return { success: true, user: data.user };
      } else {
        return { success: false, error: data.error || 'Failed to get user info' };
      }
    } catch (error) {
      console.error('Get user error:', error);
      return { success: false, error: 'Network error getting user info' };
    }
  }
};

// Export default for convenience
export default authUtils;