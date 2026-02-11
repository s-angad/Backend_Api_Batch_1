import React from "react";
import { CheckCircle, Loader2 } from "lucide-react";

const steps = [
  "Validating Excel",
  "Scraping Profiles",
  "Calculating Scores",
  "Applying Tier Classification",
  "Generating Report"
];

export default function ProgressTracker({ currentStep, isLoading }) {
  return (
    <div className="flex flex-col gap-2 mt-6">
      {steps.map((step, idx) => (
        <div key={step} className="flex items-center gap-2">
          {currentStep > idx ? (
            <CheckCircle className="text-emerald-500 w-5 h-5" />
          ) : currentStep === idx && isLoading ? (
            <Loader2 className="animate-spin text-indigo-500 w-5 h-5" />
          ) : (
            <span className="w-5 h-5 border-2 border-gray-300 rounded-full" />
          )}
          <span className={`text-sm ${currentStep === idx ? 'font-bold text-indigo-700' : 'text-gray-500'}`}>
            {step}
          </span>
        </div>
      ))}
      <div className="w-full h-2 bg-gray-200 rounded-full mt-2 overflow-hidden">
        <div
          className="h-2 bg-indigo-500 transition-all"
          style={{ width: `${((currentStep + (isLoading ? 0.5 : 1)) / steps.length) * 100}%` }}
        />
      </div>
    </div>
  );
}
