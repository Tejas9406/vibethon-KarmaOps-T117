"use client";
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import Link from "next/link";
import Navbar from "@/components/Navbar";
import { progressApi, modulesApi, isLoggedIn, getUser, type ProgressData, type Module } from "@/lib/api";
import {
  Trophy, BookOpen, Zap, Flame, Star, ArrowRight,
  TrendingUp, CheckCircle, Lock
} from "lucide-react";
import { RadialBarChart, RadialBar, ResponsiveContainer } from "recharts";

export default function DashboardPage() {
  const [progress, setProgress] = useState<ProgressData | null>(null);
  const [modules, setModules] = useState<Module[]>([]);
  const [loading, setLoading] = useState(true);
  const router = useRouter();
  const user = getUser();

  useEffect(() => {
    if (!isLoggedIn()) { router.push("/auth/login"); return; }
    Promise.all([progressApi.getMyProgress(), modulesApi.getAll()])
      .then(([p, m]) => { setProgress(p); setModules(m.modules); })
      .catch(console.error)
      .finally(() => setLoading(false));
  }, [router]);

  if (loading) return (
    <div className="hero-bg min-h-screen flex items-center justify-center">
      <Navbar />
      <div className="flex items-center gap-3 text-slate-400">
        <div className="w-6 h-6 border-2 border-indigo-400 border-t-transparent rounded-full animate-spin" />
        Loading dashboard...
      </div>
    </div>
  );

  const completedSet = new Set(progress?.completed_modules || []);
  const levelColors: Record<string, string> = { beginner: "#10b981", intermediate: "#f59e0b", advanced: "#ef4444" };

  return (
    <div className="hero-bg min-h-screen pt-20">
      <Navbar />
      <div className="max-w-6xl mx-auto px-4 py-8">

        {/* Header */}
        <div className="mb-8 animate-fade-in">
          <h1 className="text-3xl font-bold text-white">
            Welcome back, <span className="gradient-text">{user?.name?.split(" ")[0]}</span> 👋
          </h1>
          <p className="text-slate-500 mt-1">Here&apos;s your learning progress at a glance</p>
        </div>

        {/* Stats row */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-8">
          {[
            { label: "Total Score", value: progress?.total_score || 0, icon: Trophy, color: "#f59e0b", suffix: "pts" },
            { label: "Modules Done", value: `${progress?.completed_count || 0}/${progress?.total_modules || 6}`, icon: BookOpen, color: "#6366f1", suffix: "" },
            { label: "Avg Quiz Score", value: progress?.average_score || 0, icon: Zap, color: "#8b5cf6", suffix: "%" },
            { label: "Day Streak", value: progress?.streak || 0, icon: Flame, color: "#ef4444", suffix: "🔥" },
          ].map(({ label, value, icon: Icon, color, suffix }) => (
            <div key={label} className="card card-hover">
              <div className="flex items-center justify-between mb-3">
                <span className="text-slate-500 text-xs font-medium">{label}</span>
                <div className="w-7 h-7 rounded-lg flex items-center justify-center"
                  style={{ background: `${color}15` }}>
                  <Icon size={14} style={{ color }} />
                </div>
              </div>
              <div className="text-2xl font-bold text-white">{value}<span className="text-sm text-slate-500 ml-1">{suffix}</span></div>
            </div>
          ))}
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Progress chart */}
          <div className="card">
            <h2 className="font-semibold text-white mb-4 flex items-center gap-2">
              <TrendingUp size={15} className="text-indigo-400" />
              Completion Progress
            </h2>
            <div className="h-40">
              <ResponsiveContainer width="100%" height="100%">
                <RadialBarChart cx="50%" cy="50%" innerRadius="60%" outerRadius="80%"
                  data={[{ value: progress?.completion_percentage || 0, fill: "#6366f1" }]}
                  startAngle={90} endAngle={-270}>
                  <RadialBar dataKey="value" background={{ fill: "#1e293b" }} />
                </RadialBarChart>
              </ResponsiveContainer>
            </div>
            <div className="text-center -mt-4">
              <div className="text-3xl font-bold text-white">{progress?.completion_percentage || 0}%</div>
              <div className="text-slate-500 text-xs">Course Complete</div>
            </div>
          </div>

          {/* Badges */}
          <div className="card">
            <h2 className="font-semibold text-white mb-4 flex items-center gap-2">
              <Star size={15} className="text-yellow-400" />
              Badges Earned
            </h2>
            {progress?.badges?.length ? (
              <div className="flex flex-wrap gap-2">
                {progress.badges.map((b, i) => (
                  <span key={i} className="text-sm px-3 py-1.5 rounded-full text-slate-200"
                    style={{ background: "rgba(99,102,241,0.1)", border: "1px solid rgba(99,102,241,0.2)" }}>
                    {b}
                  </span>
                ))}
              </div>
            ) : (
              <div className="text-slate-600 text-sm text-center py-6">
                Complete quizzes to earn badges!
              </div>
            )}
          </div>

          {/* Quick actions */}
          <div className="card">
            <h2 className="font-semibold text-white mb-4">Quick Actions</h2>
            <div className="space-y-2">
              {[
                { href: "/learn", label: "Continue Learning", icon: BookOpen, color: "#6366f1" },
                { href: "/playground", label: "Open Playground", icon: Zap, color: "#06b6d4" },
                { href: "/games", label: "Play a Game", icon: Star, color: "#10b981" },
                { href: "/leaderboard", label: "View Leaderboard", icon: Trophy, color: "#f59e0b" },
              ].map(({ href, label, icon: Icon, color }) => (
                <Link key={href} href={href}
                  className="flex items-center justify-between px-3 py-2.5 rounded-lg group transition-all hover:bg-slate-800">
                  <div className="flex items-center gap-2">
                    <div className="w-7 h-7 rounded-md flex items-center justify-center"
                      style={{ background: `${color}15` }}>
                      <Icon size={13} style={{ color }} />
                    </div>
                    <span className="text-sm text-slate-300 group-hover:text-white">{label}</span>
                  </div>
                  <ArrowRight size={13} className="text-slate-600 group-hover:text-slate-400" />
                </Link>
              ))}
            </div>
          </div>
        </div>

        {/* Modules list */}
        <div className="mt-8">
          <div className="flex items-center justify-between mb-4">
            <h2 className="font-semibold text-white text-lg">Your Modules</h2>
            <Link href="/learn" className="text-sm text-indigo-400 hover:text-indigo-300 flex items-center gap-1">
              View all <ArrowRight size={13} />
            </Link>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {modules.map((m) => {
              const done = completedSet.has(m.id);
              const color = levelColors[m.level] || "#6366f1";
              return (
                <Link key={m.id} href={`/learn/${m.id}`}
                  className="card card-hover flex items-start gap-3 group">
                  <div className="w-8 h-8 rounded-lg flex items-center justify-center flex-shrink-0 mt-0.5"
                    style={{ background: `${color}15` }}>
                    {done
                      ? <CheckCircle size={15} style={{ color }} />
                      : <BookOpen size={15} style={{ color }} />}
                  </div>
                  <div className="flex-1 min-w-0">
                    <div className="flex items-center gap-2 mb-1">
                      <span className="font-medium text-sm text-white">{m.title}</span>
                    </div>
                    <div className="flex items-center gap-2">
                      <span className={`text-xs px-2 py-0.5 rounded-full border badge-${m.level}`}>
                        {m.level}
                      </span>
                      <span className="text-xs text-slate-500">{m.duration} min</span>
                      {done && <span className="text-xs text-green-500">✓ Done</span>}
                    </div>
                  </div>
                  <ArrowRight size={14} className="text-slate-700 group-hover:text-slate-400 flex-shrink-0 mt-1" />
                </Link>
              );
            })}
          </div>
        </div>
      </div>
    </div>
  );
}
