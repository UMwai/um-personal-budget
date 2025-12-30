import { useQuery } from '@tanstack/react-query';
import { TrendingUp, TrendingDown, Wallet, PiggyBank } from 'lucide-react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { dashboardApi, budgetsApi } from '../api';
import { StatCard, BudgetProgressCard } from '../components';

export function Dashboard() {
  const { data: stats } = useQuery({
    queryKey: ['dashboard-stats'],
    queryFn: dashboardApi.getStats,
  });

  const { data: monthlyData } = useQuery({
    queryKey: ['monthly-data'],
    queryFn: () => dashboardApi.getMonthlyData(6),
  });

  const { data: budgetProgress } = useQuery({
    queryKey: ['budget-progress'],
    queryFn: budgetsApi.getProgress,
  });

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold text-gray-900">Dashboard</h1>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <StatCard
          title="Total Income"
          value={`$${stats?.totalIncome.toFixed(2) || '0.00'}`}
          icon={TrendingUp}
          color="green"
        />
        <StatCard
          title="Total Expenses"
          value={`$${stats?.totalExpenses.toFixed(2) || '0.00'}`}
          icon={TrendingDown}
          color="red"
        />
        <StatCard
          title="Net Savings"
          value={`$${stats?.netSavings.toFixed(2) || '0.00'}`}
          icon={PiggyBank}
          color="purple"
        />
        <StatCard
          title="Total Balance"
          value={`$${stats?.accountsTotal.toFixed(2) || '0.00'}`}
          icon={Wallet}
          color="blue"
        />
      </div>

      {/* Monthly Chart */}
      <div className="bg-white rounded-lg shadow p-6">
        <h2 className="text-xl font-semibold mb-4">Monthly Overview</h2>
        <ResponsiveContainer width="100%" height={300}>
          <BarChart data={monthlyData || []}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="month" />
            <YAxis />
            <Tooltip />
            <Legend />
            <Bar dataKey="income" fill="#10b981" name="Income" />
            <Bar dataKey="expenses" fill="#ef4444" name="Expenses" />
            <Bar dataKey="savings" fill="#8b5cf6" name="Savings" />
          </BarChart>
        </ResponsiveContainer>
      </div>

      {/* Budget Progress */}
      <div>
        <h2 className="text-xl font-semibold mb-4">Budget Progress</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {budgetProgress?.map((budget) => (
            <BudgetProgressCard key={budget.categoryId} budget={budget} />
          ))}
        </div>
      </div>
    </div>
  );
}
