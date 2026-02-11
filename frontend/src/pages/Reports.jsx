import React from "react";

export default function Reports() {
  // Mocked data for demo
  const reports = [
    { file: "candidates_feb.xlsx", students: 1024, date: "2026-02-11", status: "Success", download: true },
    { file: "placement_jan.xlsx", students: 850, date: "2026-01-20", status: "Success", download: true },
    { file: "test_fail.xlsx", students: 0, date: "2026-01-10", status: "Error", download: false },
  ];
  return (
    <div>
      <h2 className="text-2xl font-bold text-indigo-700 mb-4">Reports</h2>
      <div className="overflow-x-auto">
        <table className="min-w-full bg-white dark:bg-gray-800 rounded-xl shadow-md">
          <thead>
            <tr>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">File Name</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Students Processed</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Date</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Status</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Download</th>
            </tr>
          </thead>
          <tbody>
            {reports.map((r, i) => (
              <tr key={i} className="hover:bg-indigo-50 dark:hover:bg-indigo-900 transition">
                <td className="px-6 py-4 whitespace-nowrap font-mono">{r.file}</td>
                <td className="px-6 py-4 whitespace-nowrap">{r.students}</td>
                <td className="px-6 py-4 whitespace-nowrap">{r.date}</td>
                <td className="px-6 py-4 whitespace-nowrap">
                  <span className={`px-2 py-1 rounded text-xs font-semibold ${r.status === 'Success' ? 'bg-emerald-100 text-emerald-700' : 'bg-amber-100 text-amber-700'}`}>{r.status}</span>
                </td>
                <td className="px-6 py-4 whitespace-nowrap">
                  {r.download ? <a href="#" className="text-indigo-600 underline font-semibold">Download</a> : <span className="text-gray-400">-</span>}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
