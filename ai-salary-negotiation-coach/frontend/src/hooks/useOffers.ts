"use client";
import { useState, useCallback } from "react";
import api from "@/lib/api";

export interface Offer {
  id: number;
  user_id: number;
  job_title: string;
  company_name: string | null;
  industry: string;
  city: string;
  country: string;
  years_of_experience: number;
  education_level: string;
  skills: string;
  offered_salary: number;
  currency: string;
  additional_benefits: string;
  market_low: number | null;
  market_mid: number | null;
  market_high: number | null;
  fairness_rating: string | null;
  fairness_score: number | null;
  recommended_counter_min: number | null;
  recommended_counter_max: number | null;
  counter_justification: string | null;
  negotiation_scripts: string | null;
  talking_points: string | null;
  benefits_advice: string | null;
  llm_provider_used: string | null;
  created_at: string;
}

export interface OfferListItem {
  id: number;
  job_title: string;
  company_name: string | null;
  offered_salary: number;
  currency: string;
  fairness_rating: string | null;
  fairness_score: number | null;
  created_at: string;
}

export function useOffers() {
  const [offers, setOffers] = useState<OfferListItem[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const fetchOffers = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await api.get("/offers");
      setOffers(res.data);
    } catch (err: unknown) {
      const msg = err instanceof Error ? err.message : "Failed to fetch offers";
      setError(msg);
    } finally {
      setLoading(false);
    }
  }, []);

  const analyzeOffer = useCallback(async (data: {
    job_title: string;
    company_name?: string;
    industry: string;
    city: string;
    country: string;
    years_of_experience: number;
    education_level: string;
    skills: string[];
    offered_salary: number;
    currency: string;
    additional_benefits: string[];
  }) => {
    const res = await api.post("/offers/analyze", data);
    return res.data as Offer;
  }, []);

  const getOffer = useCallback(async (id: number) => {
    const res = await api.get(`/offers/${id}`);
    return res.data as Offer;
  }, []);

  const deleteOffer = useCallback(async (id: number) => {
    await api.delete(`/offers/${id}`);
    setOffers((prev) => prev.filter((o) => o.id !== id));
  }, []);

  const getStrategy = useCallback(async (id: number) => {
    const res = await api.get(`/offers/${id}/strategy`);
    return res.data;
  }, []);

  return { offers, loading, error, fetchOffers, analyzeOffer, getOffer, deleteOffer, getStrategy };
}
