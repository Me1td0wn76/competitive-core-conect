<template>
  <nav class="bg-white/95 backdrop-blur-sm shadow-sm border-b border-gray-200 relative">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex justify-between h-16 items-center">
        <!-- Left: Back button + Menu + Logo -->
        <div class="flex items-center gap-4">
          <button 
            v-if="showBack"
            @click="goBack" 
            class="text-gray-600 hover:text-gray-900 p-2 z-10"
            title="戻る"
          >
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7"></path>
            </svg>
          </button>
          
          <button 
            @click.stop="toggleMenu"
            class="text-gray-600 hover:text-gray-900 p-2 z-10"
            title="メニュー"
          >
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"></path>
            </svg>
          </button>

          <router-link to="/" class="text-2xl font-bold text-primary-600">
            Homestay Match
          </router-link>
        </div>
        
        <!-- Right: User info -->
        <div class="flex items-center gap-4">
          <template v-if="authStore.isAuthenticated">
            <span class="text-sm text-gray-600 hidden sm:inline">{{ authStore.user?.full_name }}</span>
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

  <!-- Dropdown Menu (teleported to body) -->
  <Teleport to="body">
    <div 
      v-if="isMenuOpen"
      @click.stop
      class="fixed top-16 left-0 right-0 bg-white border-b border-gray-200 shadow-lg z-50"
    >
      <div class="max-w-7xl mx-auto px-4 py-4">
        <div class="grid gap-2">
            <router-link 
              to="/" 
              @click="closeMenu"
              class="px-4 py-2 hover:bg-gray-100 rounded-lg flex items-center gap-2"
            >
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6"></path>
              </svg>
              ホーム
            </router-link>
            
            <template v-if="authStore.isAuthenticated">
              <router-link 
                v-if="authStore.isStudent && !authStore.user?.mbti_type"
                to="/mbti-test"
                @click="closeMenu"
                class="px-4 py-2 hover:bg-gray-100 rounded-lg flex items-center gap-2"
              >
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path>
                </svg>
                MBTI診断
              </router-link>
              
              <router-link 
                v-if="authStore.isStudent"
                to="/host-search"
                @click="closeMenu"
                class="px-4 py-2 hover:bg-gray-100 rounded-lg flex items-center gap-2"
              >
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"></path>
                </svg>
                ホストを探す
              </router-link>
              
              <router-link 
                v-if="authStore.isHost"
                to="/host/profile"
                @click="closeMenu"
                class="px-4 py-2 hover:bg-gray-100 rounded-lg flex items-center gap-2"
              >
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"></path>
                </svg>
                プロフィール管理
              </router-link>
              
              <router-link 
                to="/my-matchings"
                @click="closeMenu"
                class="px-4 py-2 hover:bg-gray-100 rounded-lg flex items-center gap-2"
              >
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z"></path>
                </svg>
                マッチング一覧
              </router-link>
            </template>
        </div>
      </div>
    </div>
  </Teleport>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue';
import { useRouter, useRoute } from 'vue-router';
import { useAuthStore } from '../stores/auth';

const router = useRouter();
const route = useRoute();
const authStore = useAuthStore();

const isMenuOpen = ref(false);

const showBack = computed(() => {
  return route.path !== '/';
});

const toggleMenu = () => {
  isMenuOpen.value = !isMenuOpen.value;
};

const closeMenu = () => {
  isMenuOpen.value = false;
};

const goBack = () => {
  router.back();
};

const handleLogout = () => {
  authStore.logout();
  closeMenu();
  router.push('/');
};

// メニュー外をクリックしたら閉じる
const handleClickOutside = (event: MouseEvent) => {
  const target = event.target as HTMLElement;
  const menuButton = target.closest('button[title="メニュー"]');
  
  // メニューボタンをクリックした場合は何もしない
  if (menuButton) {
    return;
  }
  
  const nav = target.closest('nav');
  
  // nav要素の外をクリックした場合のみメニューを閉じる
  if (!nav && isMenuOpen.value) {
    closeMenu();
  }
};

onMounted(() => {
  document.addEventListener('click', handleClickOutside);
});

onUnmounted(() => {
  document.removeEventListener('click', handleClickOutside);
});
</script>
