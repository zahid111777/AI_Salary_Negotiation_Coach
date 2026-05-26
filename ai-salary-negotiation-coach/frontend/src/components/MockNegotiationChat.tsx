"use client";
import { useState, useRef, useEffect } from "react";
import { Send, X, Lightbulb } from "lucide-react";
import type { Message } from "@/hooks/useNegotiation";

interface MockNegotiationChatProps {
  messages: Message[];
  onSendMessage: (content: string) => Promise<void>;
  onEndSession: () => void;
  sending: boolean;
  talkingPoints?: string[];
}

export default function MockNegotiationChat({ messages, onSendMessage, onEndSession, sending, talkingPoints }: MockNegotiationChatProps) {
  const [input, setInput] = useState("");
  const [showTips, setShowTips] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  const handleSend = async () => {
    if (!input.trim() || sending) return;
    const content = input.trim();
    setInput("");
    await onSendMessage(content);
  };

  return (
    <div className="flex flex-col h-[calc(100vh-4rem)] bg-gray-50">
      {/* Header */}
      <div className="bg-white border-b px-6 py-3 flex items-center justify-between">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 bg-slate-700 rounded-full flex items-center justify-center text-white font-bold">HR</div>
          <div>
            <p className="font-medium text-slate-800">HR Manager</p>
            <p className="text-xs text-gray-400">Mock Negotiation Session</p>
          </div>
        </div>
        <div className="flex items-center gap-3">
          <span className="text-xs text-gray-400">{messages.length} messages</span>
          <button onClick={() => setShowTips(!showTips)} className="p-2 text-gray-400 hover:text-emerald-600 rounded-lg hover:bg-emerald-50" title="Tips">
            <Lightbulb size={18} />
          </button>
          <button onClick={onEndSession} className="px-4 py-1.5 bg-red-50 text-red-600 rounded-lg text-sm hover:bg-red-100 flex items-center gap-1">
            <X size={14} /> End Session
          </button>
        </div>
      </div>

      <div className="flex flex-1 overflow-hidden">
        {/* Messages */}
        <div className="flex-1 overflow-y-auto px-6 py-4 space-y-4">
          {messages.map((msg) => (
            <div key={msg.id} className={`flex ${msg.role === "user" ? "justify-end" : "justify-start"}`}>
              <div className={`max-w-[70%] rounded-2xl px-4 py-3 ${
                msg.role === "user"
                  ? "bg-emerald-600 text-white rounded-br-sm"
                  : "bg-white border border-gray-200 text-gray-800 rounded-bl-sm"
              }`}>
                <p className="text-sm whitespace-pre-wrap">{msg.content}</p>
              </div>
            </div>
          ))}
          {sending && (
            <div className="flex justify-start">
              <div className="bg-white border border-gray-200 rounded-2xl rounded-bl-sm px-4 py-3">
                <div className="flex gap-1">
                  <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: "0ms" }} />
                  <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: "150ms" }} />
                  <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: "300ms" }} />
                </div>
              </div>
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>

        {/* Tips Sidebar */}
        {showTips && talkingPoints && (
          <div className="w-72 bg-white border-l p-4 overflow-y-auto">
            <h3 className="font-medium text-sm text-gray-700 mb-3">💡 Talking Points</h3>
            <ul className="space-y-2">
              {talkingPoints.map((point, i) => (
                <li key={i} className="text-xs text-gray-600 bg-emerald-50 p-2 rounded-lg">• {point}</li>
              ))}
            </ul>
          </div>
        )}
      </div>

      {/* Input */}
      <div className="bg-white border-t px-6 py-4">
        <div className="flex gap-3">
          <textarea
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => { if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); handleSend(); } }}
            className="flex-1 resize-none border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500 text-sm"
            placeholder="Type your negotiation response..."
            rows={2}
            disabled={sending}
          />
          <button
            onClick={handleSend}
            disabled={!input.trim() || sending}
            className="px-4 py-2 bg-emerald-600 text-white rounded-lg hover:bg-emerald-700 disabled:opacity-50 disabled:cursor-not-allowed self-end"
          >
            <Send size={18} />
          </button>
        </div>
      </div>
    </div>
  );
}
