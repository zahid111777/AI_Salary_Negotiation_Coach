"use client";
import { useState, useCallback } from "react";
import api from "@/lib/api";

export interface Message {
  id: number;
  session_id: number;
  role: string;
  content: string;
  created_at: string;
}

export interface Session {
  id: number;
  user_id: number;
  offer_id: number;
  session_type: string;
  company_persona: string;
  total_messages: number;
  user_messages: number;
  final_outcome: string | null;
  performance_score: number | null;
  assertiveness_score: number | null;
  professionalism_score: number | null;
  clarity_score: number | null;
  strategy_score: number | null;
  feedback_summary: string | null;
  strong_moments: string | null;
  weak_moments: string | null;
  status: string;
  started_at: string;
  ended_at: string | null;
  messages?: Message[];
}

export function useNegotiation() {
  const [sessions, setSessions] = useState<Session[]>([]);
  const [loading, setLoading] = useState(false);

  const fetchSessions = useCallback(async () => {
    setLoading(true);
    try {
      const res = await api.get("/negotiate/sessions");
      setSessions(res.data);
    } catch {
      // ignore
    } finally {
      setLoading(false);
    }
  }, []);

  const startSession = useCallback(async (offerId: number, sessionType: string, persona: string) => {
    const res = await api.post("/negotiate/start", {
      offer_id: offerId,
      session_type: sessionType,
      company_persona: persona,
    });
    return res.data as Session;
  }, []);

  const getSession = useCallback(async (id: number) => {
    const res = await api.get(`/negotiate/sessions/${id}`);
    return res.data as Session;
  }, []);

  const sendMessage = useCallback(async (sessionId: number, content: string) => {
    const res = await api.post(`/negotiate/sessions/${sessionId}/message`, { content });
    return res.data as Message;
  }, []);

  const endSession = useCallback(async (sessionId: number) => {
    const res = await api.post(`/negotiate/sessions/${sessionId}/end`);
    return res.data as Session;
  }, []);

  const getScore = useCallback(async (sessionId: number) => {
    const res = await api.get(`/negotiate/sessions/${sessionId}/score`);
    return res.data;
  }, []);

  return { sessions, loading, fetchSessions, startSession, getSession, sendMessage, endSession, getScore };
}
