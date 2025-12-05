<template>
  <div class="min-h-screen">
    <!-- Hero Section with Background -->
    <div class="relative bg-cover bg-center bg-no-repeat min-h-screen" style="background-image: linear-gradient(rgba(0, 0, 0, 0.3), rgba(0, 0, 0, 0.3)), url('https://images.unsplash.com/photo-1441974231531-c6227db76b6e?w=1920&q=80');">
      <!-- Navigation -->
      <nav class="bg-white/95 backdrop-blur-sm shadow-sm">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div class="flex justify-between h-16 items-center">
            <router-link to="/" class="text-2xl font-bold text-primary-600">
              Homestay Match
            </router-link>
            
            <div class="flex items-center gap-4">
              <template v-if="authStore.isAuthenticated">
                <span class="text-sm text-gray-600">{{ authStore.user?.full_name }}</span>
                <button @click="handleLogout" class="btn-secondary">ログアウト</button>
              </template>
              <template v-else>
                <router-link to="/login" class="btn-secondary">ログイン</router-link>
                <router-link to="/register" class="btn-primary">新規登録</router-link>
              </template>
            </div>
          </div>
        </div>
      </nav>

      <!-- Hero Content -->
      <div class="flex items-center justify-center" style="min-height: calc(100vh - 4rem);">
        <div class="max-w-4xl mx-auto px-4 text-center">
          <h1 class="text-5xl md:text-6xl font-bold text-white mb-6 drop-shadow-2xl">
            留学生とホストファミリーを<br />AIでマッチング
          </h1>
          <p class="text-xl md:text-2xl text-white/95 mb-10 drop-shadow-lg">
            MBTI診断とAI会話で、あなたにぴったりのホームステイ先を見つけよう
          </p>
          
          <div v-if="authStore.isAuthenticated" class="flex gap-4 justify-center flex-wrap">
            <router-link 
              v-if="authStore.isStudent && !authStore.user?.mbti_type"
              to="/mbti-test" 
              class="btn-primary text-lg px-8 py-3 bg-white text-primary-600 hover:bg-gray-50 shadow-lg"
            >
              MBTI診断を受ける
            </router-link>
            <router-link 
              v-if="authStore.isStudent && authStore.user?.mbti_type"
              to="/host-search" 
              class="btn-primary text-lg px-8 py-3 bg-white text-primary-600 hover:bg-gray-50 shadow-lg"
            >
              ホストを探す
            </router-link>
            <router-link 
              v-if="authStore.isHost"
              to="/host/profile" 
              class="btn-primary text-lg px-8 py-3 bg-white text-primary-600 hover:bg-gray-50 shadow-lg"
            >
              プロフィール管理
            </router-link>
            <router-link 
              to="/my-matchings" 
              class="btn-secondary text-lg px-8 py-3 bg-white/90 hover:bg-white shadow-lg"
            >
              マッチング一覧
            </router-link>
          </div>
          <div v-else class="flex gap-4 justify-center">
            <router-link to="/register" class="btn-primary text-lg px-8 py-3 bg-white text-primary-600 hover:bg-gray-50 shadow-lg">
              今すぐ始める
            </router-link>
          </div>
        </div>
      </div>
    </div>

    <!-- Features Section -->
    <div class="bg-gradient-to-b from-white to-gray-50 py-20">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <h2 class="text-3xl font-bold text-center text-gray-900 mb-12">マッチングの流れ</h2>
        <div class="grid md:grid-cols-3 gap-8">
          <div class="card text-center hover:shadow-xl transition-shadow">
            <div class="w-20 h-20 bg-primary-100 rounded-full flex items-center justify-center mx-auto mb-6">
              <span class="text-3xl font-bold text-primary-700">1</span>
            </div>
            <h3 class="text-xl font-semibold mb-3">MBTI診断</h3>
            <p class="text-gray-600">
              簡単な質問に答えて、あなたの性格タイプを診断
            </p>
          </div>
          
          <div class="card text-center hover:shadow-xl transition-shadow">
            <div class="w-20 h-20 bg-primary-100 rounded-full flex items-center justify-center mx-auto mb-6">
              <span class="text-3xl font-bold text-primary-700">2</span>
            </div>
            <h3 class="text-xl font-semibold mb-3">AI会話</h3>
            <p class="text-gray-600">
              ホストファミリーのAIと会話して相性をチェック
            </p>
          </div>
          
          <div class="card text-center hover:shadow-xl transition-shadow">
            <div class="w-20 h-20 bg-primary-100 rounded-full flex items-center justify-center mx-auto mb-6">
              <span class="text-3xl font-bold text-primary-700">3</span>
            </div>
            <h3 class="text-xl font-semibold mb-3">マッチング</h3>
            <p class="text-gray-600">
              気に入ったら申し込み完了
            </p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { useAuthStore } from '../stores/auth';
import { useRouter } from 'vue-router';

const authStore = useAuthStore();
const router = useRouter();

const handleLogout = () => {
  authStore.logout();
  router.push('/');
};
</script>
