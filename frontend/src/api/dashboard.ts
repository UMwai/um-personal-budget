import { apiClient } from './client';
import type { DashboardStats, MonthlyData } from '../types';

export const dashboardApi = {
  getStats: async (): Promise<DashboardStats> => {
    const response = await apiClient.get<DashboardStats>('/dashboard/stats');
    return response.data;
  },

  getMonthlyData: async (months: number = 6): Promise<MonthlyData[]> => {
    const response = await apiClient.get<MonthlyData[]>('/dashboard/monthly', {
      params: { months },
    });
    return response.data;
  },
};
