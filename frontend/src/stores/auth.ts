import { defineStore } from 'pinia';
import { ref, computed } from 'vue';
import { authApi, type User } from '../api/auth';

export const useAuthStore = defineStore('auth', () => {
  const user = ref<User | null>(null);
  const loading = ref(false);
  const error = ref<string | null>(null);

  const isAuthenticated = computed(() => !!user.value);
  const isStudent = computed(() => user.value?.role === 'student');
  const isHost = computed(() => user.value?.role === 'host');

  async function login(email: string, password: string) {
    try {
      loading.value = true;
      error.value = null;
      await authApi.login(email, password);
      await fetchCurrentUser();
    } catch (err: any) {
      error.value = err.response?.data?.detail || 'ログインに失敗しました';
      throw err;
    } finally {
      loading.value = false;
    }
  }

  async function register(email: string, password: string, fullName: string, role: 'student' | 'host') {
    try {
      loading.value = true;
      error.value = null;
      await authApi.register({
        email,
        password,
        full_name: fullName,
        role,
      });
    } catch (err: any) {
      error.value = err.response?.data?.detail || '登録に失敗しました';
      throw err;
    } finally {
      loading.value = false;
    }
  }

  async function fetchCurrentUser() {
    try {
      user.value = await authApi.getCurrentUser();
    } catch (err) {
      user.value = null;
      throw err;
    }
  }

  function logout() {
    authApi.logout();
    user.value = null;
  }

  async function checkAuth() {
    const token = localStorage.getItem('access_token');
    if (token) {
      try {
        await fetchCurrentUser();
      } catch (err) {
        logout();
      }
    }
  }

  return {
    user,
    loading,
    error,
    isAuthenticated,
    isStudent,
    isHost,
    login,
    register,
    logout,
    fetchCurrentUser,
    checkAuth,
  };
});
