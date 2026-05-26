"use client";
import Link from "next/link";
import { useAuthStore } from "@/lib/auth";
import { LogOut, User, Settings, BarChart3 } from "lucide-react";

export default function Navbar() {
  const { user, logout } = useAuthStore();

  return (
    <nav className="bg-white border-b border-gray-200 sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between h-16 items-center">
          <Link href={user ? "/dashboard" : "/"} className="flex items-center gap-2">
            <span className="text-2xl">💰</span>
            <span className="font-bold text-lg text-emerald-600">SalaryCoach AI</span>
          </Link>

          <div className="flex items-center gap-4">
            {user ? (
              <>
                <Link href="/dashboard" className="text-sm text-gray-600 hover:text-emerald-600 flex items-center gap-1">
                  <BarChart3 size={16} /> Dashboard
                </Link>
                <Link href="/dashboard/settings" className="text-sm text-gray-600 hover:text-emerald-600 flex items-center gap-1">
                  <Settings size={16} /> Settings
                </Link>
                {user.role === "admin" && (
                  <Link href="/admin" className="text-sm text-gray-600 hover:text-emerald-600">Admin</Link>
                )}
                <div className="flex items-center gap-2 ml-4 pl-4 border-l border-gray-200">
                  <User size={16} className="text-gray-400" />
                  <span className="text-sm text-gray-700">{user.full_name}</span>
                  <button onClick={logout} className="text-gray-400 hover:text-red-500 ml-2" title="Logout">
                    <LogOut size={16} />
                  </button>
                </div>
              </>
            ) : (
              <>
                <Link href="/login" className="text-sm text-gray-600 hover:text-emerald-600">Login</Link>
                <Link href="/register" className="bg-emerald-600 text-white px-4 py-2 rounded-lg text-sm hover:bg-emerald-700">
                  Get Started
                </Link>
              </>
            )}
          </div>
        </div>
      </div>
    </nav>
  );
}
