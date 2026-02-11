import React from "react";
import StatCard from "../components/StatCard";
import TrustBanner from "../components/TrustBanner";
import { BarChart2, Award, Gauge, Clock } from "lucide-react";

export default function Dashboard() {
  // Mocked stats for demo
  const stats = [
    { icon: <BarChart2 />, value: 1024, label: "Total Students Processed" },
    { icon: <Award />, value: 128, label: "Tier A Candidates" },
    { icon: <Gauge />, value: "78.2", label: "Avg Placement Score" },
    { icon: <Clock />, value: "12s", label: "Last Processing Time" },
  ];
  return (
    <div>
      <div className="bg-gradient-to-r from-indigo-600 to-purple-600 text-white rounded-2xl p-8 mb-6 shadow-lg">
        <h1 className="text-3xl md:text-4xl font-extrabold mb-2">Placement Profile Enricher</h1>
        <p className="text-lg md:text-xl font-medium mb-2">Automate candidate shortlisting with intelligent scoring, tiering, and analytics.</p>
      </div>
      <TrustBanner />
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mt-6">
        {stats.map((s, i) => (
          <StatCard key={i} {...s} />
        ))}
      </div>
    </div>
  );
}
