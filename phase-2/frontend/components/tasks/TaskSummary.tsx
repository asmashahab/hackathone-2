'use client';

import type { TaskSummary as TaskSummaryType } from '@/lib/types';

interface TaskSummaryProps {
  summary: TaskSummaryType;
}

export function TaskSummary({ summary }: TaskSummaryProps) {
  return (
    <div className="bg-white rounded-lg shadow p-6">
      <h2 className="text-lg font-semibold text-gray-900 mb-4">Summary</h2>
      <div className="grid grid-cols-3 gap-4">
        <div className="text-center">
          <p className="text-3xl font-bold text-blue-600">{summary.total}</p>
          <p className="text-sm text-gray-600 mt-1">Total Tasks</p>
        </div>
        <div className="text-center">
          <p className="text-3xl font-bold text-green-600">{summary.completed}</p>
          <p className="text-sm text-gray-600 mt-1">Completed</p>
        </div>
        <div className="text-center">
          <p className="text-3xl font-bold text-orange-600">{summary.pending}</p>
          <p className="text-sm text-gray-600 mt-1">Pending</p>
        </div>
      </div>
    </div>
  );
}
