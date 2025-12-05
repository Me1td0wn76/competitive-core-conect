<template>
  <div class="min-h-screen">
    <AppNavbar />
    <div class="bg-cover bg-center relative" style="background-image: url('https://images.unsplash.com/photo-1448375240586-882707db888b?w=1920&q=80'); min-height: calc(100vh - 4rem);">
    <div class="absolute inset-0 bg-white/90 backdrop-blur-sm"></div>
    <div class="relative z-10 py-12">
    <div class="max-w-4xl mx-auto px-4">
      <h1 class="text-3xl font-bold text-gray-900 mb-8">ホストプロフィール管理</h1>

      <div v-if="loading" class="card text-center">
        読み込み中...
      </div>

      <form v-else @submit.prevent="handleSubmit" class="space-y-6">
        <div v-if="error" class="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-lg">
          {{ error }}
        </div>

        <div v-if="success" class="bg-green-50 border border-green-200 text-green-700 px-4 py-3 rounded-lg">
          {{ success }}
        </div>

        <div class="card">
          <h2 class="text-xl font-semibold mb-4">基本情報</h2>
          
          <div class="grid md:grid-cols-2 gap-4">
            <div>
              <label class="label">場所 *</label>
              <input
                v-model="form.location"
                type="text"
                required
                class="input-field"
                placeholder="例: 東京都渋谷区"
              />
            </div>

            <div>
              <label class="label">住所 *</label>
              <input
                v-model="form.address"
                type="text"
                required
                class="input-field"
                placeholder="詳細な住所"
              />
            </div>

            <div>
              <label class="label">最大受入人数 *</label>
              <input
                v-model.number="form.max_guests"
                type="number"
                min="1"
                required
                class="input-field"
              />
            </div>

            <div>
              <label class="label">月額料金（円）</label>
              <input
                v-model.number="form.price_per_month"
                type="number"
                class="input-field"
                placeholder="100000"
              />
            </div>
          </div>
        </div>

        <div class="card">
          <h2 class="text-xl font-semibold mb-4">詳細情報</h2>

          <div class="space-y-4">
            <div>
              <label class="label">自己紹介</label>
              <textarea
                v-model="form.description"
                rows="4"
                class="input-field"
                placeholder="あなたやご家族について、留学生に知ってもらいたいことを書いてください"
              ></textarea>
            </div>

            <div>
              <label class="label">性格・特徴</label>
              <textarea
                v-model="form.personality_traits"
                rows="3"
                class="input-field"
                placeholder="例: 社交的、几帳面、アウトドア好き"
              ></textarea>
            </div>

            <div>
              <label class="label">好きな食べ物</label>
              <textarea
                v-model="form.favorite_foods"
                rows="2"
                class="input-field"
                placeholder="例: 和食、イタリアン、カレー"
              ></textarea>
            </div>

            <div>
              <label class="label">趣味</label>
              <textarea
                v-model="form.hobbies"
                rows="2"
                class="input-field"
                placeholder="例: 映画鑑賞、スポーツ、料理"
              ></textarea>
            </div>

            <div>
              <label class="label">ハウスルール</label>
              <textarea
                v-model="form.house_rules"
                rows="3"
                class="input-field"
                placeholder="例: 夜10時以降は静かに、共有スペースは綺麗に使う"
              ></textarea>
            </div>
          </div>
        </div>

        <div class="flex gap-4">
          <button
            type="submit"
            :disabled="submitting"
            class="btn-primary"
          >
            {{ submitting ? '保存中...' : (hasProfile ? '更新する' : '登録する') }}
          </button>
          <router-link to="/" class="btn-secondary">
            キャンセル
          </router-link>
        </div>
      </form>
    </div>
    </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { hostApi, type HostProfileCreate } from '../api/hosts';
import AppNavbar from '../components/AppNavbar.vue';

const router = useRouter();

const form = ref<HostProfileCreate>({
  location: '',
  address: '',
  personality_traits: '',
  favorite_foods: '',
  hobbies: '',
  house_rules: '',
  max_guests: 1,
  price_per_month: undefined,
  description: '',
});

const loading = ref(true);
const submitting = ref(false);
const error = ref('');
const success = ref('');
const hasProfile = ref(false);

onMounted(async () => {
  try {
    const profile = await hostApi.getMyProfile();
    hasProfile.value = true;
    form.value = {
      location: profile.location,
      address: profile.address,
      personality_traits: profile.personality_traits || '',
      favorite_foods: profile.favorite_foods || '',
      hobbies: profile.hobbies || '',
      house_rules: profile.house_rules || '',
      max_guests: profile.max_guests,
      price_per_month: profile.price_per_month,
      description: profile.description || '',
    };
  } catch (err: any) {
    // プロフィールがない場合は新規作成
    if (err.response?.status !== 404) {
      console.error('プロフィールの取得に失敗しました:', err);
    }
  } finally {
    loading.value = false;
  }
});

const handleSubmit = async () => {
  try {
    submitting.value = true;
    error.value = '';
    success.value = '';

    if (hasProfile.value) {
      await hostApi.updateProfile(form.value);
      success.value = 'プロフィールを更新しました';
    } else {
      await hostApi.createProfile(form.value);
      success.value = 'プロフィールを登録しました';
      hasProfile.value = true;
    }

    setTimeout(() => {
      router.push('/');
    }, 2000);
  } catch (err: any) {
    error.value = err.response?.data?.detail || '保存に失敗しました';
  } finally {
    submitting.value = false;
  }
};
</script>
