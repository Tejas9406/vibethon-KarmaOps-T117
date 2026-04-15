const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

function getToken(): string | null {
  if (typeof window === "undefined") return null;
  return localStorage.getItem("token");
}

async function apiFetch<T>(
  path: string,
  options: RequestInit = {}
): Promise<T> {
  const token = getToken();
  const headers: Record<string, string> = {
    "Content-Type": "application/json",
    ...(options.headers as Record<string, string>),
  };
  if (token) headers["Authorization"] = `Bearer ${token}`;

  const res = await fetch(`${API_URL}${path}`, { ...options, headers });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: "Request failed" }));
    throw new Error(err.detail || "Request failed");
  }
  return res.json();
}

// Auth
export const authApi = {
  register: (name: string, email: string, password: string) =>
    apiFetch<{ access_token: string; user: User }>("/api/auth/register", {
      method: "POST",
      body: JSON.stringify({ name, email, password }),
    }),
  login: (email: string, password: string) =>
    apiFetch<{ access_token: string; user: User }>("/api/auth/login", {
      method: "POST",
      body: JSON.stringify({ email, password }),
    }),
  me: () => apiFetch<User>("/api/auth/me"),
};

// Modules
export const modulesApi = {
  getAll: () => apiFetch<{ modules: Module[] }>("/api/modules/"),
  getById: (id: string) => apiFetch<Module>(`/api/modules/${id}`),
};

// Quiz
export const quizApi = {
  getQuiz: (moduleId: string) =>
    apiFetch<{ questions: Question[]; total: number }>(`/api/quiz/${moduleId}`),
  submit: (moduleId: string, answers: number[]) =>
    apiFetch<QuizResult>("/api/quiz/submit", {
      method: "POST",
      body: JSON.stringify({ module_id: moduleId, answers }),
    }),
};

// Progress
export const progressApi = {
  getMyProgress: () => apiFetch<ProgressData>("/api/progress/me"),
};

// Leaderboard
export const leaderboardApi = {
  get: () => apiFetch<{ leaderboard: LeaderEntry[] }>("/api/leaderboard/"),
};

// AI
export const aiApi = {
  explain: (concept: string, context?: string) =>
    apiFetch<{ explanation: string; concept: string }>("/api/ai/explain", {
      method: "POST",
      body: JSON.stringify({ concept, context }),
    }),
  simulate: (type: string, text: string) =>
    apiFetch<{ type: string; result: Record<string, unknown> }>("/api/ai/simulate", {
      method: "POST",
      body: JSON.stringify({ type, text }),
    }),
  hint: (concept: string) =>
    apiFetch<{ hint: string }>("/api/ai/hint", {
      method: "POST",
      body: JSON.stringify({ concept }),
    }),
};

// Auth helpers
export const saveAuth = (token: string, user: User) => {
  localStorage.setItem("token", token);
  localStorage.setItem("user", JSON.stringify(user));
};

export const getUser = (): User | null => {
  if (typeof window === "undefined") return null;
  const u = localStorage.getItem("user");
  return u ? JSON.parse(u) : null;
};

export const logout = () => {
  localStorage.removeItem("token");
  localStorage.removeItem("user");
};

export const isLoggedIn = (): boolean => !!getToken();

// Types
export interface User {
  id: string;
  name: string;
  email: string;
  total_score: number;
  streak: number;
  badges: string[];
  completed_modules: string[];
}

export interface Module {
  id: string;
  title: string;
  slug: string;
  description: string;
  level: "beginner" | "intermediate" | "advanced";
  order: number;
  duration: number;
  icon: string;
  color: string;
  quiz_topic: string;
  content?: {
    sections: Section[];
  };
}

export interface Section {
  title: string;
  body: string;
  example: string;
  code: string | null;
}

export interface Question {
  question: string;
  options: string[];
}

export interface QuizResult {
  score: number;
  total: number;
  percentage: number;
  points_earned: number;
  results: {
    question: string;
    your_answer: string;
    correct_answer: string;
    is_correct: boolean;
    explanation: string;
  }[];
}

export interface ProgressData {
  user_id: string;
  completed_modules: string[];
  completed_count: number;
  total_modules: number;
  completion_percentage: number;
  average_score: number;
  total_score: number;
  streak: number;
  badges: string[];
  progress_details: Record<string, unknown>[];
}

export interface LeaderEntry {
  user_id: string;
  name: string;
  total_score: number;
  completed_modules: number;
  badges: string[];
  streak: number;
  rank: number;
  medal: string;
}
