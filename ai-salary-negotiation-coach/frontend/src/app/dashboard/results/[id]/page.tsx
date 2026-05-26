"use client";
import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import Link from "next/link";
import { useOffers, Offer } from "@/hooks/useOffers";
import { formatCurrency } from "@/lib/utils";
import FairnessGauge from "@/components/FairnessGauge";
import SalaryRangeChart from "@/components/SalaryRangeChart";
import BenchmarkCard from "@/components/BenchmarkCard";
import CounterOfferCard from "@/components/CounterOfferCard";
import NegotiationScriptCard from "@/components/NegotiationScriptCard";
import { MessageSquare, Download } from "lucide-react";
import api from "@/lib/api";

export default function ResultsPage() {
  const params = useParams();
  const id = Number(params.id);
  const { getOffer } = useOffers();
  const [offer, setOffer] = useState<Offer | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const load = async () => {
      try {
        const data = await getOffer(id);
        setOffer(data);
      } catch {
        // handle error
      }
      setLoading(false);
    };
    load();
  }, [id, getOffer]);

  const downloadCheatsheet = async () => {
    try {
      const res = await api.get(`/export/${id}/cheatsheet`, { responseType: "blob" });
      const url = window.URL.createObjectURL(new Blob([res.data]));
      const a = document.createElement("a");
      a.href = url;
      a.download = `negotiation_cheatsheet_${id}.pdf`;
      a.click();
      window.URL.revokeObjectURL(url);
    } catch {
      alert("Failed to download cheatsheet");
    }
  };

  if (loading) return <div className="flex items-center justify-center h-64"><div className="animate-spin w-8 h-8 border-4 border-emerald-500 border-t-transparent rounded-full" /></div>;
  if (!offer) return <div className="text-center py-20 text-gray-500">Offer not found</div>;

  const scripts = offer.negotiation_scripts ? JSON.parse(offer.negotiation_scripts) : null;
  const talkingPoints = offer.talking_points ? JSON.parse(offer.talking_points) : [];
  const benefits = offer.benefits_advice ? JSON.parse(offer.benefits_advice) : {};

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-slate-800">{offer.job_title}</h1>
          <p className="text-gray-500">{offer.company_name || "Unknown Company"} · {offer.city}, {offer.country}</p>
        </div>
        <div className="flex gap-3">
          <button onClick={downloadCheatsheet} className="flex items-center gap-2 px-4 py-2 border border-gray-300 rounded-lg text-gray-700 hover:bg-gray-50 text-sm">
            <Download size={16} /> Cheat Sheet
          </button>
          <Link href={`/dashboard/negotiate/${offer.id}`} className="flex items-center gap-2 px-4 py-2 bg-emerald-600 text-white rounded-lg hover:bg-emerald-700 text-sm">
            <MessageSquare size={16} /> Practice Negotiation
          </Link>
        </div>
      </div>

      {/* Gauges */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <FairnessGauge score={offer.fairness_score || 0} rating={offer.fairness_rating || "unknown"} />
        <BenchmarkCard marketLow={offer.market_low || 0} marketMid={offer.market_mid || 0} marketHigh={offer.market_high || 0} currency={offer.currency} />
        <div className="bg-white rounded-lg border p-6">
          <h3 className="text-sm font-medium text-gray-500 mb-4">Offer Details</h3>
          <div className="space-y-2 text-sm">
            <div className="flex justify-between"><span className="text-gray-500">Offered Salary</span><span className="font-semibold">{formatCurrency(offer.offered_salary, offer.currency)}</span></div>
            <div className="flex justify-between"><span className="text-gray-500">Experience</span><span>{offer.years_of_experience} years</span></div>
            <div className="flex justify-between"><span className="text-gray-500">Education</span><span className="capitalize">{offer.education_level}</span></div>
            <div className="flex justify-between"><span className="text-gray-500">Industry</span><span>{offer.industry}</span></div>
            <div className="flex justify-between"><span className="text-gray-500">Provider</span><span className="text-xs bg-gray-100 px-2 py-0.5 rounded">{offer.llm_provider_used}</span></div>
          </div>
        </div>
      </div>

      {/* Chart */}
      {offer.market_low && offer.market_mid && offer.market_high && (
        <SalaryRangeChart
          marketLow={offer.market_low} marketMid={offer.market_mid} marketHigh={offer.market_high}
          offered={offer.offered_salary} currency={offer.currency}
        />
      )}

      {/* Counter Offer */}
      {offer.recommended_counter_min && offer.recommended_counter_max && (
        <CounterOfferCard
          counterMin={offer.recommended_counter_min} counterMax={offer.recommended_counter_max}
          justification={offer.counter_justification || ""} currency={offer.currency}
        />
      )}

      {/* Scripts */}
      {scripts && <NegotiationScriptCard scripts={scripts} />}

      {/* Talking Points */}
      {talkingPoints.length > 0 && (
        <div className="bg-white rounded-lg border p-6">
          <h3 className="text-sm font-medium text-gray-500 mb-4">🎯 Key Talking Points</h3>
          <ul className="space-y-2">
            {talkingPoints.map((point: string, i: number) => (
              <li key={i} className="flex items-start gap-2 text-sm text-gray-700">
                <span className="text-emerald-500 mt-0.5">•</span> {point}
              </li>
            ))}
          </ul>
        </div>
      )}

      {/* Benefits Advice */}
      {benefits.if_salary_firm && (
        <div className="bg-blue-50 border border-blue-200 rounded-lg p-6">
          <h3 className="text-sm font-medium text-blue-700 mb-3">🔄 If Salary Is Firm</h3>
          <p className="text-sm text-blue-800 mb-3">{benefits.if_salary_firm}</p>
          {benefits.recommended_asks && (
            <div className="flex flex-wrap gap-2">
              {benefits.recommended_asks.map((ask: string, i: number) => (
                <span key={i} className="bg-blue-100 text-blue-700 px-3 py-1 rounded-full text-xs font-medium">{ask}</span>
              ))}
            </div>
          )}
        </div>
      )}
    </div>
  );
}
