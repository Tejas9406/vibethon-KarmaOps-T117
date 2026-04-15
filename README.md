# NeuralPath — Interactive AI/ML Learning Platform

> **VIBETHON 2026 | KarmaOps | Team ID: T117 | DYPCET**

An experiential, full-stack web platform designed to make Artificial Intelligence and Machine Learning accessible, engaging, and practical for learners at all levels.

---

## 🧠 System Architecture

```
┌─────────────────────┐       ┌──────────────────────┐       ┌─────────────────────┐
│   Next.js Frontend  │ ←──→  │   FastAPI Backend     │ ←──→  │   MongoDB Atlas     │
│ (React 19, TS, TW4) │       │ (Python 3.10, Uvicorn)│       │  (Motor async ODM)  │
└─────────────────────┘       └──────────┬───────────┘       └─────────────────────┘
                                         │
                               ┌──────────▼───────────┐
                               │  NLP Intelligence Layer│
                               │ (Async generative AI  │
                               │  pipeline via REST)   │
                               └──────────────────────┘
```

## ✨ Platform Features

| Feature | Description |
|---|---|
| 🔐 **Auth System** | JWT-based login/register with bcrypt password hashing |
| 📚 **Learning Modules** | 6 structured modules (Beginner → Intermediate → Advanced) |
| 🤖 **AI-Powered Quizzes** | Dynamically generated MCQs with instant feedback via NLP pipeline |
| 💻 **Code Playground** | In-browser Python execution using WebAssembly (Pyodide) |
| 🎮 **Mini Games** | Decision Tree, Classification, and Neural Network concept games |
| 🎯 **Real Simulations** | Spam detection, sentiment analysis, text classification |
| 📊 **Progress Dashboard** | Visual progress tracking with radial charts and completion stats |
| 🏆 **Leaderboard** | Global ranking with badges, streaks, and gamification |

## 🛠️ Tech Stack

**Frontend:** Next.js 16.2.3, React 19, TypeScript, Tailwind CSS 4, Lucide React, Recharts  
**Backend:** FastAPI, Python 3.10+, Uvicorn, python-dotenv  
**Database:** MongoDB Atlas (Motor async driver)  
**Intelligence Layer:** Asynchronous NLP pipeline for question generation and content analysis  
**Deployment:** Vercel (Frontend) + Render (Backend) + MongoDB Atlas (Database)

## 🚀 Local Setup

### Prerequisites
- Node.js 18+  
- Python 3.10+  
- MongoDB Atlas account

### Backend
```bash
cd backend
pip install -r requirements.txt
# Create .env with your credentials (see .env.example)
uvicorn main:app --reload --port 8000
```

### Frontend
```bash
cd frontend
npm install
# Set NEXT_PUBLIC_API_URL in .env.local
npm run dev
```

Open [http://localhost:3000](http://localhost:3000)

## 📡 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/register` | User registration |
| POST | `/api/auth/login` | User login (JWT) |
| GET | `/api/modules/` | List all learning modules |
| GET | `/api/modules/{id}` | Get module with full content |
| GET | `/api/quiz/{module_id}` | Get AI-generated quiz questions |
| POST | `/api/quiz/submit` | Submit answers & get score |
| GET | `/api/progress/me` | Get authenticated user progress |
| GET | `/api/leaderboard/` | Global leaderboard |
| POST | `/api/ai/explain` | Get AI explanation for a concept |
| POST | `/api/ai/simulate` | Run ML simulation (spam/sentiment/classify) |

## 🌐 Deployment

- **Frontend:** [Hosted on Vercel]
- **Backend:** [Hosted on Render]
- **Database:** MongoDB Atlas (Cloud)

## 👥 Team

**KarmaOps — Team T117**  
ASPIRE-DYPCET | VIBETHON 2026
