"use client";
import { cn } from "@/lib/utils";

interface FairnessGaugeProps {
  score: number;
  rating: string;
}

export default function FairnessGauge({ score, rating }: FairnessGaugeProps) {
  const getColor = () => {
    switch (rating) {
      case "underpaid": return { bg: "bg-red-500", text: "text-red-600", label: "Underpaid" };
      case "fair": return { bg: "bg-yellow-500", text: "text-yellow-600", label: "Fair" };
      case "above_market": return { bg: "bg-green-500", text: "text-green-600", label: "Above Market" };
      case "excellent": return { bg: "bg-blue-500", text: "text-blue-600", label: "Excellent" };
      default: return { bg: "bg-gray-500", text: "text-gray-600", label: "Unknown" };
    }
  };

  const color = getColor();

  return (
    <div className="bg-white rounded-lg border p-6 text-center">
      <h3 className="text-sm font-medium text-gray-500 mb-4">Fairness Score</h3>
      <div className="relative w-40 h-40 mx-auto mb-4">
        <svg className="w-full h-full transform -rotate-90" viewBox="0 0 120 120">
          <circle cx="60" cy="60" r="50" fill="none" stroke="#e5e7eb" strokeWidth="10" />
          <circle
            cx="60" cy="60" r="50" fill="none"
            stroke={rating === "underpaid" ? "#ef4444" : rating === "fair" ? "#eab308" : rating === "above_market" ? "#22c55e" : "#3b82f6"}
            strokeWidth="10"
            strokeDasharray={`${(score / 100) * 314} 314`}
            strokeLinecap="round"
          />
        </svg>
        <div className="absolute inset-0 flex flex-col items-center justify-center">
          <span className={cn("text-3xl font-bold", color.text)}>{score}</span>
          <span className="text-xs text-gray-500">/100</span>
        </div>
      </div>
      <span className={cn("inline-block px-4 py-1 rounded-full text-sm font-semibold",
        rating === "underpaid" ? "bg-red-100 text-red-700" :
        rating === "fair" ? "bg-yellow-100 text-yellow-700" :
        rating === "above_market" ? "bg-green-100 text-green-700" :
        "bg-blue-100 text-blue-700"
      )}>
        {color.label}
      </span>
    </div>
  );
}
