"use client";
import Link from "next/link";
import { useEffect, useState } from "react";
import { isLoggedIn } from "@/lib/api";
import { useRouter } from "next/navigation";
import Navbar from "@/components/Navbar";
import {
  Brain, Zap, Trophy, Code, Gamepad2, ArrowRight,
  ChevronRight, Star, Users, BookOpen, Target, Sparkles
} from "lucide-react";

const features = [
  {
    icon: BookOpen,
    title: "Structured Learning",
    desc: "Progress through Beginner → Intermediate → Advanced modules with real depth",
    color: "#6366f1",
  },
  {
    icon: Zap,
    title: "AI-Powered Quizzes",
    desc: "Dynamically generated MCQs, instant feedback, and explanations powered by intelligence",
    color: "#8b5cf6",
  },
  {
    icon: Code,
    title: "Live Playground",
    desc: "Run Python code directly in your browser — no setup, no installs, just code",
    color: "#06b6d4",
  },
  {
    icon: Gamepad2,
    title: "Concept Games",
    desc: "Learn Decision Trees, Neural Nets and Classification through interactive mini-games",
    color: "#10b981",
  },
  {
    icon: Target,
    title: "Real Simulations",
    desc: "Apply ML to real problems: spam detection, sentiment analysis, text classification",
    color: "#f59e0b",
  },
  {
    icon: Trophy,
    title: "Leaderboard & Badges",
    desc: "Earn points, unlock badges, maintain streaks, and compete with other learners",
    color: "#ef4444",
  },
];

const stats = [
  { value: "6", label: "Learning Modules", icon: BookOpen },
  { value: "30+", label: "Quiz Questions", icon: Zap },
  { value: "3", label: "Mini Games", icon: Gamepad2 },
  { value: "3", label: "AI Simulations", icon: Brain },
];

const levels = [
  { label: "Beginner", color: "#10b981", modules: ["Intro to AI", "Supervised Learning", "Unsupervised Learning"] },
  { label: "Intermediate", color: "#f59e0b", modules: ["Decision Trees", "Neural Networks"] },
  { label: "Advanced", color: "#ef4444", modules: ["NLP & Transformers"] },
];

export default function HomePage() {
  const [loggedIn, setLoggedIn] = useState(false);
  const router = useRouter();

  useEffect(() => {
    const li = isLoggedIn();
    setLoggedIn(li);
    if (li) router.push("/dashboard");
  }, [router]);

  return (
    <div className="hero-bg min-h-screen">
      <Navbar />

      {/* Hero */}
      <section className="pt-32 pb-20 px-4 text-center relative overflow-hidden">
        {/* Decorative orbs */}
        <div className="absolute top-20 left-1/4 w-64 h-64 rounded-full blur-3xl opacity-10"
          style={{ background: "#6366f1" }} />
        <div className="absolute top-40 right-1/4 w-48 h-48 rounded-full blur-3xl opacity-10"
          style={{ background: "#8b5cf6" }} />

        <div className="max-w-4xl mx-auto animate-fade-in">
          <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full text-sm font-medium mb-6"
            style={{ background: "rgba(99,102,241,0.1)", border: "1px solid rgba(99,102,241,0.3)", color: "#a5b4fc" }}>
            <Sparkles size={14} />
            VIBETHON 2026 — KarmaOps T117
          </div>

          <h1 className="text-5xl md:text-7xl font-black mb-6 leading-tight">
            Master{" "}
            <span className="gradient-text">AI & ML</span>
            <br />
            The Right Way
          </h1>
          <p className="text-lg md:text-xl text-slate-400 max-w-2xl mx-auto mb-10 leading-relaxed">
            An experiential learning platform that combines structured modules, 
            AI-powered assessments, hands-on coding, and gamified exploration 
            to make machine learning click.
          </p>

          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Link href="/auth/register" className="btn-primary text-base px-8 py-3">
              Start Learning Free
              <ArrowRight size={18} />
            </Link>
            <Link href="/auth/login"
              className="flex items-center gap-2 px-8 py-3 rounded-lg text-slate-300 hover:text-white transition-all text-base font-medium"
              style={{ border: "1px solid #334155", background: "rgba(255,255,255,0.03)" }}>
              Sign In
              <ChevronRight size={18} />
            </Link>
          </div>
        </div>

        {/* Stats */}
        <div className="max-w-2xl mx-auto mt-16 grid grid-cols-2 md:grid-cols-4 gap-4">
          {stats.map(({ value, label, icon: Icon }) => (
            <div key={label} className="card text-center card-hover" style={{ padding: "1rem" }}>
              <Icon size={20} className="mx-auto mb-2 text-indigo-400" />
              <div className="text-2xl font-bold text-white">{value}</div>
              <div className="text-xs text-slate-500 mt-0.5">{label}</div>
            </div>
          ))}
        </div>
      </section>

      {/* Features */}
      <section className="py-20 px-4">
        <div className="max-w-6xl mx-auto">
          <div className="text-center mb-12">
            <h2 className="text-3xl md:text-4xl font-bold mb-3">
              Everything You Need to <span className="gradient-text">Learn ML</span>
            </h2>
            <p className="text-slate-400 max-w-xl mx-auto">
              Not just another tutorial site. A full interactive environment built for real understanding.
            </p>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
            {features.map(({ icon: Icon, title, desc, color }) => (
              <div key={title} className="card card-hover group">
                <div className="w-10 h-10 rounded-xl flex items-center justify-center mb-4"
                  style={{ background: `${color}15`, border: `1px solid ${color}30` }}>
                  <Icon size={20} style={{ color }} />
                </div>
                <h3 className="font-semibold text-white mb-2">{title}</h3>
                <p className="text-slate-500 text-sm leading-relaxed">{desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Learning Path */}
      <section className="py-20 px-4">
        <div className="max-w-4xl mx-auto">
          <div className="text-center mb-12">
            <h2 className="text-3xl font-bold mb-3">Your Learning <span className="gradient-text">Journey</span></h2>
            <p className="text-slate-400">Carefully sequenced modules from fundamentals to advanced topics</p>
          </div>
          <div className="space-y-4">
            {levels.map(({ label, color, modules }) => (
              <div key={label} className="card">
                <div className="flex items-center gap-3 mb-4">
                  <div className="w-2 h-2 rounded-full" style={{ background: color }} />
                  <span className="font-semibold" style={{ color }}>{label}</span>
                </div>
                <div className="flex flex-wrap gap-2">
                  {modules.map((m) => (
                    <span key={m} className="text-sm px-3 py-1 rounded-full text-slate-300"
                      style={{ background: `${color}10`, border: `1px solid ${color}25` }}>
                      {m}
                    </span>
                  ))}
                </div>
              </div>
            ))}
          </div>
          <div className="text-center mt-10">
            <Link href="/auth/register" className="btn-primary px-10 py-3 text-base">
              Begin Your Journey
              <ArrowRight size={18} />
            </Link>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="py-8 px-4 border-t border-slate-900 text-center">
        <div className="flex items-center justify-center gap-2 mb-2">
          <Brain size={16} className="text-indigo-400" />
          <span className="font-bold gradient-text">NeuralPath</span>
        </div>
        <p className="text-slate-600 text-sm">
          Built at VIBETHON 2026 · KarmaOps T117 · DYPCET
        </p>
      </footer>
    </div>
  );
}
