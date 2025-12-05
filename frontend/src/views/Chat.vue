<template>
  <div class="min-h-screen">
    <AppNavbar />
    <div class="bg-cover bg-center relative" style="background-image: url('https://images.unsplash.com/photo-1475924156734-496f6cac6ec1?w=1920&q=80'); height: calc(100vh - 4rem);">
    <div class="absolute inset-0 bg-white/85 backdrop-blur-sm"></div>
    <div class="relative z-10 max-w-4xl mx-auto h-full flex flex-col">
      <!-- Chat Header -->
      <div class="bg-white border-b border-gray-200 px-6 py-4">
        <div class="flex items-center justify-between">
          <div class="flex items-center gap-3">
            <div class="w-10 h-10 bg-primary-100 rounded-full flex items-center justify-center">
              <svg class="w-6 h-6 text-primary-700" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z"></path>
              </svg>
            </div>
            <div>
              <h2 class="font-semibold">ホストファミリーのAI</h2>
              <p class="text-sm text-gray-500">気軽に質問してください</p>
            </div>
          </div>
          <div class="flex gap-2">
            <button
              v-if="matching?.status === 'chatting'"
              @click="completeMatching"
              :disabled="completing"
              class="btn-primary"
            >
              {{ completing ? '処理中...' : 'マッチング完了' }}
            </button>
            <button
              v-if="matching?.status === 'matched'"
              @click="applyHomestay"
              :disabled="applying"
              class="btn-primary"
            >
              {{ applying ? '処理中...' : '申し込む' }}
            </button>
          </div>
        </div>
      </div>

      <!-- Messages -->
      <div class="flex-1 overflow-y-auto px-6 py-4 space-y-4 bg-gray-50" ref="messagesContainer">
        <div v-if="loadingMessages" class="text-center text-gray-900">
          Loading...
        </div>

        <div
          v-for="message in messages"
          :key="message.id"
          :class="[
            'flex',
            message.is_ai ? 'justify-start' : 'justify-end'
          ]"
        >
          <div
            :class="[
              'max-w-md px-4 py-3 rounded-2xl shadow-sm',
              message.is_ai
                ? 'bg-white border border-gray-200'
                : 'bg-white border border-primary-200'
            ]"
          >
            <p class="whitespace-pre-wrap text-gray-900">{{ message.message }}</p>
            <p class="text-xs mt-1 text-gray-400">
              {{ formatTime(message.created_at) }}
            </p>
          </div>
        </div>

        <div v-if="sending" class="flex justify-start">
          <div class="bg-white border border-gray-200 px-4 py-3 rounded-2xl">
            <div class="flex gap-1">
              <div class="w-2 h-2 bg-gray-400 rounded-full animate-bounce"></div>
              <div class="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style="animation-delay: 0.1s"></div>
              <div class="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style="animation-delay: 0.2s"></div>
            </div>
          </div>
        </div>
      </div>

      <!-- Input -->
      <div class="bg-white border-t border-gray-200 px-6 py-4">
        <form @submit.prevent="sendMessage" class="flex gap-2">
          <input
            v-model="newMessage"
            type="text"
            :disabled="sending"
            class="input-field flex-1"
            placeholder="メッセージを入力..."
          />
          <button
            type="submit"
            :disabled="!newMessage.trim() || sending"
            class="btn-primary"
          >
            Send
          </button>
        </form>
      </div>
    </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, nextTick } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { chatApi, type ChatMessage } from '../api/chat';
import { matchingApi, type Matching } from '../api/matching';
import AppNavbar from '../components/AppNavbar.vue';

const route = useRoute();
const router = useRouter();

const matchingId = parseInt(route.params.matchingId as string);
const messages = ref<ChatMessage[]>([]);
const newMessage = ref('');
const sending = ref(false);
const loadingMessages = ref(true);
const matching = ref<Matching | null>(null);
const completing = ref(false);
const applying = ref(false);
const messagesContainer = ref<HTMLElement>();

onMounted(async () => {
  await loadMessages();
  await loadMatching();
});

const loadMessages = async () => {
  try {
    messages.value = await chatApi.getMessages(matchingId);
  } catch (err) {
    console.error('メッセージの取得に失敗しました:', err);
  } finally {
    loadingMessages.value = false;
    await scrollToBottom();
  }
};

const loadMatching = async () => {
  try {
    matching.value = await matchingApi.getMatching(matchingId);
  } catch (err) {
    console.error('マッチング情報の取得に失敗しました:', err);
  }
};

const sendMessage = async () => {
  if (!newMessage.value.trim() || sending.value) return;

  const messageText = newMessage.value;
  newMessage.value = '';

  // ユーザーメッセージを即座に表示
  const userMessage: ChatMessage = {
    id: Date.now(),
    matching_id: matchingId,
    user_id: 1,
    is_ai: false,
    message: messageText,
    created_at: new Date().toISOString(),
  };
  messages.value.push(userMessage);
  await scrollToBottom();

  try {
    sending.value = true;
    const response = await chatApi.sendMessage(matchingId, messageText);
    
    // AIの応答を追加
    const aiMessage: ChatMessage = {
      id: response.message_id,
      matching_id: matchingId,
      user_id: undefined,
      is_ai: true,
      message: response.ai_message,
      created_at: new Date().toISOString(),
    };
    messages.value.push(aiMessage);
    await scrollToBottom();
  } catch (err) {
    console.error('メッセージの送信に失敗しました:', err);
    alert('メッセージの送信に失敗しました');
  } finally {
    sending.value = false;
  }
};

const completeMatching = async () => {
  if (!confirm('このホストとマッチングを完了しますか？')) return;

  try {
    completing.value = true;
    matching.value = await matchingApi.completeMatching(matchingId);
    alert('マッチングが完了しました！申し込みボタンから申請してください。');
  } catch (err) {
    console.error('マッチング完了に失敗しました:', err);
    alert('マッチング完了に失敗しました');
  } finally {
    completing.value = false;
  }
};

const applyHomestay = async () => {
  if (!confirm('このホームステイに申し込みますか？')) return;

  try {
    applying.value = true;
    await matchingApi.applyHomestay(matchingId);
    alert('申し込みが完了しました！');
    router.push('/my-matchings');
  } catch (err) {
    console.error('申し込みに失敗しました:', err);
    alert('申し込みに失敗しました');
  } finally {
    applying.value = false;
  }
};

const formatTime = (dateString: string) => {
  const date = new Date(dateString);
  return date.toLocaleTimeString('ja-JP', { hour: '2-digit', minute: '2-digit' });
};

const scrollToBottom = async () => {
  await nextTick();
  if (messagesContainer.value) {
    messagesContainer.value.scrollTop = messagesContainer.value.scrollHeight;
  }
};
</script>
