"use client";
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import Link from "next/link";
import Navbar from "@/components/Navbar";
import { modulesApi, isLoggedIn, type Module } from "@/lib/api";
import { BookOpen, Clock, Zap, Lock, ChevronRight, Brain, Filter } from "lucide-react";

const levelOrder = ["beginner", "intermediate", "advanced"];
const levelColors: Record<string, string> = {
  beginner: "#10b981",
  intermediate: "#f59e0b",
  advanced: "#ef4444",
};
const levelBg: Record<string, string> = {
  beginner: "rgba(16,185,129,0.1)",
  intermediate: "rgba(245,158,11,0.1)",
  advanced: "rgba(239,68,68,0.1)",
};

export default function LearnPage() {
  const [modules, setModules] = useState<Module[]>([]);
  const [filter, setFilter] = useState<string>("all");
  const [loading, setLoading] = useState(true);
  const router = useRouter();

  useEffect(() => {
    if (!isLoggedIn()) { router.push("/auth/login"); return; }
    modulesApi.getAll()
      .then((d) => setModules(d.modules))
      .catch(console.error)
      .finally(() => setLoading(false));
  }, [router]);

  const filtered = filter === "all" ? modules : modules.filter((m) => m.level === filter);
  const grouped = levelOrder.reduce<Record<string, Module[]>>((acc, lvl) => {
    acc[lvl] = filtered.filter((m) => m.level === lvl);
    return acc;
  }, {});

  return (
    <div className="hero-bg min-h-screen pt-20">
      <Navbar />
      <div className="max-w-5xl mx-auto px-4 py-8">
        {/* Header */}
        <div className="mb-8 animate-fade-in">
          <div className="flex items-center gap-2 mb-2">
            <Brain size={20} className="text-indigo-400" />
            <h1 className="text-3xl font-bold text-white">Learning Modules</h1>
          </div>
          <p className="text-slate-500">Master AI &amp; ML concepts progressively — from foundations to advanced topics</p>
        </div>

        {/* Filter */}
        <div className="flex items-center gap-2 mb-8 overflow-x-auto pb-1">
          <Filter size={14} className="text-slate-500 flex-shrink-0" />
          {["all", "beginner", "intermediate", "advanced"].map((f) => (
            <button key={f} onClick={() => setFilter(f)}
              className={`px-4 py-1.5 rounded-full text-sm font-medium transition-all whitespace-nowrap flex-shrink-0 ${
                filter === f
                  ? "bg-indigo-500/20 text-indigo-400 border border-indigo-500/30"
                  : "text-slate-500 hover:text-slate-300 border border-slate-800"
              }`}>
              {f.charAt(0).toUpperCase() + f.slice(1)}
            </button>
          ))}
        </div>

        {loading ? (
          <div className="flex items-center justify-center py-20 text-slate-500">
            <div className="w-6 h-6 border-2 border-indigo-400 border-t-transparent rounded-full animate-spin mr-3" />
            Loading modules...
          </div>
        ) : (
          <div className="space-y-10">
            {levelOrder.map((lvl) => {
              const lvlModules = grouped[lvl];
              if (!lvlModules?.length) return null;
              const color = levelColors[lvl];
              return (
                <div key={lvl} className="animate-fade-in">
                  <div className="flex items-center gap-3 mb-4">
                    <div className="w-2 h-2 rounded-full" style={{ background: color }} />
                    <h2 className="text-lg font-semibold" style={{ color }}>
                      {lvl.charAt(0).toUpperCase() + lvl.slice(1)}
                    </h2>
                    <div className="flex-1 h-px" style={{ background: `${color}20` }} />
                    <span className="text-xs text-slate-600">{lvlModules.length} module{lvlModules.length > 1 ? "s" : ""}</span>
                  </div>

                  <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                    {lvlModules.map((m, idx) => (
                      <Link key={m.id} href={`/learn/${m.id}`}
                        className="card card-hover group relative overflow-hidden">
                        {/* Order badge */}
                        <div className="absolute top-4 right-4 w-8 h-8 rounded-full flex items-center justify-center text-xs font-bold"
                          style={{ background: `${color}20`, color }}>
                          {m.order}
                        </div>

                        <div className="flex items-start gap-3">
                          <div className="w-10 h-10 rounded-xl flex items-center justify-center flex-shrink-0"
                            style={{ background: levelBg[m.level], border: `1px solid ${color}30` }}>
                            <BookOpen size={18} style={{ color }} />
                          </div>
                          <div className="flex-1 pr-8">
                            <h3 className="font-semibold text-white mb-1 leading-tight">{m.title}</h3>
                            <p className="text-slate-500 text-sm leading-relaxed line-clamp-2">{m.description}</p>
                          </div>
                        </div>

                        <div className="flex items-center justify-between mt-4 pt-3"
                          style={{ borderTop: "1px solid #1e293b" }}>
                          <div className="flex items-center gap-3">
                            <div className="flex items-center gap-1 text-xs text-slate-500">
                              <Clock size={11} />
                              {m.duration} min
                            </div>
                            <div className="flex items-center gap-1 text-xs text-slate-500">
                              <Zap size={11} />
                              Quiz available
                            </div>
                          </div>
                          <div className="flex items-center gap-1 text-xs font-medium text-indigo-400 group-hover:text-indigo-300">
                            Start <ChevronRight size={13} />
                          </div>
                        </div>
                      </Link>
                    ))}
                  </div>
                </div>
              );
            })}
          </div>
        )}
      </div>
    </div>
  );
}
