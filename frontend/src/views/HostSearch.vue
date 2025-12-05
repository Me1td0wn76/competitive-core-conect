<template>
  <div class="min-h-screen">
    <AppNavbar />
    <div class="bg-cover bg-center relative" style="background-image: url('https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?w=1920&q=80'); min-height: calc(100vh - 4rem);">
    <div class="absolute inset-0 bg-white/90 backdrop-blur-sm"></div>
    <div class="relative z-10 py-12">
      <div class="max-w-7xl mx-auto px-4">
        <div class="mb-8">
          <h1 class="text-3xl font-bold text-gray-900 mb-4">ホームステイ先を探す</h1>
          
          <div class="card">
            <div class="grid md:grid-cols-3 gap-4">
              <div>
                <label class="label">場所で絞り込み</label>
                <input
                  v-model="searchLocation"
                  type="text"
                  class="input-field"
                  placeholder="例: 東京"
                />
              </div>
              <div>
                <label class="label">最大予算（月額）</label>
                <input
                  v-model.number="maxPrice"
                  type="number"
                  class="input-field"
                  placeholder="100000"
                />
              </div>
              <div class="flex items-end">
                <button @click="searchHosts" class="btn-primary w-full">
                  検索
                </button>
              </div>
            </div>
          </div>
        </div>

        <div v-if="loading" class="text-center py-12">
          <div class="text-lg text-gray-600">読み込み中...</div>
        </div>

        <div v-else-if="hosts.length === 0" class="card text-center py-12">
          <div class="w-20 h-20 bg-gray-100 rounded-full flex items-center justify-center mx-auto mb-4">
            <svg class="w-10 h-10 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"></path>
            </svg>
          </div>
          <p class="text-gray-600">ホストが見つかりませんでした。検索条件を変更してください。</p>
        </div>

        <div v-else class="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
          <div
            v-for="host in hosts"
            :key="host.id"
            class="card hover:shadow-lg transition-shadow duration-200 cursor-pointer"
            @click="startChat(host.id)"
          >
            <div class="flex items-center gap-3 mb-4">
              <div class="w-12 h-12 bg-primary-100 rounded-full flex items-center justify-center">
                <svg class="w-6 h-6 text-primary-700" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6"></path>
                </svg>
              </div>
              <div>
                <h3 class="font-semibold text-lg">{{ host.user.full_name }}</h3>
                <p class="text-sm text-gray-500">{{ host.location }}</p>
              </div>
            </div>

            <p v-if="host.description" class="text-gray-600 mb-4 line-clamp-3">
              {{ host.description }}
            </p>

            <div class="flex justify-between items-center pt-4 border-t border-gray-100">
              <div class="text-sm text-gray-600">
                <span>最大 {{ host.max_guests }} 名</span>
              </div>
              <div v-if="host.price_per_month" class="text-lg font-semibold text-primary-600">
                ¥{{ host.price_per_month.toLocaleString() }}/月
              </div>
            </div>

            <button class="btn-primary w-full mt-4">
              AIと会話を始める
            </button>
          </div>
        </div>
      </div>
    </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { hostApi, type HostWithUser } from '../api/hosts';
import { matchingApi } from '../api/matching';
import AppNavbar from '../components/AppNavbar.vue';

const router = useRouter();

const hosts = ref<HostWithUser[]>([]);
const searchLocation = ref('');
const maxPrice = ref<number | undefined>();
const loading = ref(true);

onMounted(async () => {
  await searchHosts();
});

const searchHosts = async () => {
  try {
    loading.value = true;
    hosts.value = await hostApi.searchHosts(
      searchLocation.value || undefined,
      maxPrice.value
    );
  } catch (err) {
    console.error('ホストの検索に失敗しました:', err);
  } finally {
    loading.value = false;
  }
};

const startChat = async (hostId: number) => {
  try {
    const matching = await matchingApi.createMatching({ host_id: hostId });
    router.push(`/chat/${matching.id}`);
  } catch (err) {
    console.error('マッチングの作成に失敗しました:', err);
    alert('マッチングの作成に失敗しました');
  }
};
</script>
