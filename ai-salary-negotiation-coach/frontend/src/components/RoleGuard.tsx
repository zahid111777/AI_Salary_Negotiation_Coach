"use client";
import { useEffect } from "react";
import { useRouter } from "next/navigation";
import { useAuthStore } from "@/lib/auth";

export default function RoleGuard({ children, requiredRole }: { children: React.ReactNode; requiredRole: string }) {
  const { user, loading } = useAuthStore();
  const router = useRouter();

  useEffect(() => {
    if (!loading && user && user.role !== requiredRole) {
      router.push("/dashboard");
    }
  }, [user, loading, requiredRole, router]);

  if (loading) return <div className="flex items-center justify-center h-64"><p className="text-gray-400">Loading...</p></div>;
  if (!user || user.role !== requiredRole) return null;

  return <>{children}</>;
}
