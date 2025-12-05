import api from './axios';

export type MatchingStatus = 'pending' | 'chatting' | 'matched' | 'rejected' | 'applied';

export interface Matching {
  id: number;
  student_id: number;
  host_id: number;
  status: MatchingStatus;
  created_at: string;
  matched_at?: string;
}

export interface MatchingCreate {
  host_id: number;
}

export const matchingApi = {
  createMatching: async (data: MatchingCreate): Promise<Matching> => {
    const response = await api.post<Matching>('/api/matching/create', data);
    return response.data;
  },

  getMyMatchings: async (): Promise<Matching[]> => {
    const response = await api.get<Matching[]>('/api/matching/my-matchings');
    return response.data;
  },

  getMatching: async (matchingId: number): Promise<Matching> => {
    const response = await api.get<Matching>(`/api/matching/${matchingId}`);
    return response.data;
  },

  completeMatching: async (matchingId: number): Promise<Matching> => {
    const response = await api.post<Matching>(`/api/matching/${matchingId}/complete`);
    return response.data;
  },

  applyHomestay: async (matchingId: number): Promise<Matching> => {
    const response = await api.post<Matching>(`/api/matching/${matchingId}/apply`);
    return response.data;
  },
};
