import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";

const inter = Inter({ subsets: ["latin"] });

export const metadata: Metadata = {
  title: "AI Salary Negotiation Coach",
  description: "Know your worth, craft the perfect counter-offer, and practice with an AI that pushes back like a real HR manager",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" className="h-full">
      <body className={`${inter.className} min-h-full bg-[#F8FAFC]`}>{children}</body>
    </html>
  );
}
