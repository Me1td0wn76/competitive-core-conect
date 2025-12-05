import api from './axios';
import type { User } from './auth';

export interface HostProfile {
  id: number;
  user_id: number;
  location: string;
  address: string;
  personality_traits?: string;
  favorite_foods?: string;
  hobbies?: string;
  house_rules?: string;
  max_guests: number;
  price_per_month?: number;
  description?: string;
  created_at: string;
}

export interface HostProfileCreate {
  location: string;
  address: string;
  personality_traits?: string;
  favorite_foods?: string;
  hobbies?: string;
  house_rules?: string;
  max_guests: number;
  price_per_month?: number;
  description?: string;
}

export interface HostWithUser {
  id: number;
  user_id: number;
  location: string;
  description?: string;
  price_per_month?: number;
  max_guests: number;
  user: User;
}

export const hostApi = {
  createProfile: async (data: HostProfileCreate): Promise<HostProfile> => {
    const response = await api.post<HostProfile>('/api/hosts/profile', data);
    return response.data;
  },

  getMyProfile: async (): Promise<HostProfile> => {
    const response = await api.get<HostProfile>('/api/hosts/profile/me');
    return response.data;
  },

  updateProfile: async (data: HostProfileCreate): Promise<HostProfile> => {
    const response = await api.put<HostProfile>('/api/hosts/profile', data);
    return response.data;
  },

  searchHosts: async (location?: string, maxPrice?: number): Promise<HostWithUser[]> => {
    const params = new URLSearchParams();
    if (location) params.append('location', location);
    if (maxPrice) params.append('max_price', maxPrice.toString());

    const response = await api.get<HostWithUser[]>(`/api/hosts/search?${params}`);
    return response.data;
  },

  getHostById: async (hostId: number): Promise<HostProfile> => {
    const response = await api.get<HostProfile>(`/api/hosts/${hostId}`);
    return response.data;
  },
};
