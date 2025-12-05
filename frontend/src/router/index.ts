import { createRouter, createWebHistory, type RouteRecordRaw } from 'vue-router';
import { useAuthStore } from '../stores/auth';

const routes: RouteRecordRaw[] = [
  {
    path: '/',
    name: 'Home',
    component: () => import('../views/Home.vue'),
  },
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/Login.vue'),
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('../views/Register.vue'),
  },
  {
    path: '/mbti-test',
    name: 'MBTITest',
    component: () => import('../views/MBTITest.vue'),
    meta: { requiresAuth: true, requiresStudent: true },
  },
  {
    path: '/host-search',
    name: 'HostSearch',
    component: () => import('../views/HostSearch.vue'),
    meta: { requiresAuth: true, requiresStudent: true },
  },
  {
    path: '/chat/:matchingId',
    name: 'Chat',
    component: () => import('../views/Chat.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/host/profile',
    name: 'HostProfile',
    component: () => import('../views/HostProfile.vue'),
    meta: { requiresAuth: true, requiresHost: true },
  },
  {
    path: '/my-matchings',
    name: 'MyMatchings',
    component: () => import('../views/MyMatchings.vue'),
    meta: { requiresAuth: true },
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

router.beforeEach(async (to, from, next) => {
  const authStore = useAuthStore();

  // 認証チェック
  if (!authStore.isAuthenticated && localStorage.getItem('access_token')) {
    try {
      await authStore.checkAuth();
    } catch (err) {
      // 認証失敗
    }
  }

  // 認証が必要なページ
  if (to.meta.requiresAuth && !authStore.isAuthenticated) {
    next('/login');
    return;
  }

  // 学生専用ページ
  if (to.meta.requiresStudent && !authStore.isStudent) {
    next('/');
    return;
  }

  // ホスト専用ページ
  if (to.meta.requiresHost && !authStore.isHost) {
    next('/');
    return;
  }

  next();
});

export default router;
