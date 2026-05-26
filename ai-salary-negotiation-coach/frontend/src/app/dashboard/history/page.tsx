"use client";
import { useEffect, useState } from "react";
import Link from "next/link";
import { useOffers } from "@/hooks/useOffers";
import { useNegotiation } from "@/hooks/useNegotiation";
import { formatCurrency, formatDate, getFairnessColor } from "@/lib/utils";
import { Trash2, ExternalLink } from "lucide-react";

export default function HistoryPage() {
  const { offers, fetchOffers, deleteOffer } = useOffers();
  const { sessions, fetchSessions } = useNegotiation();
  const [tab, setTab] = useState<"offers" | "sessions">("offers");

  useEffect(() => {
    fetchOffers();
    fetchSessions();
  }, [fetchOffers, fetchSessions]);

  const handleDelete = async (id: number) => {
    if (confirm("Delete this offer and all associated sessions?")) {
      await deleteOffer(id);
    }
  };

  return (
    <div>
      <h1 className="text-2xl font-bold text-slate-800 mb-6">History</h1>

      {/* Tabs */}
      <div className="flex gap-1 mb-6 bg-gray-100 rounded-lg p-1 w-fit">
        <button
          onClick={() => setTab("offers")}
          className={`px-4 py-2 rounded-md text-sm font-medium transition-colors ${tab === "offers" ? "bg-white shadow text-emerald-700" : "text-gray-500"}`}
        >
          Offer Analyses ({offers.length})
        </button>
        <button
          onClick={() => setTab("sessions")}
          className={`px-4 py-2 rounded-md text-sm font-medium transition-colors ${tab === "sessions" ? "bg-white shadow text-emerald-700" : "text-gray-500"}`}
        >
          Negotiation Sessions ({sessions.length})
        </button>
      </div>

      {tab === "offers" && (
        <div className="bg-white rounded-lg border divide-y">
          {offers.length === 0 ? (
            <div className="p-8 text-center text-gray-400">No offers analyzed yet.</div>
          ) : (
            offers.map((offer) => (
              <div key={offer.id} className="flex items-center justify-between p-4 hover:bg-gray-50">
                <Link href={`/dashboard/results/${offer.id}`} className="flex-1">
                  <div className="flex items-center justify-between">
                    <div>
                      <p className="font-medium text-slate-800">{offer.job_title}</p>
                      <p className="text-sm text-gray-500">{offer.company_name || "Unknown"} · {formatDate(offer.created_at)}</p>
                    </div>
                    <div className="text-right mr-4">
                      <p className="font-semibold">{formatCurrency(offer.offered_salary, offer.currency)}</p>
                      {offer.fairness_rating && (
                        <p className={`text-xs font-medium capitalize ${getFairnessColor(offer.fairness_rating)}`}>
                          {offer.fairness_rating.replace("_", " ")} ({offer.fairness_score}/100)
                        </p>
                      )}
                    </div>
                  </div>
                </Link>
                <button onClick={() => handleDelete(offer.id)} className="text-gray-400 hover:text-red-500 p-2" title="Delete">
                  <Trash2 size={16} />
                </button>
              </div>
            ))
          )}
        </div>
      )}

      {tab === "sessions" && (
        <div className="bg-white rounded-lg border divide-y">
          {sessions.length === 0 ? (
            <div className="p-8 text-center text-gray-400">No negotiation sessions yet.</div>
          ) : (
            sessions.map((session) => (
              <Link key={session.id} href={`/dashboard/negotiate/${session.offer_id}`} className="flex items-center justify-between p-4 hover:bg-gray-50 block">
                <div>
                  <p className="font-medium text-slate-800">Session #{session.id}</p>
                  <p className="text-sm text-gray-500">
                    {session.company_persona} persona · {session.total_messages} messages · {formatDate(session.started_at)}
                  </p>
                </div>
                <div className="text-right flex items-center gap-3">
                  <div>
                    <span className={`text-xs px-2 py-1 rounded-full font-medium ${
                      session.status === "completed" ? "bg-green-100 text-green-700" :
                      session.status === "in_progress" ? "bg-yellow-100 text-yellow-700" : "bg-gray-100 text-gray-500"
                    }`}>
                      {session.status.replace("_", " ")}
                    </span>
                    {session.performance_score && (
                      <p className="text-sm font-semibold text-emerald-600 mt-1">Score: {session.performance_score}/100</p>
                    )}
                  </div>
                  <ExternalLink size={14} className="text-gray-400" />
                </div>
              </Link>
            ))
          )}
        </div>
      )}
    </div>
  );
}
