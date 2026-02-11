import React from 'react';

export default function AnalyticsSection({ tierData, scoreData, topCandidates }) {
  // Placeholder for charts and table. Replace with chart libs as needed.
  return (
    <section className="mb-8 grid grid-cols-1 md:grid-cols-2 gap-8">
      <div className="bg-white dark:bg-gray-800 rounded-xl shadow-sm border border-gray-100 dark:border-gray-800 p-6">
        <h3 className="text-lg font-semibold mb-4 text-gray-800 dark:text-gray-100">Tier Distribution</h3>
        {/* Replace with real chart */}
        <div className="h-48 flex items-center justify-center text-gray-400">[Bar Chart Placeholder]</div>
      </div>
      <div className="bg-white dark:bg-gray-800 rounded-xl shadow-sm border border-gray-100 dark:border-gray-800 p-6">
        <h3 className="text-lg font-semibold mb-4 text-gray-800 dark:text-gray-100">Score Distribution</h3>
        {/* Replace with real chart */}
        <div className="h-48 flex items-center justify-center text-gray-400">[Score Chart Placeholder]</div>
      </div>
      <div className="bg-white dark:bg-gray-800 rounded-xl shadow-sm border border-gray-100 dark:border-gray-800 p-6 md:col-span-2">
        <h3 className="text-lg font-semibold mb-4 text-gray-800 dark:text-gray-100">Top Candidates</h3>
        {/* Replace with real table */}
        <div className="overflow-x-auto">
          <table className="min-w-full text-sm">
            <thead>
              <tr className="text-gray-500">
                <th className="px-2 py-1 text-left">Name</th>
                <th className="px-2 py-1 text-left">Score</th>
                <th className="px-2 py-1 text-left">Tier</th>
              </tr>
            </thead>
            <tbody>
              {topCandidates && topCandidates.length > 0 ? topCandidates.map((c, i) => (
                <tr key={i} className="border-t border-gray-100 dark:border-gray-800">
                  <td className="px-2 py-1">{c.name}</td>
                  <td className="px-2 py-1">{c.score}</td>
                  <td className="px-2 py-1">{c.tier}</td>
                </tr>
              )) : (
                <tr><td colSpan={3} className="text-gray-400 py-4 text-center">No data</td></tr>
              )}
            </tbody>
          </table>
        </div>
      </div>
    </section>
  );
}
