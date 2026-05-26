"use client";
import { useState } from "react";
import api from "@/lib/api";
import { CheckCircle, XCircle, Loader2, Key } from "lucide-react";

export default function ProviderSettings() {
  const [providers, setProviders] = useState({
    preferred_provider: "auto",
    groq_api_key: "",
    openrouter_api_key: "",
    openai_api_key: "",
    gemini_api_key: "",
  });
  const [status, setStatus] = useState<Record<string, boolean>>({});
  const [testing, setTesting] = useState<string | null>(null);
  const [saving, setSaving] = useState(false);
  const [message, setMessage] = useState("");

  const testProvider = async (provider: string) => {
    setTesting(provider);
    try {
      const res = await api.post("/settings/providers/test", { provider });
      setStatus((prev) => ({ ...prev, [provider]: res.data.success }));
    } catch {
      setStatus((prev) => ({ ...prev, [provider]: false }));
    }
    setTesting(null);
  };

  const saveSettings = async () => {
    setSaving(true);
    try {
      await api.put("/settings/providers", providers);
      setMessage("Settings saved!");
      setTimeout(() => setMessage(""), 3000);
    } catch {
      setMessage("Failed to save settings");
    }
    setSaving(false);
  };

  const PROVIDERS = [
    { key: "groq", label: "Groq", field: "groq_api_key" as const },
    { key: "openrouter", label: "OpenRouter", field: "openrouter_api_key" as const },
    { key: "openai", label: "OpenAI", field: "openai_api_key" as const },
    { key: "gemini", label: "Google Gemini", field: "gemini_api_key" as const },
  ];

  return (
    <div className="space-y-6">
      <div>
        <label className="block text-sm font-medium text-gray-700 mb-1">Preferred Provider</label>
        <select
          value={providers.preferred_provider}
          onChange={(e) => setProviders({ ...providers, preferred_provider: e.target.value })}
          className="w-full max-w-xs px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500"
        >
          <option value="auto">Auto (priority chain)</option>
          <option value="groq">Groq</option>
          <option value="openrouter">OpenRouter</option>
          <option value="openai">OpenAI</option>
          <option value="gemini">Gemini</option>
        </select>
      </div>

      {PROVIDERS.map((p) => (
        <div key={p.key} className="bg-white border rounded-lg p-4">
          <div className="flex items-center justify-between mb-2">
            <div className="flex items-center gap-2">
              <Key size={16} className="text-gray-400" />
              <span className="font-medium text-sm">{p.label}</span>
              {status[p.key] === true && <CheckCircle size={16} className="text-green-500" />}
              {status[p.key] === false && <XCircle size={16} className="text-red-500" />}
            </div>
            <button
              onClick={() => testProvider(p.key)}
              disabled={testing === p.key}
              className="text-xs px-3 py-1 border border-emerald-200 text-emerald-600 rounded hover:bg-emerald-50 disabled:opacity-50 flex items-center gap-1"
            >
              {testing === p.key ? <Loader2 size={12} className="animate-spin" /> : null}
              Test
            </button>
          </div>
          <input
            type="password"
            value={providers[p.field]}
            onChange={(e) => setProviders({ ...providers, [p.field]: e.target.value })}
            className="w-full px-3 py-2 border border-gray-300 rounded-lg text-sm focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500"
            placeholder="Enter API key (leave empty to keep existing)"
          />
        </div>
      ))}

      <div className="flex items-center gap-3">
        <button
          onClick={saveSettings}
          disabled={saving}
          className="px-6 py-2 bg-emerald-600 text-white rounded-lg hover:bg-emerald-700 disabled:opacity-50"
        >
          {saving ? "Saving..." : "Save Settings"}
        </button>
        {message && <span className="text-sm text-emerald-600">{message}</span>}
      </div>
    </div>
  );
}
