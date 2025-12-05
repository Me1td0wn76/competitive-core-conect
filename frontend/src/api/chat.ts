import api from './axios';

export interface ChatMessage {
  id: number;
  matching_id: number;
  user_id?: number;
  is_ai: boolean;
  message: string;
  created_at: string;
}

export interface ChatMessageCreate {
  message: string;
}

export interface ChatResponse {
  ai_message: string;
  message_id: number;
}

export const chatApi = {
  getMessages: async (matchingId: number): Promise<ChatMessage[]> => {
    const response = await api.get<ChatMessage[]>(`/api/chat/${matchingId}/messages`);
    return response.data;
  },

  sendMessage: async (matchingId: number, message: string): Promise<ChatResponse> => {
    const response = await api.post<ChatResponse>(`/api/chat/${matchingId}/send`, {
      message,
    });
    return response.data;
  },
};
