import React from "react";
import { TierBarChart } from "../components/AnalyticsCharts";
import StatCard from "../components/StatCard";

export default function Analytics() {
  // Mocked data for demo
  const tierData = [
    { tier: "A", count: 128 },
    { tier: "B", count: 400 },
    { tier: "C", count: 350 },
    { tier: "D", count: 146 },
  ];
  return (
    <div>
      <h2 className="text-2xl font-bold text-indigo-700 mb-4">Analytics</h2>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-8">
        <StatCard icon={"🏅"} value={128} label="Tier A Candidates" />
        <StatCard icon={"📊"} value={1024} label="Total Students" />
      </div>
      <TierBarChart data={tierData} />
    </div>
  );
}
