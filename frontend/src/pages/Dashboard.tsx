import { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { TrendingUp, TrendingDown, ArrowRightLeft, ChevronLeft, ChevronRight } from 'lucide-react';
import { dashboardApi } from '../api/dashboard';
import { StatCard } from '../components/StatCard';
import type { MonthlyDetail, CategoryBreakdown, DailyCashFlow } from '../types';

const MONTHS = [
  'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
  'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec',
];

const COLORS = [
  '#ef4444', '#f97316', '#eab308', '#22c55e', '#06b6d4',
  '#3b82f6', '#8b5cf6', '#ec4899', '#f43f5e', '#14b8a6',
  '#a855f7', '#6366f1',
];

type Tab = 'cashflow' | 'expenses';

export function Dashboard() {
  const [selectedMonth, setSelectedMonth] = useState(0);
  const [activeTab, setActiveTab] = useState<Tab>('cashflow');

  const year = 2025;
  const month = selectedMonth + 1;

  const { data, isLoading, error } = useQuery({
    queryKey: ['monthly-detail', year, month],
    queryFn: () => dashboardApi.getMonthlyDetail(year, month),
  });

  const fmt = (n: number | undefined) =>
    (n ?? 0).toLocaleString('en-US', { style: 'currency', currency: 'USD' });

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <h1 className="text-3xl font-bold text-gray-900">Dashboard</h1>
        <span className="text-lg text-gray-500 font-medium">2025</span>
      </div>

      {/* Month Selector */}
      <div className="bg-white rounded-lg shadow p-2">
        <div className="flex items-center gap-1">
          <button
            onClick={() => setSelectedMonth(m => Math.max(0, m - 1))}
            disabled={selectedMonth === 0}
            className="p-2 rounded-lg hover:bg-gray-100 disabled:opacity-30 disabled:cursor-not-allowed"
          >
            <ChevronLeft className="w-5 h-5" />
          </button>
          <div className="flex-1 grid grid-cols-12 gap-1">
            {MONTHS.map((name, i) => (
              <button
                key={name}
                onClick={() => setSelectedMonth(i)}
                className={`py-2 px-1 rounded-lg text-sm font-medium transition-colors ${
                  i === selectedMonth
                    ? 'bg-blue-600 text-white shadow-sm'
                    : 'text-gray-600 hover:bg-gray-100'
                }`}
              >
                {name}
              </button>
            ))}
          </div>
          <button
            onClick={() => setSelectedMonth(m => Math.min(11, m + 1))}
            disabled={selectedMonth === 11}
            className="p-2 rounded-lg hover:bg-gray-100 disabled:opacity-30 disabled:cursor-not-allowed"
          >
            <ChevronRight className="w-5 h-5" />
          </button>
        </div>
      </div>

      {/* Stat Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <StatCard
          title="Income"
          value={fmt(data?.totalIncome)}
          icon={TrendingUp}
          color="green"
        />
        <StatCard
          title="Expenses"
          value={fmt(data?.totalExpenses)}
          icon={TrendingDown}
          color="red"
        />
        <StatCard
          title="Net Cash Flow"
          value={fmt(data?.netCashFlow)}
          icon={ArrowRightLeft}
          color={data && data.netCashFlow >= 0 ? 'green' : 'red'}
        />
      </div>

      {/* Error state */}
      {error && (
        <div className="bg-red-500 text-white p-4 rounded-lg">
          API Error: {(error as Error).message}
        </div>
      )}

      {/* Tab Toggle */}
      <div className="bg-white rounded-lg shadow">
        <div className="border-b border-gray-200">
          <nav className="flex -mb-px">
            <button
              onClick={() => setActiveTab('cashflow')}
              className={`flex-1 py-3 px-4 text-center font-medium text-sm border-b-2 transition-colors ${
                activeTab === 'cashflow'
                  ? 'border-blue-600 text-blue-600'
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
              }`}
            >
              Cash Flow
            </button>
            <button
              onClick={() => setActiveTab('expenses')}
              className={`flex-1 py-3 px-4 text-center font-medium text-sm border-b-2 transition-colors ${
                activeTab === 'expenses'
                  ? 'border-blue-600 text-blue-600'
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
              }`}
            >
              Expenses
            </button>
          </nav>
        </div>

        <div className="p-6">
          {isLoading ? (
            <div className="flex items-center justify-center h-64 text-gray-400">
              Loading...
            </div>
          ) : activeTab === 'cashflow' ? (
            <CashFlowView data={data} />
          ) : (
            <ExpensesView data={data} />
          )}
        </div>
      </div>
    </div>
  );
}

/* ── Cash Flow Tab ─────────────────────────────────────── */

