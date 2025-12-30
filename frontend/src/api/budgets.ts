import { apiClient } from './client';
import type { Budget, CreateBudgetDto, UpdateBudgetDto, BudgetProgress } from '../types';

export const budgetsApi = {
  getAll: async (): Promise<Budget[]> => {
    const response = await apiClient.get<Budget[]>('/budgets');
    return response.data;
  },

  getById: async (id: number): Promise<Budget> => {
    const response = await apiClient.get<Budget>(`/budgets/${id}`);
    return response.data;
  },

  getProgress: async (): Promise<BudgetProgress[]> => {
    const response = await apiClient.get<BudgetProgress[]>('/budgets/progress');
    return response.data;
  },

  create: async (data: CreateBudgetDto): Promise<Budget> => {
    const response = await apiClient.post<Budget>('/budgets', data);
    return response.data;
  },

  update: async (id: number, data: UpdateBudgetDto): Promise<Budget> => {
    const response = await apiClient.patch<Budget>(`/budgets/${id}`, data);
    return response.data;
  },

  delete: async (id: number): Promise<void> => {
    await apiClient.delete(`/budgets/${id}`);
  },
};
