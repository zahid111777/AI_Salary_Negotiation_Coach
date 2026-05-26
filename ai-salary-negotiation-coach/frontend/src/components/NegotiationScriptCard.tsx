"use client";
import { useState } from "react";
import { cn } from "@/lib/utils";
import { Copy, Check } from "lucide-react";

interface NegotiationScriptCardProps {
  scripts: {
    confident: string;
    diplomatic: string;
    collaborative: string;
  };
}

const TABS = [
  { key: "confident", label: "💪 Confident" },
  { key: "diplomatic", label: "🤝 Diplomatic" },
  { key: "collaborative", label: "🤗 Collaborative" },
] as const;

export default function NegotiationScriptCard({ scripts }: NegotiationScriptCardProps) {
  const [activeTab, setActiveTab] = useState<"confident" | "diplomatic" | "collaborative">("confident");
  const [copied, setCopied] = useState(false);

  const copyScript = () => {
    navigator.clipboard.writeText(scripts[activeTab]);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <div className="bg-white rounded-lg border p-6">
      <div className="flex items-center justify-between mb-4">
        <h3 className="text-sm font-medium text-gray-500">Negotiation Scripts</h3>
        <button onClick={copyScript} className="flex items-center gap-1 text-xs text-emerald-600 hover:text-emerald-700">
          {copied ? <Check size={14} /> : <Copy size={14} />}
          {copied ? "Copied!" : "Copy"}
        </button>
      </div>
      <div className="flex gap-1 mb-4 bg-gray-100 rounded-lg p-1">
        {TABS.map((tab) => (
          <button
            key={tab.key}
            onClick={() => setActiveTab(tab.key)}
            className={cn(
              "flex-1 py-2 px-3 rounded-md text-sm font-medium transition-colors",
              activeTab === tab.key ? "bg-white shadow text-emerald-700" : "text-gray-500 hover:text-gray-700"
            )}
          >
            {tab.label}
          </button>
        ))}
      </div>
      <div className="bg-gray-50 rounded-lg p-4">
        <p className="text-sm text-gray-700 whitespace-pre-wrap leading-relaxed">
          {scripts[activeTab]}
        </p>
      </div>
    </div>
  );
}
