<template>
  <div class="min-h-screen">
    <AppNavbar />
    <div class="bg-cover bg-center relative" style="background-image: url('https://images.unsplash.com/photo-1470071459604-3b5ec3a7fe05?w=1920&q=80'); min-height: calc(100vh - 4rem);">
    <div class="absolute inset-0 bg-white/90 backdrop-blur-sm"></div>
    <div class="relative z-10 py-12">
    <div class="max-w-7xl mx-auto px-4">
      <h1 class="text-3xl font-bold text-gray-900 mb-8">マッチング一覧</h1>

      <div v-if="loading" class="card text-center">
        読み込み中...
      </div>

      <div v-else-if="matchings.length === 0" class="card text-center py-12">
        <div class="w-20 h-20 bg-gray-100 rounded-full flex items-center justify-center mx-auto mb-4">
          <svg class="w-10 h-10 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 13V6a2 2 0 00-2-2H6a2 2 0 00-2 2v7m16 0v5a2 2 0 01-2 2H6a2 2 0 01-2-2v-5m16 0h-2.586a1 1 0 00-.707.293l-2.414 2.414a1 1 0 01-.707.293h-3.172a1 1 0 01-.707-.293l-2.414-2.414A1 1 0 006.586 13H4"></path>
          </svg>
        </div>
        <p class="text-gray-600">まだマッチングがありません</p>
        <router-link
          v-if="authStore.isStudent"
          to="/host-search"
          class="btn-primary mt-4 inline-block"
        >
          ホストを探す
        </router-link>
      </div>

      <div v-else class="space-y-4">
        <div
          v-for="matching in matchings"
          :key="matching.id"
          class="card hover:shadow-lg transition-shadow duration-200"
        >
          <div class="flex items-center justify-between">
            <div class="flex items-center gap-4">
              <div class="w-12 h-12 bg-primary-100 rounded-full flex items-center justify-center">
                <svg class="w-6 h-6 text-primary-700" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z"></path>
                </svg>
              </div>
              <div>
                <h3 class="font-semibold text-lg">
                  マッチングID: {{ matching.id }}
                </h3>
                <p class="text-sm text-gray-500">
                  {{ formatDate(matching.created_at) }}
                </p>
              </div>
            </div>

            <div class="flex items-center gap-4">
              <span
                :class="[
                  'px-3 py-1 rounded-full text-sm font-medium',
                  getStatusColor(matching.status)
                ]"
              >
                {{ getStatusText(matching.status) }}
              </span>
              
              <router-link
                :to="`/chat/${matching.id}`"
                class="btn-primary"
              >
                チャットを開く
              </router-link>
            </div>
          </div>

          <div v-if="matching.matched_at" class="mt-4 pt-4 border-t border-gray-100">
            <p class="text-sm text-gray-600">
              マッチング完了日: {{ formatDate(matching.matched_at) }}
            </p>
          </div>
        </div>
      </div>
    </div>
    </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue';
import { matchingApi, type Matching, type MatchingStatus } from '../api/matching';
import { useAuthStore } from '../stores/auth';
import AppNavbar from '../components/AppNavbar.vue';

const authStore = useAuthStore();

const matchings = ref<Matching[]>([]);
const loading = ref(true);

onMounted(async () => {
  try {
    matchings.value = await matchingApi.getMyMatchings();
  } catch (err) {
    console.error('マッチングの取得に失敗しました:', err);
  } finally {
    loading.value = false;
  }
});

const getStatusText = (status: MatchingStatus): string => {
  const statusMap = {
    pending: '保留中',
    chatting: '会話中',
    matched: 'マッチング完了',
    rejected: '却下',
    applied: '申し込み済み',
  };
  return statusMap[status] || status;
};

const getStatusColor = (status: MatchingStatus): string => {
  const colorMap = {
    pending: 'bg-gray-100 text-gray-700',
    chatting: 'bg-blue-100 text-blue-700',
    matched: 'bg-green-100 text-green-700',
    rejected: 'bg-red-100 text-red-700',
    applied: 'bg-purple-100 text-purple-700',
  };
  return colorMap[status] || 'bg-gray-100 text-gray-700';
};

const formatDate = (dateString: string): string => {
  const date = new Date(dateString);
  return date.toLocaleDateString('ja-JP', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
  });
};
</script>
