"use client";

export default function ProcessingAnimation({ message = "Analyzing your offer..." }: { message?: string }) {
  return (
    <div className="flex flex-col items-center justify-center py-20">
      <div className="relative w-20 h-20 mb-6">
        <div className="absolute inset-0 rounded-full border-4 border-emerald-200 animate-ping" />
        <div className="absolute inset-2 rounded-full border-4 border-emerald-400 animate-pulse" />
        <div className="absolute inset-4 rounded-full bg-emerald-500 animate-bounce flex items-center justify-center">
          <span className="text-white text-xl">💰</span>
        </div>
      </div>
      <p className="text-lg font-medium text-gray-700">{message}</p>
      <p className="text-sm text-gray-400 mt-2">This may take 15-30 seconds...</p>
    </div>
  );
}
