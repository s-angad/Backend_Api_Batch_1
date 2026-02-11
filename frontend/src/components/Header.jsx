import React from 'react';

export default function Header({ title, description, onToggleDark, darkMode }) {
  return (
    <header className="sticky top-0 z-20 h-16 bg-white dark:bg-gray-900 border-b shadow-sm flex items-center px-8 justify-between">
      <div>
        <h1 className="text-2xl font-semibold text-gray-800 dark:text-gray-100">{title}</h1>
        {description && <p className="text-gray-500 text-sm mt-0.5">{description}</p>}
      </div>
      <div className="flex items-center gap-4">
        <button
          onClick={onToggleDark}
          className="w-9 h-9 flex items-center justify-center rounded-full bg-gray-100 dark:bg-gray-800 hover:bg-indigo-100 dark:hover:bg-gray-700 transition"
          title="Toggle dark mode"
        >
          {darkMode ? (
            <span className="text-xl">🌙</span>
          ) : (
            <span className="text-xl">☀️</span>
          )}
        </button>
        <div className="w-9 h-9 rounded-full bg-gray-200 dark:bg-gray-700 flex items-center justify-center text-gray-400 font-bold text-lg">
          <span>U</span>
        </div>
      </div>
    </header>
  );
}
