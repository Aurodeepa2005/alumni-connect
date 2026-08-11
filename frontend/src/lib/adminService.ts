import api from './api';
import { User } from './auth';

export const adminService = {
  async getPendingAlumni(): Promise<User[]> {
    const response = await api.get('/auth/admin/alumni/pending/');
    return response.data;
  },

  async verifyAlumni(userId: number): Promise<{ message: string; user: User }> {
    const response = await api.post(`/auth/admin/alumni/${userId}/verify/`);
    return response.data;
  },

  async rejectAlumni(userId: number): Promise<{ message: string }> {
    const response = await api.post(`/auth/admin/alumni/${userId}/reject/`);
    return response.data;
  },

  async getAllUsers(): Promise<User[]> {
    const response = await api.get('/auth/admin/users/');
    return response.data;
  },
};
