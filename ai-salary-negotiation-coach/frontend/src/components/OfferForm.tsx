"use client";
import { useState } from "react";
import { cn } from "@/lib/utils";
import { X, Plus } from "lucide-react";

interface OfferFormProps {
  onSubmit: (data: {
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
  }) => void;
  loading?: boolean;
}

const BENEFITS_OPTIONS = [
  "Health Insurance", "Dental Insurance", "Vision Insurance",
  "Stock Options", "RSUs", "Signing Bonus", "Annual Bonus",
  "Remote Work", "Flexible Hours", "Pension/401k",
  "Gym/Wellness", "Education Budget", "Relocation",
];

export default function OfferForm({ onSubmit, loading }: OfferFormProps) {
  const [step, setStep] = useState(1);
  const [form, setForm] = useState({
    job_title: "",
    company_name: "",
    industry: "",
    city: "",
    country: "",
    years_of_experience: 0,
    education_level: "bachelors",
    skills: [] as string[],
    offered_salary: 0,
    currency: "USD",
    additional_benefits: [] as string[],
  });
  const [skillInput, setSkillInput] = useState("");
  const [errors, setErrors] = useState<Record<string, string>>({});

  const addSkill = () => {
    const trimmed = skillInput.trim();
    if (trimmed && !form.skills.includes(trimmed)) {
      setForm({ ...form, skills: [...form.skills, trimmed] });
      setSkillInput("");
    }
  };

  const removeSkill = (skill: string) => {
    setForm({ ...form, skills: form.skills.filter((s) => s !== skill) });
  };

  const toggleBenefit = (benefit: string) => {
    setForm({
      ...form,
      additional_benefits: form.additional_benefits.includes(benefit)
        ? form.additional_benefits.filter((b) => b !== benefit)
        : [...form.additional_benefits, benefit],
    });
  };

  const validateStep = (s: number) => {
    const errs: Record<string, string> = {};
    if (s === 1) {
      if (!form.job_title) errs.job_title = "Required";
      if (!form.industry) errs.industry = "Required";
      if (!form.city) errs.city = "Required";
      if (!form.country) errs.country = "Required";
    } else if (s === 2) {
      if (form.years_of_experience < 0) errs.years_of_experience = "Must be 0 or more";
    } else if (s === 3) {
      if (!form.offered_salary || form.offered_salary <= 1000) errs.offered_salary = "Enter a realistic annual salary (>$1,000)";
    }
    setErrors(errs);
    return Object.keys(errs).length === 0;
  };

  const nextStep = () => {
    if (validateStep(step)) setStep(step + 1);
  };

  const handleSubmit = () => {
    if (validateStep(3)) {
      onSubmit(form);
    }
  };

  return (
    <div className="max-w-2xl mx-auto">
      {/* Progress */}
      <div className="flex items-center justify-center gap-2 mb-8">
        {[1, 2, 3].map((s) => (
          <div key={s} className="flex items-center gap-2">
            <div className={cn(
              "w-8 h-8 rounded-full flex items-center justify-center text-sm font-bold",
              s === step ? "bg-emerald-600 text-white" :
              s < step ? "bg-emerald-100 text-emerald-700" : "bg-gray-100 text-gray-400"
            )}>
              {s}
            </div>
            {s < 3 && <div className={cn("w-12 h-0.5", s < step ? "bg-emerald-600" : "bg-gray-200")} />}
          </div>
        ))}
      </div>
      <p className="text-center text-sm text-gray-500 mb-6">Step {step} of 3</p>

      {step === 1 && (
        <div className="space-y-4">
          <h2 className="text-xl font-semibold text-slate-800">Job Details</h2>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Job Title *</label>
            <input
              type="text" value={form.job_title}
              onChange={(e) => setForm({ ...form, job_title: e.target.value })}
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500"
              placeholder="e.g., Software Engineer"
            />
            {errors.job_title && <p className="text-red-500 text-xs mt-1">{errors.job_title}</p>}
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Company Name</label>
            <input
              type="text" value={form.company_name}
              onChange={(e) => setForm({ ...form, company_name: e.target.value })}
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500"
              placeholder="e.g., Google"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Industry *</label>
            <input
              type="text" value={form.industry}
              onChange={(e) => setForm({ ...form, industry: e.target.value })}
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500"
              placeholder="e.g., Technology"
            />
            {errors.industry && <p className="text-red-500 text-xs mt-1">{errors.industry}</p>}
          </div>
          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">City *</label>
              <input
                type="text" value={form.city}
                onChange={(e) => setForm({ ...form, city: e.target.value })}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500"
                placeholder="e.g., San Francisco"
              />
              {errors.city && <p className="text-red-500 text-xs mt-1">{errors.city}</p>}
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Country *</label>
              <input
                type="text" value={form.country}
                onChange={(e) => setForm({ ...form, country: e.target.value })}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500"
                placeholder="e.g., USA"
              />
              {errors.country && <p className="text-red-500 text-xs mt-1">{errors.country}</p>}
            </div>
          </div>
        </div>
      )}

      {step === 2 && (
        <div className="space-y-4">
          <h2 className="text-xl font-semibold text-slate-800">Your Background</h2>
          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Years of Experience</label>
              <input
                type="number" value={form.years_of_experience} min={0} max={50}
                onChange={(e) => setForm({ ...form, years_of_experience: parseInt(e.target.value) || 0 })}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500"
              />
              {errors.years_of_experience && <p className="text-red-500 text-xs mt-1">{errors.years_of_experience}</p>}
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Education Level</label>
              <select
                value={form.education_level}
                onChange={(e) => setForm({ ...form, education_level: e.target.value })}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500"
              >
                <option value="diploma">Diploma</option>
                <option value="bachelors">Bachelor&apos;s</option>
                <option value="masters">Master&apos;s</option>
                <option value="phd">PhD</option>
                <option value="other">Other</option>
              </select>
            </div>
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Key Skills</label>
            <div className="flex gap-2">
              <input
                type="text" value={skillInput}
                onChange={(e) => setSkillInput(e.target.value)}
                onKeyDown={(e) => e.key === "Enter" && (e.preventDefault(), addSkill())}
                className="flex-1 px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500"
                placeholder="Type a skill and press Enter"
              />
              <button onClick={addSkill} className="px-3 py-2 bg-emerald-100 text-emerald-700 rounded-lg hover:bg-emerald-200">
                <Plus size={16} />
              </button>
            </div>
            <div className="flex flex-wrap gap-2 mt-2">
              {form.skills.map((skill) => (
                <span key={skill} className="bg-emerald-50 text-emerald-700 px-3 py-1 rounded-full text-sm flex items-center gap-1">
                  {skill}
                  <button onClick={() => removeSkill(skill)}><X size={14} /></button>
                </span>
              ))}
            </div>
          </div>
        </div>
      )}

      {step === 3 && (
        <div className="space-y-4">
          <h2 className="text-xl font-semibold text-slate-800">Compensation</h2>
          <div className="grid grid-cols-3 gap-4">
            <div className="col-span-2">
              <label className="block text-sm font-medium text-gray-700 mb-1">Offered Annual Salary *</label>
              <input
                type="number" value={form.offered_salary || ""}
                onChange={(e) => setForm({ ...form, offered_salary: parseFloat(e.target.value) || 0 })}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500"
                placeholder="e.g., 150000"
              />
              {errors.offered_salary && <p className="text-red-500 text-xs mt-1">{errors.offered_salary}</p>}
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Currency</label>
              <select
                value={form.currency}
                onChange={(e) => setForm({ ...form, currency: e.target.value })}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500"
              >
                <option value="USD">USD</option>
                <option value="EUR">EUR</option>
                <option value="GBP">GBP</option>
                <option value="CAD">CAD</option>
                <option value="AUD">AUD</option>
                <option value="INR">INR</option>
              </select>
            </div>
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">Additional Benefits</label>
            <div className="grid grid-cols-2 sm:grid-cols-3 gap-2">
              {BENEFITS_OPTIONS.map((benefit) => (
                <label key={benefit} className="flex items-center gap-2 text-sm cursor-pointer">
                  <input
                    type="checkbox"
                    checked={form.additional_benefits.includes(benefit)}
                    onChange={() => toggleBenefit(benefit)}
                    className="rounded border-gray-300 text-emerald-600 focus:ring-emerald-500"
                  />
                  {benefit}
                </label>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* Navigation */}
      <div className="flex justify-between mt-8">
        {step > 1 ? (
          <button onClick={() => setStep(step - 1)} className="px-6 py-2 border border-gray-300 rounded-lg text-gray-700 hover:bg-gray-50">
            Back
          </button>
        ) : <div />}
        {step < 3 ? (
          <button onClick={nextStep} className="px-6 py-2 bg-emerald-600 text-white rounded-lg hover:bg-emerald-700">
            Next
          </button>
        ) : (
          <button
            onClick={handleSubmit} disabled={loading}
            className="px-8 py-2 bg-emerald-600 text-white rounded-lg hover:bg-emerald-700 disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {loading ? "Analyzing..." : "Analyze Offer"}
          </button>
        )}
      </div>
    </div>
  );
}
