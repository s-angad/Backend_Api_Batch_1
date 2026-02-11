import React from "react";
import { NavLink } from "react-router-dom";
import { BarChart2, UploadCloud, Activity, FileText, Settings } from "lucide-react";

const navItems = [
  { to: "/", label: "Dashboard", icon: <BarChart2 /> },
  { to: "/upload", label: "Upload", icon: <UploadCloud /> },
  { to: "/analytics", label: "Analytics", icon: <Activity /> },
  { to: "/reports", label: "Reports", icon: <FileText /> },
  { to: "/settings", label: "Settings", icon: <Settings /> },
];

export default function Sidebar() {
  return (
    <aside className="w-20 md:w-56 bg-white dark:bg-gray-950 border-r border-gray-200 dark:border-gray-800 flex flex-col py-6 px-2 shadow-sm min-h-screen">
      <div className="mb-8 flex items-center justify-center">
        <span className="text-indigo-600 font-extrabold text-2xl tracking-tight">PPE</span>
      </div>
      <nav className="flex-1 flex flex-col gap-2">
        {navItems.map(({ to, label, icon }) => (
          <NavLink
            key={to}
            to={to}
            className={({ isActive }) =>
              `flex items-center gap-3 px-4 py-2 rounded-lg font-medium transition hover:bg-indigo-50 dark:hover:bg-gray-800 ${
                isActive
                  ? 'bg-indigo-100 dark:bg-indigo-900 text-indigo-700 dark:text-indigo-300'
                  : 'text-gray-700 dark:text-gray-300'
              }`
            }
            end
          >
            <span className="text-xl">{icon}</span>
            <span className="hidden md:inline">{label}</span>
          </NavLink>
        ))}
      </nav>
    </aside>
  );
}
