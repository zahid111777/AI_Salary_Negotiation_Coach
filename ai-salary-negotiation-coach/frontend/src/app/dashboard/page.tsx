"use client";
import { useEffect } from "react";
import Link from "next/link";
import { useOffers } from "@/hooks/useOffers";
import { useNegotiation } from "@/hooks/useNegotiation";
import { useAuthStore } from "@/lib/auth";
import { formatCurrency, formatDate, getFairnessColor } from "@/lib/utils";
import { PlusCircle, BarChart3, MessageSquare, Trophy } from "lucide-react";

export default function DashboardPage() {
  const { user } = useAuthStore();
  const { offers, fetchOffers } = useOffers();
  const { sessions, fetchSessions } = useNegotiation();

  useEffect(() => {
    fetchOffers();
    fetchSessions();
  }, [fetchOffers, fetchSessions]);

  const completedSessions = sessions.filter((s) => s.status === "completed");
  const avgScore = completedSessions.length
    ? Math.round(completedSessions.reduce((a, s) => a + (s.performance_score || 0), 0) / completedSessions.length)
    : null;

  return (
    <div>
      <div className="mb-8">
        <h1 className="text-2xl font-bold text-slate-800">Welcome back, {user?.full_name?.split(" ")[0]}!</h1>
        <p className="text-gray-500 text-sm mt-1">Your negotiation dashboard</p>
      </div>

      {/* Stats */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
        <div className="bg-white rounded-lg border p-4">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 bg-emerald-100 rounded-lg flex items-center justify-center">
              <BarChart3 size={20} className="text-emerald-600" />
            </div>
            <div>
              <p className="text-2xl font-bold text-slate-800">{offers.length}</p>
              <p className="text-xs text-gray-500">Offers Analyzed</p>
            </div>
          </div>
        </div>
        <div className="bg-white rounded-lg border p-4">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 bg-blue-100 rounded-lg flex items-center justify-center">
              <MessageSquare size={20} className="text-blue-600" />
            </div>
            <div>
              <p className="text-2xl font-bold text-slate-800">{sessions.length}</p>
              <p className="text-xs text-gray-500">Mock Sessions</p>
            </div>
          </div>
        </div>
        <div className="bg-white rounded-lg border p-4">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 bg-yellow-100 rounded-lg flex items-center justify-center">
              <Trophy size={20} className="text-yellow-600" />
            </div>
            <div>
              <p className="text-2xl font-bold text-slate-800">{avgScore ?? "—"}</p>
              <p className="text-xs text-gray-500">Avg Score</p>
            </div>
          </div>
        </div>
        <Link href="/dashboard/analyze" className="bg-emerald-600 hover:bg-emerald-700 rounded-lg p-4 text-white flex items-center gap-3 transition-colors">
          <PlusCircle size={24} />
          <div>
            <p className="font-semibold">New Analysis</p>
            <p className="text-xs text-emerald-200">Analyze an offer</p>
          </div>
        </Link>
      </div>

      {/* Recent Offers */}
      <div className="bg-white rounded-lg border">
        <div className="p-4 border-b flex items-center justify-between">
          <h2 className="font-semibold text-slate-800">Recent Analyses</h2>
          <Link href="/dashboard/history" className="text-sm text-emerald-600 hover:underline">View All</Link>
        </div>
        {offers.length === 0 ? (
          <div className="p-8 text-center text-gray-400">
            <p>No offers analyzed yet.</p>
            <Link href="/dashboard/analyze" className="text-emerald-600 hover:underline text-sm mt-2 inline-block">
              Analyze your first offer →
            </Link>
          </div>
        ) : (
          <div className="divide-y">
            {offers.slice(0, 5).map((offer) => (
              <Link key={offer.id} href={`/dashboard/results/${offer.id}`} className="flex items-center justify-between p-4 hover:bg-gray-50 transition-colors">
                <div>
                  <p className="font-medium text-slate-800">{offer.job_title}</p>
                  <p className="text-sm text-gray-500">{offer.company_name || "Unknown Company"}</p>
                </div>
                <div className="text-right">
                  <p className="font-semibold">{formatCurrency(offer.offered_salary, offer.currency)}</p>
                  {offer.fairness_rating && (
                    <p className={`text-xs font-medium capitalize ${getFairnessColor(offer.fairness_rating)}`}>
                      {offer.fairness_rating.replace("_", " ")}
                    </p>
                  )}
                </div>
              </Link>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