function CashFlowView({ data }: { data?: MonthlyDetail }) {
  if (!data) return null;

  const weekly = aggregateWeekly(data.dailyCashFlow);

  return (
    <div className="space-y-6">
      <div>
        <h3 className="text-lg font-semibold text-gray-800 mb-4">
          Weekly Income vs Expenses
        </h3>
        <div className="space-y-3">
          {weekly.map((week) => {
            const max = Math.max(week.income, week.expenses, 1);
            return (
              <div key={week.label} className="space-y-1">
                <div className="flex items-center justify-between text-sm text-gray-600">
                  <span>{week.label}</span>
                  <span>
                    <span className="text-green-600">${week.income.toFixed(0)}</span>
                    {' / '}
                    <span className="text-red-600">${week.expenses.toFixed(0)}</span>
                  </span>
                </div>
                <div className="flex gap-1 h-4">
                  <div
                    className="bg-green-500 rounded"
                    style={{ width: `${(week.income / max) * 50}%` }}
                  />
                  <div
                    className="bg-red-500 rounded"
                    style={{ width: `${(week.expenses / max) * 50}%` }}
                  />
                </div>
              </div>
            );
          })}
        </div>
      </div>

      {data.incomeBreakdown.length > 0 && (
        <div>
          <h3 className="text-lg font-semibold text-gray-800 mb-3">
            Income Sources
          </h3>
          <div className="space-y-2">
            {data.incomeBreakdown.map((item) => (
              <div
                key={item.category}
                className="flex items-center justify-between py-2 px-3 rounded-lg bg-gray-50"
              >
                <span className="text-sm font-medium text-gray-700">
                  {item.category}
                </span>
                <div className="flex items-center gap-3">
                  <span className="text-sm text-gray-500">{item.percentage}%</span>
                  <span className="text-sm font-semibold text-green-600">
                    ${item.amount.toFixed(2)}
                  </span>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

/* ── Expenses Tab ──────────────────────────────────────── */

function ExpensesView({ data }: { data?: MonthlyDetail }) {
  if (!data) return null;

  const breakdown = data.expenseBreakdown;

  if (breakdown.length === 0) {
    return (
      <div className="flex items-center justify-center h-64 text-gray-400">
        No expenses recorded for this month.
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div>
          <h3 className="text-lg font-semibold text-gray-800 mb-4">
            Expense Breakdown
          </h3>
          <DonutChart data={breakdown} />
        </div>

        <div>
          <h3 className="text-lg font-semibold text-gray-800 mb-4">
            By Category
          </h3>
          <div className="space-y-3">
            {breakdown.map((item, i) => (
              <div key={item.category} className="space-y-1">
                <div className="flex items-center justify-between">
                  <div className="flex items-center gap-2">
                    <div
                      className="w-3 h-3 rounded-full"
                      style={{ backgroundColor: COLORS[i % COLORS.length] }}
                    />
                    <span className="text-sm font-medium text-gray-700">
                      {item.category}
                    </span>
                  </div>
                  <span className="text-sm font-semibold text-gray-900">
                    ${item.amount.toFixed(2)}
                  </span>
                </div>
                <div className="w-full bg-gray-100 rounded-full h-2">
                  <div
                    className="h-2 rounded-full transition-all"
                    style={{
                      width: `${item.percentage}%`,
                      backgroundColor: COLORS[i % COLORS.length],
                    }}
                  />
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}

/* ── Donut Chart (pure SVG) ────────────────────────────── */

function DonutChart({ data }: { data: CategoryBreakdown[] }) {
  const total = data.reduce((s, d) => s + d.amount, 0);
  if (total === 0) return null;

  const size = 200;
  const stroke = 40;
  const radius = (size - stroke) / 2;
  const circumference = 2 * Math.PI * radius;

  let offset = 0;
  const segments = data.map((item, i) => {
    const pct = item.amount / total;
    const dash = pct * circumference;
    const gap = circumference - dash;
    const seg = (
      <circle
        key={item.category}
        cx={size / 2}
        cy={size / 2}
        r={radius}
        fill="none"
        stroke={COLORS[i % COLORS.length]}
        strokeWidth={stroke}
        strokeDasharray={`${dash} ${gap}`}
        strokeDashoffset={-offset}
      />
    );
    offset += dash;
    return seg;
  });

  return (
    <div className="flex items-center justify-center">
      <svg width={size} height={size} viewBox={`0 0 ${size} ${size}`}>
        {segments}
        <text x="50%" y="50%" textAnchor="middle" dy="0.35em" fill="#374151" fontSize="18" fontWeight="bold">
          ${total.toFixed(0)}
        </text>
      </svg>
    </div>
  );
}

/* ── Helpers ───────────────────────────────────────────── */

function aggregateWeekly(daily: DailyCashFlow[]) {
  const weeks: { label: string; income: number; expenses: number }[] = [];
  for (let i = 0; i < daily.length; i += 7) {
    const chunk = daily.slice(i, i + 7);
    const startDay = parseInt(chunk[0].date.split('-')[2]);
    const endDay = parseInt(chunk[chunk.length - 1].date.split('-')[2]);
    weeks.push({
      label: startDay === endDay ? `${startDay}` : `${startDay}-${endDay}`,
      income: Math.round(chunk.reduce((s, d) => s + d.income, 0) * 100) / 100,
      expenses: Math.round(chunk.reduce((s, d) => s + d.expenses, 0) * 100) / 100,
    });
  }
  return weeks;
}
