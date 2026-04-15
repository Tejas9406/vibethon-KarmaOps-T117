from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from database import connect_to_mongo, close_mongo_connection, seed_modules
from routes import auth, modules, quiz, progress, leaderboard, ai_routes
import uvicorn


@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_to_mongo()
    await seed_modules()
    yield
    await close_mongo_connection()


app = FastAPI(
    title="KarmaOps AIML Learning Platform API",
    description="Backend API for VIBETHON 2026 — An interactive AIML learning platform with AI-driven assessments.",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(modules.router, prefix="/api/modules", tags=["Learning Modules"])
app.include_router(quiz.router, prefix="/api/quiz", tags=["Quiz & Assessment"])
app.include_router(progress.router, prefix="/api/progress", tags=["Progress Tracking"])
app.include_router(leaderboard.router, prefix="/api/leaderboard", tags=["Leaderboard"])
app.include_router(ai_routes.router, prefix="/api/ai", tags=["AI Layer"])


@app.get("/")
async def root():
    return {
        "status": "running",
        "project": "KarmaOps AIML Learning Platform",
        "version": "1.0.0",
        "team": "KarmaOps-T117"
    }


@app.get("/health")
async def health():
    return {"status": "healthy", "service": "karmaops-aiml-api"}


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
