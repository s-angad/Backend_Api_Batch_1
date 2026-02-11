import React, { useRef } from "react";
import { UploadCloud, X } from "lucide-react";

export default function UploadArea({ file, onFileChange, onRemove, isDragging, setIsDragging }) {
  const inputRef = useRef();

  return (
    <div
      className={`border-2 border-dashed rounded-2xl p-8 flex flex-col items-center justify-center transition
        ${isDragging ? 'border-indigo-500 bg-indigo-50' : 'border-gray-300 bg-white dark:bg-gray-800'}`}
      onDragOver={e => { e.preventDefault(); setIsDragging(true); }}
      onDragLeave={e => { e.preventDefault(); setIsDragging(false); }}
      onDrop={e => {
        e.preventDefault();
        setIsDragging(false);
        if (e.dataTransfer.files && e.dataTransfer.files[0]) {
          onFileChange(e.dataTransfer.files[0]);
        }
      }}
      onClick={() => inputRef.current.click()}
      style={{ cursor: 'pointer' }}
    >
      <input
        ref={inputRef}
        type="file"
        accept=".xlsx"
        className="hidden"
        onChange={e => onFileChange(e.target.files[0])}
      />
      <UploadCloud className="w-12 h-12 text-indigo-400 mb-2" />
      <div className="text-lg font-semibold mb-1">Drag & drop Excel file here</div>
      <div className="text-sm text-gray-500 mb-2">or click to select</div>
      {file && (
        <div className="flex items-center gap-2 mt-4 bg-indigo-50 dark:bg-indigo-900 px-3 py-2 rounded-lg">
          <span className="font-mono text-indigo-700 dark:text-indigo-200 text-sm">{file.name}</span>
          <span className="text-xs text-gray-400">({(file.size / 1024).toFixed(1)} KB)</span>
          <button
            type="button"
            className="ml-2 text-red-500 hover:text-red-700"
            onClick={e => { e.stopPropagation(); onRemove(); }}
          >
            <X />
          </button>
        </div>
      )}
    </div>
  );
}
