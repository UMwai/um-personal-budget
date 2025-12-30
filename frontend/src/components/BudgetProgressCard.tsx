import type { BudgetProgress } from '../types';

interface BudgetProgressCardProps {
  budget: BudgetProgress;
}

export function BudgetProgressCard({ budget }: BudgetProgressCardProps) {
  const isOverBudget = budget.percentage > 100;

  return (
    <div className="bg-white rounded-lg shadow p-6">
      <div className="flex justify-between items-start mb-4">
        <div>
          <h3 className="font-semibold text-gray-900">{budget.categoryName}</h3>
          <p className="text-sm text-gray-600">
            ${budget.spent.toFixed(2)} of ${budget.budgeted.toFixed(2)}
          </p>
        </div>
        <span className={`text-sm font-medium ${isOverBudget ? 'text-red-600' : 'text-green-600'}`}>
          {budget.percentage.toFixed(0)}%
        </span>
      </div>

      <div className="w-full bg-gray-200 rounded-full h-2.5">
        <div
          className={`h-2.5 rounded-full transition-all ${
            isOverBudget ? 'bg-red-600' : 'bg-green-600'
          }`}
          style={{ width: `${Math.min(budget.percentage, 100)}%` }}
        />
      </div>

      <p className="text-sm text-gray-600 mt-2">
        {isOverBudget ? (
          <span className="text-red-600">Over by ${Math.abs(budget.remaining).toFixed(2)}</span>
        ) : (
          <span className="text-green-600">${budget.remaining.toFixed(2)} remaining</span>
        )}
      </p>
    </div>
  );
}
