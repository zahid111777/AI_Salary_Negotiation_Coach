"use client";
import { cn } from "@/lib/utils";

interface PerformanceScoreCardProps {
  overall: number;
  assertiveness: number;
  professionalism: number;
  clarity: number;
  strategy: number;
  feedback: string;
  strongMoments: Array<{ message_number: number; text_excerpt: string; explanation: string }>;
  weakMoments: Array<{ message_number: number; text_excerpt: string; explanation: string }>;
}

function ScoreBar({ label, score }: { label: string; score: number }) {
  const color = score >= 80 ? "bg-emerald-500" : score >= 60 ? "bg-yellow-500" : "bg-red-500";
  return (
    <div className="space-y-1">
      <div className="flex justify-between text-sm">
        <span className="text-gray-600">{label}</span>
        <span className="font-semibold">{score}/100</span>
      </div>
      <div className="h-2 bg-gray-100 rounded-full overflow-hidden">
        <div className={cn("h-full rounded-full transition-all", color)} style={{ width: `${score}%` }} />
      </div>
    </div>
  );
}

export default function PerformanceScoreCard({
  overall, assertiveness, professionalism, clarity, strategy,
  feedback, strongMoments, weakMoments
}: PerformanceScoreCardProps) {
  return (
    <div className="space-y-6">
      {/* Overall Score */}
      <div className="bg-white rounded-lg border p-6 text-center">
        <h3 className="text-sm text-gray-500 mb-3">Overall Performance</h3>
        <div className="relative w-32 h-32 mx-auto mb-3">
          <svg className="w-full h-full transform -rotate-90" viewBox="0 0 120 120">
            <circle cx="60" cy="60" r="50" fill="none" stroke="#e5e7eb" strokeWidth="10" />
            <circle cx="60" cy="60" r="50" fill="none"
              stroke={overall >= 80 ? "#22c55e" : overall >= 60 ? "#eab308" : "#ef4444"}
              strokeWidth="10" strokeDasharray={`${(overall / 100) * 314} 314`} strokeLinecap="round"
            />
          </svg>
          <div className="absolute inset-0 flex items-center justify-center">
            <span className="text-3xl font-bold">{overall}</span>
          </div>
        </div>
      </div>

      {/* Dimension Scores */}
      <div className="bg-white rounded-lg border p-6 space-y-4">
        <h3 className="text-sm font-medium text-gray-500">Score Breakdown</h3>
        <ScoreBar label="Assertiveness" score={assertiveness} />
        <ScoreBar label="Professionalism" score={professionalism} />
        <ScoreBar label="Clarity" score={clarity} />
        <ScoreBar label="Strategy" score={strategy} />
      </div>

      {/* Feedback */}
      <div className="bg-white rounded-lg border p-6">
        <h3 className="text-sm font-medium text-gray-500 mb-3">Feedback</h3>
        <p className="text-sm text-gray-700 leading-relaxed">{feedback}</p>
      </div>

      {/* Strong Moments */}
      {strongMoments.length > 0 && (
        <div className="bg-green-50 border border-green-200 rounded-lg p-6">
          <h3 className="text-sm font-medium text-green-700 mb-3">✅ Strong Moments</h3>
          {strongMoments.map((m, i) => (
            <div key={i} className="mb-3 last:mb-0">
              <p className="text-sm font-medium text-green-800 bg-green-100 px-3 py-1 rounded inline-block mb-1">
                &quot;{m.text_excerpt}&quot;
              </p>
              <p className="text-xs text-green-600">{m.explanation}</p>
            </div>
          ))}
        </div>
      )}

      {/* Weak Moments */}
      {weakMoments.length > 0 && (
        <div className="bg-red-50 border border-red-200 rounded-lg p-6">
          <h3 className="text-sm font-medium text-red-700 mb-3">⚠️ Areas to Improve</h3>
          {weakMoments.map((m, i) => (
            <div key={i} className="mb-3 last:mb-0">
              <p className="text-sm font-medium text-red-800 bg-red-100 px-3 py-1 rounded inline-block mb-1">
                &quot;{m.text_excerpt}&quot;
              </p>
              <p className="text-xs text-red-600">{m.explanation}</p>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
