"use client";
import { useEffect, useState } from "react";
import { useParams, useRouter } from "next/navigation";
import { useNegotiation, Message } from "@/hooks/useNegotiation";
import { useOffers, Offer } from "@/hooks/useOffers";
import MockNegotiationChat from "@/components/MockNegotiationChat";
import PerformanceScoreCard from "@/components/PerformanceScoreCard";
import Navbar from "@/components/Navbar";
import Link from "next/link";

export default function NegotiatePage() {
  const params = useParams();
  const offerId = Number(params.id);
  const router = useRouter();
  const { startSession, sendMessage, endSession } = useNegotiation();
  const { getOffer } = useOffers();

  const [offer, setOffer] = useState<Offer | null>(null);
  const [sessionId, setSessionId] = useState<number | null>(null);
  const [messages, setMessages] = useState<Message[]>([]);
  const [sending, setSending] = useState(false);
  const [showSetup, setShowSetup] = useState(true);
  const [showReport, setShowReport] = useState(false);
  const [report, setReport] = useState<{
    performance_score: number;
    assertiveness_score: number;
    professionalism_score: number;
    clarity_score: number;
    strategy_score: number;
    feedback_summary: string;
    strong_moments: string;
    weak_moments: string;
  } | null>(null);
  const [persona, setPersona] = useState("standard");
  const [sessionType, setSessionType] = useState("full_negotiation");
  const [talkingPoints, setTalkingPoints] = useState<string[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const load = async () => {
      try {
        const data = await getOffer(offerId);
        setOffer(data);
        if (data.talking_points) setTalkingPoints(JSON.parse(data.talking_points));
      } catch { /* */ }
      setLoading(false);
    };
    load();
  }, [offerId, getOffer]);

  const handleStart = async () => {
    setSending(true);
    try {
      const session = await startSession(offerId, sessionType, persona);
      setSessionId(session.id);
      setMessages(session.messages || []);
      setShowSetup(false);
    } catch (err) {
      alert("Failed to start session");
    }
    setSending(false);
  };

  const handleSendMessage = async (content: string) => {
    if (!sessionId) return;
    // Add user message immediately
    const userMsg: Message = { id: Date.now(), session_id: sessionId, role: "user", content, created_at: new Date().toISOString() };
    setMessages((prev) => [...prev, userMsg]);
    setSending(true);
    try {
      const hrResponse = await sendMessage(sessionId, content);
      setMessages((prev) => [...prev, hrResponse]);
    } catch {
      alert("Failed to send message");
    }
    setSending(false);
  };

  const handleEndSession = async () => {
    if (!sessionId) return;
    if (!confirm("End this negotiation session? Your performance will be scored.")) return;
    setSending(true);
    try {
      const result = await endSession(sessionId);
      setReport({
        performance_score: result.performance_score || 0,
        assertiveness_score: result.assertiveness_score || 0,
        professionalism_score: result.professionalism_score || 0,
        clarity_score: result.clarity_score || 0,
        strategy_score: result.strategy_score || 0,
        feedback_summary: result.feedback_summary || "",
        strong_moments: result.strong_moments || "[]",
        weak_moments: result.weak_moments || "[]",
      });
      setShowReport(true);
    } catch {
      alert("Failed to end session");
    }
    setSending(false);
  };

  if (loading) return (
    <>
      <Navbar />
      <div className="flex items-center justify-center h-[calc(100vh-4rem)]">
        <div className="animate-spin w-8 h-8 border-4 border-emerald-500 border-t-transparent rounded-full" />
      </div>
    </>
  );

  // Performance Report
  if (showReport && report) {
    return (
      <>
        <Navbar />
        <div className="max-w-2xl mx-auto p-6">
          <h1 className="text-2xl font-bold text-slate-800 mb-6">Performance Report</h1>
          <PerformanceScoreCard
            overall={report.performance_score}
            assertiveness={report.assertiveness_score}
            professionalism={report.professionalism_score}
            clarity={report.clarity_score}
            strategy={report.strategy_score}
            feedback={report.feedback_summary}
            strongMoments={JSON.parse(report.strong_moments)}
            weakMoments={JSON.parse(report.weak_moments)}
          />
          <div className="flex gap-3 mt-6">
            <button onClick={() => { setShowReport(false); setShowSetup(true); setMessages([]); setSessionId(null); }} className="px-6 py-2 bg-emerald-600 text-white rounded-lg hover:bg-emerald-700">
              Practice Again
            </button>
            <Link href={`/dashboard/results/${offerId}`} className="px-6 py-2 border border-gray-300 rounded-lg text-gray-700 hover:bg-gray-50">
              Back to Results
            </Link>
          </div>
        </div>
      </>
    );
  }

  // Setup Modal
  if (showSetup) {
    return (
      <>
        <Navbar />
        <div className="max-w-lg mx-auto p-6 mt-12">
          <div className="bg-white rounded-2xl border p-8">
            <h1 className="text-2xl font-bold text-slate-800 mb-2">Mock Negotiation Setup</h1>
            <p className="text-gray-500 text-sm mb-6">Configure your practice session for: <strong>{offer?.job_title}</strong></p>

            <div className="space-y-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">HR Persona</label>
                <div className="grid grid-cols-3 gap-3">
                  {[
                    { key: "flexible", label: "😊 Flexible", desc: "Willing to negotiate" },
                    { key: "standard", label: "🤝 Standard", desc: "Some flexibility" },
                    { key: "tough", label: "😤 Tough", desc: "Holds firm" },
                  ].map((p) => (
                    <button
                      key={p.key}
                      onClick={() => setPersona(p.key)}
                      className={`p-3 border rounded-lg text-center text-sm transition-colors ${
                        persona === p.key ? "border-emerald-500 bg-emerald-50" : "border-gray-200 hover:border-gray-300"
                      }`}
                    >
                      <div className="font-medium">{p.label}</div>
                      <div className="text-xs text-gray-400 mt-1">{p.desc}</div>
                    </button>
                  ))}
                </div>
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Session Type</label>
                <select
                  value={sessionType}
                  onChange={(e) => setSessionType(e.target.value)}
                  className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500"
                >
                  <option value="full_negotiation">Full Negotiation</option>
                  <option value="quick_practice">Quick Practice</option>
                  <option value="benefits_focus">Benefits Focus</option>
                </select>
              </div>
            </div>

            <button
              onClick={handleStart}
              disabled={sending}
              className="w-full mt-6 py-3 bg-emerald-600 text-white rounded-lg font-medium hover:bg-emerald-700 disabled:opacity-50"
            >
              {sending ? "Starting..." : "Start Negotiation"}
            </button>
          </div>
        </div>
      </>
    );
  }

  // Chat
  return (
    <MockNegotiationChat
      messages={messages}
      onSendMessage={handleSendMessage}
      onEndSession={handleEndSession}
      sending={sending}
      talkingPoints={talkingPoints}
    />
  );
}
