"use client";
import { formatCurrency } from "@/lib/utils";

interface BenchmarkCardProps {
  marketLow: number;
  marketMid: number;
  marketHigh: number;
  currency?: string;
}

export default function BenchmarkCard({ marketLow, marketMid, marketHigh, currency = "USD" }: BenchmarkCardProps) {
  return (
    <div className="bg-white rounded-lg border p-6">
      <h3 className="text-sm font-medium text-gray-500 mb-4">Market Benchmark</h3>
      <div className="grid grid-cols-3 gap-4 text-center">
        <div>
          <p className="text-xs text-gray-400 uppercase">Low</p>
          <p className="text-lg font-semibold text-yellow-600">{formatCurrency(marketLow, currency)}</p>
        </div>
        <div>
          <p className="text-xs text-gray-400 uppercase">Mid</p>
          <p className="text-lg font-semibold text-emerald-600">{formatCurrency(marketMid, currency)}</p>
        </div>
        <div>
          <p className="text-xs text-gray-400 uppercase">High</p>
          <p className="text-lg font-semibold text-blue-600">{formatCurrency(marketHigh, currency)}</p>
        </div>
      </div>
      <p className="text-xs text-gray-400 mt-4 italic">
        ⚠️ AI-estimated benchmarks. Verify with Glassdoor, LinkedIn Salary, or Levels.fyi
      </p>
    </div>
  );
}
