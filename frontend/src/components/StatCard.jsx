import React from "react";

export default function StatCard({ icon, value, label, tooltip }) {
  return (
    <div className="bg-white dark:bg-gray-800 rounded-xl shadow-md p-6 flex flex-col items-center transition transform hover:-translate-y-1 hover:shadow-lg group relative">
      <div className="text-3xl mb-2 text-indigo-600">{icon}</div>
      <div className="text-2xl font-bold text-gray-900 dark:text-white">{value}</div>
      <div className="text-sm text-gray-500 dark:text-gray-400 mt-1">{label}</div>
      {tooltip && (
        <div className="absolute top-2 right-2 opacity-0 group-hover:opacity-100 transition bg-gray-900 text-white text-xs rounded px-2 py-1 pointer-events-none z-10">
          {tooltip}
        </div>
      )}
    </div>
  );
}
