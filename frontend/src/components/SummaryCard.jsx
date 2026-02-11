import React from 'react';

export default function SummaryCard({ icon, value, label, indicator }) {
  return (
    <div className="bg-white dark:bg-gray-800 rounded-xl shadow-sm border border-gray-100 dark:border-gray-800 p-6 flex flex-col items-start hover:shadow-md transition-all duration-300 ease-in-out cursor-pointer group">
      <div className="flex items-center gap-2 mb-3">
        <span className="w-8 h-8 flex items-center justify-center rounded-full bg-gray-50 dark:bg-gray-700 text-xl group-hover:bg-indigo-50 transition">{icon}</span>
        {indicator && <span className={`w-2 h-2 rounded-full ${indicator === 'success' ? 'bg-emerald-500' : indicator === 'error' ? 'bg-red-500' : 'bg-gray-300'}`}></span>}
      </div>
      <div className="text-2xl font-bold text-gray-900 dark:text-gray-100 mb-1">{value}</div>
      <div className="text-gray-500 text-sm font-medium">{label}</div>
    </div>
  );
}
