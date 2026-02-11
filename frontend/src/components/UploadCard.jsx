import React from 'react';

export default function UploadCard({ file, loading, dragActive, onFileChange, onDrop, onDrag, onRemove, onButtonClick, onSubmit, inputRef }) {
  return (
    <form onSubmit={onSubmit} className="w-full max-w-xl mx-auto mb-8">
      <div
        className={`rounded-2xl border-2 border-dashed ${dragActive ? 'border-indigo-400 bg-indigo-50' : 'border-gray-200 bg-white dark:bg-gray-800'} p-10 flex flex-col items-center justify-center transition-all duration-300 relative cursor-pointer group`}
        onClick={onButtonClick}
        onDragEnter={onDrag}
        onDragLeave={onDrag}
        onDragOver={onDrag}
        onDrop={onDrop}
        style={{ minHeight: 180 }}
      >
        <input
          type="file"
          accept=".xlsx"
          onChange={onFileChange}
          className="hidden"
          ref={inputRef}
        />
        <div className="flex flex-col items-center gap-2 pointer-events-none">
          <span className="text-5xl text-indigo-400 group-hover:text-indigo-600 transition">📤</span>
          <span className="text-lg font-semibold text-indigo-700 dark:text-indigo-300">Drag & drop your Excel file here</span>
          <span className="text-sm text-gray-500">or click to select</span>
          {file && (
            <div className="mt-3 flex flex-col items-center gap-1">
              <span className="text-green-600 font-medium flex items-center gap-2">{file.name} <span className="text-xs bg-emerald-100 text-emerald-700 px-2 py-0.5 rounded-full">{(file.size/1024/1024).toFixed(2)} MB</span></span>
              <button type="button" onClick={onRemove} className="text-xs text-red-500 hover:underline mt-1">Remove</button>
            </div>
          )}
        </div>
        {loading && (
          <div className="absolute inset-0 bg-white/80 dark:bg-gray-900/80 flex items-center justify-center rounded-2xl">
            <span className="text-indigo-700 dark:text-indigo-300 font-bold animate-pulse">Processing...</span>
          </div>
        )}
      </div>
      <button
        type="submit"
        disabled={loading || !file}
        className="w-full mt-6 py-3 bg-indigo-600 hover:bg-indigo-700 text-white font-bold rounded-xl shadow transition-all duration-300 text-lg disabled:opacity-60 disabled:cursor-not-allowed transform hover:scale-[1.03]"
      >
        {loading ? 'Processing...' : 'Upload & Enrich'}
      </button>
    </form>
  );
}
