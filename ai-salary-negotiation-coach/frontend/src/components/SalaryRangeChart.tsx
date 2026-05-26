"use client";
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, ReferenceLine } from "recharts";
import { formatCurrency } from "@/lib/utils";

interface SalaryRangeChartProps {
  marketLow: number;
  marketMid: number;
  marketHigh: number;
  offered: number;
  currency?: string;
}

export default function SalaryRangeChart({ marketLow, marketMid, marketHigh, offered, currency = "USD" }: SalaryRangeChartProps) {
  const data = [
    { name: "Market Low", value: marketLow, fill: "#fbbf24" },
    { name: "Your Offer", value: offered, fill: offered < marketLow ? "#ef4444" : offered < marketMid ? "#eab308" : "#22c55e" },
    { name: "Market Mid", value: marketMid, fill: "#059669" },
    { name: "Market High", value: marketHigh, fill: "#3b82f6" },
  ];

  return (
    <div className="bg-white rounded-lg border p-6">
      <h3 className="text-sm font-medium text-gray-500 mb-4">Salary Range Comparison</h3>
      <ResponsiveContainer width="100%" height={280}>
        <BarChart data={data} margin={{ top: 20, right: 30, left: 20, bottom: 5 }}>
          <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
          <XAxis dataKey="name" tick={{ fontSize: 12 }} />
          <YAxis tickFormatter={(v) => `$${(v / 1000).toFixed(0)}k`} tick={{ fontSize: 12 }} />
          <Tooltip formatter={(value: number) => formatCurrency(value, currency)} />
          <Bar dataKey="value" radius={[4, 4, 0, 0]}>
            {data.map((entry, index) => (
              <rect key={index} fill={entry.fill} />
            ))}
          </Bar>
        </BarChart>
      </ResponsiveContainer>
      <p className="text-xs text-gray-400 mt-2 text-center italic">
        ⚠️ AI-estimated benchmarks. Always verify with Glassdoor, LinkedIn Salary, or Levels.fyi
      </p>
    </div>
  );
}
