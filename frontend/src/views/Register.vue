<template>
  <div class="min-h-screen">
    <AppNavbar />
    <div class="flex items-center justify-center bg-cover bg-center relative" style="background-image: url('https://images.unsplash.com/photo-1511497584788-876760111969?w=1920&q=80'); min-height: calc(100vh - 4rem);">
    <div class="absolute inset-0 bg-gradient-to-br from-primary-900/70 to-primary-600/70"></div>
    <div class="card max-w-md w-full mx-4 relative z-10">
      <div class="text-center mb-8">
        <h1 class="text-3xl font-bold text-gray-900 mb-2">新規登録</h1>
        <p class="text-gray-600">アカウントを作成してください</p>
      </div>

      <form @submit.prevent="handleSubmit" class="space-y-6">
        <div v-if="error" class="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-lg">
          {{ error }}
        </div>

        <div>
          <label class="label">お名前</label>
          <input
            v-model="fullName"
            type="text"
            required
            class="input-field"
            placeholder="山田 太郎"
          />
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
            minlength="6"
            class="input-field"
            placeholder="••••••••"
          />
        </div>

        <div>
          <label class="label">ユーザータイプ</label>
          <div class="grid grid-cols-2 gap-4">
            <button
              type="button"
              @click="role = 'student'"
              :class="[
                'p-4 rounded-lg border-2 transition-all duration-200',
                role === 'student'
                  ? 'border-primary-600 bg-primary-50'
                  : 'border-gray-300 hover:border-gray-400'
              ]"
            >
              <div class="text-lg font-semibold mb-2 text-gray-700">留学生</div>
              <div class="text-sm text-gray-500">Student</div>
            </button>
            <button
              type="button"
              @click="role = 'host'"
              :class="[
                'p-4 rounded-lg border-2 transition-all duration-200',
                role === 'host'
                  ? 'border-primary-600 bg-primary-50'
                  : 'border-gray-300 hover:border-gray-400'
              ]"
            >
              <div class="text-lg font-semibold mb-2 text-gray-700">ホスト</div>
              <div class="text-sm text-gray-500">Host Family</div>
            </button>
          </div>
        </div>

        <button
          type="submit"
          :disabled="loading"
          class="btn-primary w-full"
        >
          {{ loading ? '登録中...' : '登録する' }}
        </button>
      </form>

      <div class="mt-6 text-center">
        <p class="text-gray-600">
          既にアカウントをお持ちの方は
          <router-link to="/login" class="text-primary-600 hover:text-primary-700 font-medium">
            ログイン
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

const fullName = ref('');
const email = ref('');
const password = ref('');
const role = ref<'student' | 'host'>('student');
const loading = ref(false);
const error = ref('');

const handleSubmit = async () => {
  try {
    loading.value = true;
    error.value = '';
    await authStore.register(email.value, password.value, fullName.value, role.value);
    // 登録後、自動的にログイン
    await authStore.login(email.value, password.value);
    router.push('/');
  } catch (err: any) {
    error.value = err.response?.data?.detail || '登録に失敗しました';
  } finally {
    loading.value = false;
  }
};
</script>
