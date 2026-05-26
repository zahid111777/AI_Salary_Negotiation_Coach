"use client";
import { formatCurrency } from "@/lib/utils";

interface CounterOfferCardProps {
  counterMin: number;
  counterMax: number;
  justification: string;
  currency?: string;
}

export default function CounterOfferCard({ counterMin, counterMax, justification, currency = "USD" }: CounterOfferCardProps) {
  return (
    <div className="bg-emerald-50 border border-emerald-200 rounded-lg p-6">
      <h3 className="text-sm font-medium text-emerald-700 mb-2">💰 Recommended Counter Offer</h3>
      <div className="flex items-baseline gap-2 mb-4">
        <span className="text-3xl font-bold text-emerald-700">{formatCurrency(counterMin, currency)}</span>
        <span className="text-gray-400">—</span>
        <span className="text-3xl font-bold text-emerald-700">{formatCurrency(counterMax, currency)}</span>
      </div>
      <p className="text-sm text-gray-600">{justification}</p>
    </div>
  );
}
