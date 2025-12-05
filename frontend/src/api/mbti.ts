import api from './axios';

export interface MBTIQuestion {
  id: number;
  question_text: string;
  order_num: number;
}

export interface MBTIAnswer {
  question_id: number;
  score: number;
}

export interface MBTISubmission {
  answers: MBTIAnswer[];
}

export interface MBTIResult {
  mbti_type: string;
  dimensions: Record<string, number>;
}

export const mbtiApi = {
  getQuestions: async (): Promise<MBTIQuestion[]> => {
    const response = await api.get<MBTIQuestion[]>('/api/mbti/questions');
    return response.data;
  },

  submitAnswers: async (submission: MBTISubmission): Promise<MBTIResult> => {
    const response = await api.post<MBTIResult>('/api/mbti/submit', submission);
    return response.data;
  },

  getResult: async (): Promise<MBTIResult> => {
    const response = await api.get<MBTIResult>('/api/mbti/result');
    return response.data;
  },
};
