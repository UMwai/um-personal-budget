export interface Account {
  id: number;
  name: string;
  type: 'checking' | 'savings' | 'credit' | 'investment';
  balance: number;
  currency: string;
  createdAt: string;
  updatedAt: string;
}

export interface Category {
  id: number;
  name: string;
  type: 'income' | 'expense';
  color?: string;
  createdAt: string;
  updatedAt: string;
}

export interface Transaction {
  id: number;
  accountId: number;
  categoryId: number;
  amount: number;
  type: 'income' | 'expense';
  description: string;
  date: string;
  createdAt: string;
  updatedAt: string;
  account?: Account;
  category?: Category;
}

export interface Budget {
  id: number;
  categoryId: number;
  amount: number;
  period: 'monthly' | 'yearly';
  startDate: string;
  endDate?: string;
  createdAt: string;
  updatedAt: string;
  category?: Category;
  spent?: number;
}

export interface DashboardStats {
  totalIncome: number;
  totalExpenses: number;
  netSavings: number;
  accountsTotal: number;
  budgetUtilization: number;
}

export interface BudgetProgress {
  categoryId: number;
  categoryName: string;
  budgeted: number;
  spent: number;
  remaining: number;
  percentage: number;
}

export interface MonthlyData {
  month: string;
  income: number;
  expenses: number;
  savings: number;
}

export interface CategoryBreakdown {
  category: string;
  amount: number;
  percentage: number;
}

export interface DailyCashFlow {
  date: string;
  income: number;
  expenses: number;
  net: number;
}

export interface MonthlyDetail {
  year: number;
  month: number;
  totalIncome: number;
  totalExpenses: number;
  netCashFlow: number;
  expenseBreakdown: CategoryBreakdown[];
  incomeBreakdown: CategoryBreakdown[];
  dailyCashFlow: DailyCashFlow[];
}

export interface CreateTransactionDto {
  accountId: number;
  categoryId: number;
  amount: number;
  type: 'income' | 'expense';
  description: string;
  date: string;
}

export interface UpdateTransactionDto {
  accountId?: number;
  categoryId?: number;
  amount?: number;
  type?: 'income' | 'expense';
  description?: string;
  date?: string;
}

export interface CreateAccountDto {
  name: string;
  type: 'checking' | 'savings' | 'credit' | 'investment';
  balance: number;
  currency: string;
}

export interface UpdateAccountDto {
  name?: string;
  type?: 'checking' | 'savings' | 'credit' | 'investment';
  balance?: number;
  currency?: string;
}

export interface CreateCategoryDto {
  name: string;
  type: 'income' | 'expense';
  color?: string;
}

export interface UpdateCategoryDto {
  name?: string;
  type?: 'income' | 'expense';
  color?: string;
}

export interface CreateBudgetDto {
  categoryId: number;
  amount: number;
  period: 'monthly' | 'yearly';
  startDate: string;
  endDate?: string;
}

export interface UpdateBudgetDto {
  categoryId?: number;
  amount?: number;
  period?: 'monthly' | 'yearly';
  startDate?: string;
  endDate?: string;
}
