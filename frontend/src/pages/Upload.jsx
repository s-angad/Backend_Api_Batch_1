
import React, { useState } from "react";
import UploadArea from "../components/UploadArea";
import ProgressTracker from "../components/ProgressTracker";
import StatCard from "../components/StatCard";
import { CheckCircle } from "lucide-react";

export default function Upload() {
  const [file, setFile] = useState(null);
  const [isDragging, setIsDragging] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [step, setStep] = useState(0);
  const [error, setError] = useState("");
  const [summary, setSummary] = useState(null);
  const [downloadUrl, setDownloadUrl] = useState("");

  const handleUpload = async () => {
    if (!file) return;
    setIsLoading(true);
    setStep(0);
    setError("");
    setSummary(null);
    setDownloadUrl("");
    try {
      const formData = new FormData();
      formData.append("excel", file);
      const response = await fetch("http://localhost:5001/enrich", {
        method: "POST",
        body: formData,
      });
      if (!response.ok) {
        const errJson = await response.json().catch(() => ({}));
        throw new Error(errJson.validation_errors ? errJson.validation_errors.join(", ") : "Upload failed.");
      }
      setStep(1);
      const blob = await response.blob();
      setStep(2);
      const zip = await import("jszip");
      const jszip = new zip.default();
      const zipContent = await jszip.loadAsync(blob);
      setStep(3);
      const summaryFile = zipContent.file("summary.json");
      const enrichedFile = zipContent.file("enriched.xlsx");
      if (summaryFile) {
        const summaryText = await summaryFile.async("string");
        setSummary(JSON.parse(summaryText));
      }
      if (enrichedFile) {
        const enrichedBlob = await enrichedFile.async("blob");
        setDownloadUrl(URL.createObjectURL(new Blob([enrichedBlob])));
      }
      setStep(4);
    } catch (err) {
      setError("Failed to process file. " + (err.message || err));
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="max-w-2xl mx-auto">
      <h2 className="text-2xl font-bold text-indigo-700 mb-4">Upload Excel File</h2>
      <UploadArea file={file} onFileChange={setFile} onRemove={() => setFile(null)} isDragging={isDragging} setIsDragging={setIsDragging} />
      <button
        className="mt-6 bg-indigo-600 hover:bg-indigo-700 text-white font-bold py-2 px-8 rounded-lg shadow-lg transition text-lg disabled:opacity-60 w-full"
        disabled={!file || isLoading}
        onClick={handleUpload}
      >
        {isLoading ? "Processing..." : "Upload & Enrich"}
      </button>
      {isLoading && <ProgressTracker currentStep={step} isLoading={isLoading} />}
      {error && <div className="mt-4 text-red-600 text-center font-semibold">{error}</div>}
      {summary && (
        <div className="mt-8 bg-emerald-50 border-l-4 border-emerald-400 p-6 rounded-xl flex flex-col items-center shadow">
          <CheckCircle className="text-emerald-500 w-10 h-10 mb-2" />
          <div className="text-lg font-bold text-emerald-700 mb-1">Success!</div>
          <div className="text-gray-700 mb-2">Total students processed: <span className="font-semibold">{summary.total_students}</span></div>
          <div className="text-gray-700 mb-2">Tier Distribution: {Object.entries(summary.tier_distribution || {}).map(([tier, count]) => `${tier}: ${count}`).join(", ")}</div>
          {downloadUrl && <a href={downloadUrl} download="enriched.xlsx" className="mt-2 bg-indigo-600 hover:bg-indigo-700 text-white font-semibold py-2 px-6 rounded-lg shadow transition">Download Excel</a>}
        </div>
      )}
    </div>
  );
}
