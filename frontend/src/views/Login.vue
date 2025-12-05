<template>
  <div class="min-h-screen">
    <AppNavbar />
    <div class="flex items-center justify-center bg-cover bg-center relative" style="background-image: url('https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=1920&q=80'); min-height: calc(100vh - 4rem);">
    <div class="absolute inset-0 bg-gradient-to-br from-primary-900/70 to-primary-600/70"></div>
    <div class="card max-w-md w-full mx-4 relative z-10">
      <div class="text-center mb-8">
        <h1 class="text-3xl font-bold text-gray-900 mb-2">ログイン</h1>
        <p class="text-gray-600">アカウントにログインしてください</p>
      </div>

      <form @submit.prevent="handleSubmit" class="space-y-6">
        <div v-if="error" class="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-lg">
          {{ error }}
        </div>

        <div>
          <label class="label">メールアドレス</label>
          <input
            v-model="email"
            type="email"
            required
            class="input-field"
            placeholder="your@email.com"
          />
        </div>

        <div>
          <label class="label">パスワード</label>
          <input
            v-model="password"
            type="password"
            required
            class="input-field"
            placeholder="••••••••"
          />
        </div>

        <button
          type="submit"
          :disabled="loading"
          class="btn-primary w-full"
        >
          {{ loading ? 'ログイン中...' : 'ログイン' }}
        </button>
      </form>

      <div class="mt-6 text-center">
        <p class="text-gray-600">
          アカウントをお持ちでない方は
          <router-link to="/register" class="text-primary-600 hover:text-primary-700 font-medium">
            新規登録
          </router-link>
        </p>
      </div>
    </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import { useAuthStore } from '../stores/auth';
import AppNavbar from '../components/AppNavbar.vue';

const router = useRouter();
const authStore = useAuthStore();

const email = ref('');
const password = ref('');
const loading = ref(false);
const error = ref('');

const handleSubmit = async () => {
  try {
    loading.value = true;
    error.value = '';
    await authStore.login(email.value, password.value);
    router.push('/');
  } catch (err: any) {
    error.value = err.response?.data?.detail || 'ログインに失敗しました';
  } finally {
    loading.value = false;
  }
};
</script>
