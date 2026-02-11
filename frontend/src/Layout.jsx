import React from "react";
import Sidebar from "./components/Sidebar";
import DarkModeToggle from "./components/DarkModeToggle";

export default function Layout({ children }) {
  return (
    <div className="flex min-h-screen bg-gray-50 dark:bg-gray-900 transition-colors">
      <Sidebar />
      <div className="flex-1 flex flex-col min-h-screen">
        <header className="flex justify-end items-center p-4">
          <DarkModeToggle />
        </header>
        <main className="flex-1 px-4 md:px-8 py-4">{children}</main>
      </div>
    </div>
  );
}
