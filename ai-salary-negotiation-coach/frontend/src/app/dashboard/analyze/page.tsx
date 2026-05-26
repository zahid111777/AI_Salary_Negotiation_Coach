"use client";
import { useState } from "react";
import { useRouter } from "next/navigation";
import OfferForm from "@/components/OfferForm";
import ProcessingAnimation from "@/components/ProcessingAnimation";
import { useOffers } from "@/hooks/useOffers";

export default function AnalyzePage() {
  const [processing, setProcessing] = useState(false);
  const [error, setError] = useState("");
  const { analyzeOffer } = useOffers();
  const router = useRouter();

  const handleSubmit = async (data: Parameters<typeof analyzeOffer>[0]) => {
    setProcessing(true);
    setError("");
    try {
      const result = await analyzeOffer(data);
      router.push(`/dashboard/results/${result.id}`);
    } catch (err: unknown) {
      if (err && typeof err === "object" && "response" in err) {
        const axiosErr = err as { response?: { data?: { detail?: string } } };
        setError(axiosErr.response?.data?.detail || "Analysis failed. Please try again.");
      } else {
        setError("Analysis failed. Please try again.");
      }
      setProcessing(false);
    }
  };

  if (processing) return <ProcessingAnimation />;

  return (
    <div>
      <div className="mb-8">
        <h1 className="text-2xl font-bold text-slate-800">Analyze Your Offer</h1>
        <p className="text-gray-500 text-sm mt-1">Enter your job offer details for AI-powered analysis</p>
      </div>
      {error && (
        <div className="bg-red-50 border border-red-200 text-red-600 text-sm px-4 py-3 rounded-lg mb-6">{error}</div>
      )}
      <div className="bg-white rounded-lg border p-6">
        <OfferForm onSubmit={handleSubmit} loading={processing} />
      </div>
    </div>
  );
}
