"use client";
import Link from "next/link";
import Navbar from "@/components/Navbar";
import { ArrowRight, BarChart3, MessageSquare, FileText } from "lucide-react";

export default function Home() {
  return (
    <>
      <Navbar />
      <main>
        {/* Hero */}
        <section className="relative bg-gradient-to-br from-slate-900 via-slate-800 to-emerald-900 text-white">
          <div className="max-w-7xl mx-auto px-4 py-20 sm:py-32 text-center">
            <h1 className="text-4xl sm:text-6xl font-bold mb-6 leading-tight">
              Stop Leaving Money<br />
              <span className="text-emerald-400">on the Table</span>
            </h1>
            <p className="text-lg sm:text-xl text-gray-300 max-w-2xl mx-auto mb-8">
              AI coaches you through every negotiation. Know your worth, craft the perfect counter-offer,
              and practice with an AI that pushes back like a real HR manager.
            </p>
            <Link
              href="/register"
              className="inline-flex items-center gap-2 bg-emerald-600 text-white px-8 py-4 rounded-xl text-lg font-semibold hover:bg-emerald-700 transition-colors"
            >
              Analyze My Offer <ArrowRight size={20} />
            </Link>

            {/* Sample Gauge */}
            <div className="mt-16 max-w-sm mx-auto bg-white/10 backdrop-blur-sm rounded-2xl p-6 border border-white/20">
              <p className="text-sm text-gray-300 mb-2">Sample Analysis</p>
              <p className="text-3xl font-bold text-red-400 mb-1">Underpaid by 18%</p>
              <p className="text-sm text-gray-400">Your offer: $120,000 — Market mid: $146,000</p>
            </div>
          </div>
        </section>

        {/* Steps */}
        <section className="py-20 bg-white">
          <div className="max-w-5xl mx-auto px-4">
            <h2 className="text-3xl font-bold text-center text-slate-800 mb-12">How It Works</h2>
            <div className="grid md:grid-cols-3 gap-8">
              {[
                { icon: FileText, title: "1. Submit Your Offer", desc: "Enter your job details, salary, and benefits. We analyze everything." },
                { icon: BarChart3, title: "2. Get Your Strategy", desc: "AI benchmarks your offer against market data and generates counter-offer scripts." },
                { icon: MessageSquare, title: "3. Practice Negotiation", desc: "Chat with an AI HR manager who pushes back realistically. Get scored on performance." },
              ].map((step, i) => (
                <div key={i} className="text-center p-6 rounded-xl border border-gray-100 hover:shadow-lg transition-shadow">
                  <div className="w-14 h-14 mx-auto mb-4 bg-emerald-100 rounded-xl flex items-center justify-center">
                    <step.icon size={28} className="text-emerald-600" />
                  </div>
                  <h3 className="text-lg font-semibold text-slate-800 mb-2">{step.title}</h3>
                  <p className="text-gray-500 text-sm">{step.desc}</p>
                </div>
              ))}
            </div>
          </div>
        </section>

        {/* CTA */}
        <section className="py-16 bg-emerald-600">
          <div className="max-w-3xl mx-auto text-center px-4">
            <h2 className="text-3xl font-bold text-white mb-4">Ready to Negotiate Like a Pro?</h2>
            <p className="text-emerald-100 mb-8">Join thousands who&apos;ve increased their offers by an average of 15%.</p>
            <Link
              href="/register"
              className="inline-flex items-center gap-2 bg-white text-emerald-700 px-8 py-4 rounded-xl text-lg font-semibold hover:bg-emerald-50"
            >
              Get Started Free <ArrowRight size={20} />
            </Link>
          </div>
        </section>

        {/* Footer */}
        <footer className="bg-slate-900 text-gray-400 py-8">
          <div className="max-w-7xl mx-auto px-4 text-center text-sm">
            <p>&copy; 2024 AI Salary Negotiation Coach. All market estimates are AI-generated and should be verified independently.</p>
          </div>
        </footer>
      </main>
    </>
  );
}
