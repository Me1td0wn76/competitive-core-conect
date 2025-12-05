import api from './axios';

export interface UserRegister {
  email: string;
  password: string;
  full_name: string;
  role: 'student' | 'host';
}

export interface UserLogin {
  username: string; // FastAPIのOAuth2はusernameフィールドを期待
  password: string;
}

export interface User {
  id: number;
  email: string;
  full_name: string;
  role: 'student' | 'host';
  mbti_type?: string;
  created_at: string;
}

export interface Token {
  access_token: string;
  token_type: string;
}

export const authApi = {
  register: async (data: UserRegister): Promise<User> => {
    const response = await api.post<User>('/api/auth/register', data);
    return response.data;
  },

  login: async (email: string, password: string): Promise<Token> => {
    const formData = new URLSearchParams();
    formData.append('username', email);
    formData.append('password', password);

    const response = await api.post<Token>('/api/auth/login', formData, {
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded',
      },
    });
    
    localStorage.setItem('access_token', response.data.access_token);
    return response.data;
  },

  getCurrentUser: async (): Promise<User> => {
    const response = await api.get<User>('/api/auth/me');
    return response.data;
  },

  logout: () => {
    localStorage.removeItem('access_token');
  },
};
