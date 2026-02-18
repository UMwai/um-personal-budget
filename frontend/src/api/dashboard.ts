import { apiClient } from './client';
import type { DashboardStats, MonthlyData, MonthlyDetail } from '../types';

// Map snake_case API response to camelCase
function mapMonthlyDetail(data: Record<string, unknown>): MonthlyDetail {
  return {
    year: data.year as number,
    month: data.month as number,
    totalIncome: data.total_income as number,
    totalExpenses: data.total_expenses as number,
    netCashFlow: data.net_cash_flow as number,
    expenseBreakdown: (data.expense_breakdown as Array<Record<string, unknown>>).map(e => ({
      category: e.category as string,
      amount: e.amount as number,
      percentage: e.percentage as number,
    })),
    incomeBreakdown: (data.income_breakdown as Array<Record<string, unknown>>).map(e => ({
      category: e.category as string,
      amount: e.amount as number,
      percentage: e.percentage as number,
    })),
    dailyCashFlow: (data.daily_cash_flow as Array<Record<string, unknown>>).map(d => ({
      date: d.date as string,
      income: d.income as number,
      expenses: d.expenses as number,
      net: d.net as number,
    })),
  };
}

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

  getMonthlyDetail: async (year: number, month: number): Promise<MonthlyDetail> => {
    const response = await apiClient.get('/dashboard/monthly-detail', {
      params: { year, month },
    });
    return mapMonthlyDetail(response.data);
  },
};
