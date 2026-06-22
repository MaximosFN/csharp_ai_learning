import client from './client';
import type { User, AuthTokens, LoginData, RegisterData } from '@/types';

export const authApi = {
  login: async (data: LoginData): Promise<AuthTokens> => {
    const res = await client.post('/auth/login/', data);
    return res.data;
  },

  register: async (data: RegisterData): Promise<{ user: User; message: string }> => {
    const res = await client.post('/auth/register/', data);
    return res.data;
  },

  me: async (): Promise<User> => {
    const res = await client.get('/auth/me/');
    return res.data;
  },

  updateProfile: async (data: Partial<User>): Promise<User> => {
    const res = await client.patch('/auth/me/update/', data);
    return res.data;
  },

  checkAuth: async (): Promise<User> => {
    const res = await client.get('/auth/check/');
    return res.data;
  },
};
