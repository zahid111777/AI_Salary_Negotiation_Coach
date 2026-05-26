"use client";
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { useAuthStore } from "@/lib/auth";
import RoleGuard from "@/components/RoleGuard";
import api from "@/lib/api";
import Navbar from "@/components/Navbar";
import Link from "next/link";
import { Users, BarChart3, MessageSquare, ShieldCheck } from "lucide-react";

interface AdminStats {
  total_users: number;
  total_offers: number;
  total_sessions: number;
  recent_users: { id: number; email: string; full_name: string; created_at: string }[];
}

export default function AdminPage() {
  const [stats, setStats] = useState<AdminStats | null>(null);
  const [loading, setLoading] = useState(true);
  const { user } = useAuthStore();

  useEffect(() => {
    const load = async () => {
      try {
        const res = await api.get("/admin/stats");
        setStats(res.data);
      } catch {
        /* handled by role guard */
      }
      setLoading(false);
    };
    load();
  }, []);

  return (
    <RoleGuard>
      <div className="min-h-screen bg-gray-50">
        <Navbar />
        <div className="max-w-6xl mx-auto px-6 py-8">
          <div className="flex items-center gap-2 mb-8">
            <ShieldCheck size={28} className="text-emerald-600" />
            <h1 className="text-2xl font-bold text-slate-800">Admin Dashboard</h1>
          </div>

          {loading ? (
            <div className="flex items-center justify-center h-64">
              <div className="animate-spin w-8 h-8 border-4 border-emerald-500 border-t-transparent rounded-full" />
            </div>
          ) : stats ? (
            <>
              {/* Stats Grid */}
              <div className="grid grid-cols-1 sm:grid-cols-3 gap-4 mb-8">
                <div className="bg-white rounded-lg border p-6 flex items-center gap-4">
                  <div className="w-12 h-12 bg-blue-100 rounded-xl flex items-center justify-center">
                    <Users size={24} className="text-blue-600" />
                  </div>
                  <div>
                    <p className="text-3xl font-bold text-slate-800">{stats.total_users}</p>
                    <p className="text-sm text-gray-500">Total Users</p>
                  </div>
                </div>
                <div className="bg-white rounded-lg border p-6 flex items-center gap-4">
                  <div className="w-12 h-12 bg-emerald-100 rounded-xl flex items-center justify-center">
                    <BarChart3 size={24} className="text-emerald-600" />
                  </div>
                  <div>
                    <p className="text-3xl font-bold text-slate-800">{stats.total_offers}</p>
                    <p className="text-sm text-gray-500">Offers Analyzed</p>
                  </div>
                </div>
                <div className="bg-white rounded-lg border p-6 flex items-center gap-4">
                  <div className="w-12 h-12 bg-yellow-100 rounded-xl flex items-center justify-center">
                    <MessageSquare size={24} className="text-yellow-600" />
                  </div>
                  <div>
                    <p className="text-3xl font-bold text-slate-800">{stats.total_sessions}</p>
                    <p className="text-sm text-gray-500">Mock Sessions</p>
                  </div>
                </div>
              </div>

              {/* Recent Users */}
              <div className="bg-white rounded-lg border">
                <div className="p-4 border-b flex items-center justify-between">
                  <h2 className="font-semibold text-slate-800">Recent Users</h2>
                  <Link href="/admin/users" className="text-sm text-emerald-600 hover:underline">Manage Users →</Link>
                </div>
                <div className="divide-y">
                  {stats.recent_users.map((u) => (
                    <div key={u.id} className="flex items-center justify-between p-4">
                      <div>
                        <p className="font-medium text-slate-800">{u.full_name}</p>
                        <p className="text-sm text-gray-500">{u.email}</p>
                      </div>
                      <p className="text-xs text-gray-400">{new Date(u.created_at).toLocaleDateString()}</p>
                    </div>
                  ))}
                </div>
              </div>
            </>
          ) : (
            <p className="text-red-500">Failed to load admin stats.</p>
          )}
        </div>
      </div>
    </RoleGuard>
  );
}
