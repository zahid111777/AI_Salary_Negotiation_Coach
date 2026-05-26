export function cn(...classes: (string | undefined | false)[]) {
  return classes.filter(Boolean).join(" ");
}

export function formatCurrency(amount: number, currency = "USD") {
  return new Intl.NumberFormat("en-US", {
    style: "currency",
    currency,
    maximumFractionDigits: 0,
  }).format(amount);
}

export function formatDate(date: string) {
  return new Date(date).toLocaleDateString("en-US", {
    year: "numeric",
    month: "short",
    day: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  });
}

export function getFairnessColor(rating: string) {
  switch (rating) {
    case "underpaid":
      return "text-red-500";
    case "fair":
      return "text-yellow-500";
    case "above_market":
      return "text-green-500";
    case "excellent":
      return "text-blue-500";
    default:
      return "text-gray-500";
  }
}

export function getFairnessBg(rating: string) {
  switch (rating) {
    case "underpaid":
      return "bg-red-100 border-red-300";
    case "fair":
      return "bg-yellow-100 border-yellow-300";
    case "above_market":
      return "bg-green-100 border-green-300";
    case "excellent":
      return "bg-blue-100 border-blue-300";
    default:
      return "bg-gray-100 border-gray-300";
  }
}
