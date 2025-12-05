<template>
  <div class="min-h-screen">
    <AppNavbar />
    <div class="bg-cover bg-center relative" style="background-image: url('https://images.unsplash.com/photo-1511497584788-876760111969?w=1920&q=80'); min-height: calc(100vh - 4rem);">
    <div class="absolute inset-0 bg-gradient-to-br from-primary-900/70 to-primary-600/70"></div>
    <div class="relative z-10 py-12">
    <div class="max-w-3xl mx-auto px-4">
      <div class="text-center mb-8">
        <h1 class="text-3xl font-bold text-white mb-2 drop-shadow-lg">MBTI性格診断</h1>
        <p class="text-white/95 drop-shadow-md">各質問に対して、1（全く当てはまらない）から5（とても当てはまる）で答えてください</p>
      </div>

      <div v-if="loading" class="card text-center">
        <div class="text-lg">読み込み中...</div>
      </div>

      <div v-else-if="!showResult" class="space-y-6">
        <div class="bg-primary-100 rounded-lg p-4 mb-6">
          <div class="flex justify-between text-sm text-primary-900">
            <span>進捗状況</span>
            <span>{{ currentQuestionIndex + 1 }} / {{ questions.length }}</span>
          </div>
          <div class="mt-2 bg-white rounded-full h-2">
            <div
              class="bg-primary-600 h-2 rounded-full transition-all duration-300"
              :style="{ width: `${progress}%` }"
            ></div>
          </div>
        </div>

        <div class="card bg-white/95 backdrop-blur-sm" v-if="currentQuestion">
          <div class="mb-6">
            <h2 class="text-xl font-semibold text-gray-900 mb-4">
              {{ currentQuestion.question_text }}
            </h2>
            
            <div class="flex justify-between items-center gap-2">
              <span class="text-sm text-gray-600">全く当てはまらない</span>
              <div class="flex gap-2">
                <button
                  v-for="score in [1, 2, 3, 4, 5]"
                  :key="score"
                  @click="selectAnswer(score)"
                  :class="[
                    'w-12 h-12 rounded-full font-semibold transition-all duration-200',
                    answers[currentQuestion.id] === score
                      ? 'bg-primary-600 text-white scale-110'
                      : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
                  ]"
                >
                  {{ score }}
                </button>
              </div>
              <span class="text-sm text-gray-600">とても当てはまる</span>
            </div>
          </div>

          <div class="flex justify-between mt-8">
            <button
              @click="previousQuestion"
              :disabled="currentQuestionIndex === 0"
              class="btn-secondary"
            >
              前へ
            </button>
            <button
              v-if="currentQuestionIndex < questions.length - 1"
              @click="nextQuestion"
              :disabled="!answers[currentQuestion.id]"
              class="btn-primary"
            >
              次へ
            </button>
            <button
              v-else
              @click="submitAnswers"
              :disabled="!isAllAnswered || submitting"
              class="btn-primary"
            >
              {{ submitting ? '送信中...' : '診断結果を見る' }}
            </button>
          </div>
        </div>
      </div>

      <div v-else class="card bg-white/95 backdrop-blur-sm text-center">
        <div class="w-24 h-24 bg-primary-100 rounded-full flex items-center justify-center mx-auto mb-6">
          <svg class="w-12 h-12 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"></path>
          </svg>
        </div>
        <h2 class="text-3xl font-bold text-gray-900 mb-4">
          あなたのMBTIタイプは
        </h2>
        <div class="text-6xl font-bold text-primary-600 mb-8">
          {{ result?.mbti_type }}
        </div>
        <p class="text-gray-600 mb-8">
          診断が完了しました！これであなたにぴったりのホストファミリーを探すことができます。
        </p>
        <router-link to="/host-search" class="btn-primary text-lg px-8 py-3 inline-block">
          ホストを探す
        </router-link>
      </div>
    </div>
    </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue';
import { mbtiApi, type MBTIQuestion, type MBTIResult } from '../api/mbti';
import AppNavbar from '../components/AppNavbar.vue';

const questions = ref<MBTIQuestion[]>([]);
const currentQuestionIndex = ref(0);
const answers = ref<Record<number, number>>({});
const loading = ref(true);
const submitting = ref(false);
const showResult = ref(false);
const result = ref<MBTIResult | null>(null);

const currentQuestion = computed(() => questions.value[currentQuestionIndex.value]);
const progress = computed(() => ((currentQuestionIndex.value + 1) / questions.value.length) * 100);
const isAllAnswered = computed(() => 
  questions.value.every(q => answers.value[q.id] !== undefined)
);

onMounted(async () => {
  try {
    questions.value = await mbtiApi.getQuestions();
  } catch (err) {
    console.error('質問の取得に失敗しました:', err);
  } finally {
    loading.value = false;
  }
});

const selectAnswer = (score: number) => {
  answers.value[currentQuestion.value.id] = score;
};

const nextQuestion = () => {
  if (currentQuestionIndex.value < questions.value.length - 1) {
    currentQuestionIndex.value++;
  }
};

const previousQuestion = () => {
  if (currentQuestionIndex.value > 0) {
    currentQuestionIndex.value--;
  }
};

const submitAnswers = async () => {
  try {
    submitting.value = true;
    const submission = {
      answers: Object.entries(answers.value).map(([questionId, score]) => ({
        question_id: parseInt(questionId),
        score,
      })),
    };
    
    result.value = await mbtiApi.submitAnswers(submission);
    showResult.value = true;
  } catch (err) {
    console.error('診断の送信に失敗しました:', err);
    alert('診断の送信に失敗しました。もう一度お試しください。');
  } finally {
    submitting.value = false;
  }
};
</script>
