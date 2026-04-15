"use client";
import Link from "next/link";
import { useState, useEffect } from "react";
import { logout, getUser, isLoggedIn, type User } from "@/lib/api";
import { useRouter, usePathname } from "next/navigation";
import {
  Brain, Menu, X, LayoutDashboard, BookOpen,
  Trophy, Gamepad2, Terminal, Zap, LogOut, User as UserIcon
} from "lucide-react";

const navLinks = [
  { href: "/dashboard", label: "Dashboard", icon: LayoutDashboard },
  { href: "/learn", label: "Learn", icon: BookOpen },
  { href: "/quiz", label: "Quiz", icon: Zap },
  { href: "/playground", label: "Playground", icon: Terminal },
  { href: "/games", label: "Games", icon: Gamepad2 },
  { href: "/simulate", label: "Simulate", icon: Brain },
  { href: "/leaderboard", label: "Leaderboard", icon: Trophy },
];

export default function Navbar() {
  const [open, setOpen] = useState(false);
  const [user, setUser] = useState<User | null>(null);
  const [loggedIn, setLoggedIn] = useState(false);
  const router = useRouter();
  const pathname = usePathname();

  useEffect(() => {
    setLoggedIn(isLoggedIn());
    setUser(getUser());
  }, [pathname]);

  const handleLogout = () => {
    logout();
    router.push("/");
  };

  return (
    <nav style={{ background: "rgba(2,6,23,0.85)", backdropFilter: "blur(12px)", borderBottom: "1px solid #1e293b" }}
      className="fixed top-0 left-0 right-0 z-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16">
          {/* Logo */}
          <Link href="/" className="flex items-center gap-2 group">
            <div className="w-8 h-8 rounded-lg flex items-center justify-center"
              style={{ background: "linear-gradient(135deg, #6366f1, #8b5cf6)" }}>
              <Brain size={16} className="text-white" />
            </div>
            <span className="font-bold text-lg gradient-text">NeuralPath</span>
          </Link>

          {/* Desktop nav */}
          {loggedIn && (
            <div className="hidden md:flex items-center gap-1">
              {navLinks.map(({ href, label, icon: Icon }) => (
                <Link key={href} href={href}
                  className={`flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-sm font-medium transition-all ${
                    pathname === href
                      ? "text-indigo-400 bg-indigo-500/10"
                      : "text-slate-400 hover:text-slate-200 hover:bg-slate-800"
                  }`}>
                  <Icon size={14} />
                  {label}
                </Link>
              ))}
            </div>
          )}

          {/* Right */}
          <div className="flex items-center gap-3">
            {loggedIn ? (
              <>
                <div className="hidden md:flex items-center gap-2 text-sm text-slate-400">
                  <UserIcon size={14} />
                  <span className="text-slate-200 font-medium">{user?.name?.split(" ")[0]}</span>
                  <span className="text-xs bg-indigo-500/10 text-indigo-400 px-2 py-0.5 rounded-full border border-indigo-500/20">
                    {user?.total_score || 0} pts
                  </span>
                </div>
                <button onClick={handleLogout}
                  className="flex items-center gap-1.5 text-sm text-slate-400 hover:text-red-400 transition-colors px-3 py-1.5 rounded-lg hover:bg-red-500/10">
                  <LogOut size={14} />
                  <span className="hidden md:inline">Logout</span>
                </button>
              </>
            ) : (
              <div className="flex items-center gap-2">
                <Link href="/auth/login"
                  className="text-sm text-slate-400 hover:text-white transition-colors px-3 py-1.5">
                  Login
                </Link>
                <Link href="/auth/register" className="btn-primary text-sm px-4 py-2">
                  Get Started
                </Link>
              </div>
            )}
            {/* Mobile menu */}
            <button className="md:hidden text-slate-400 hover:text-white" onClick={() => setOpen(!open)}>
              {open ? <X size={20} /> : <Menu size={20} />}
            </button>
          </div>
        </div>

        {/* Mobile menu */}
        {open && loggedIn && (
          <div className="md:hidden py-3 border-t border-slate-800 animate-fade-in">
            {navLinks.map(({ href, label, icon: Icon }) => (
              <Link key={href} href={href} onClick={() => setOpen(false)}
                className={`flex items-center gap-2 px-4 py-2.5 text-sm font-medium transition-all ${
                  pathname === href ? "text-indigo-400" : "text-slate-400"
                }`}>
                <Icon size={15} />
                {label}
              </Link>
            ))}
            <button onClick={handleLogout}
              className="flex items-center gap-2 px-4 py-2.5 text-sm text-red-400 w-full">
              <LogOut size={15} />
              Logout
            </button>
          </div>
        )}
      </div>
    </nav>
  );
}
