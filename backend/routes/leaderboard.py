from fastapi import APIRouter
from database import get_db

router = APIRouter()


@router.get("/")
async def get_leaderboard():
    db = get_db()
    leaders = await db.leaderboard.find(
        {}, {"_id": 0}
    ).sort("total_score", -1).limit(20).to_list(length=20)

    for i, leader in enumerate(leaders):
        leader["rank"] = i + 1
        # Add medal
        if i == 0:
            leader["medal"] = "🥇"
        elif i == 1:
            leader["medal"] = "🥈"
        elif i == 2:
            leader["medal"] = "🥉"
        else:
            leader["medal"] = f"#{i + 1}"

    return {"leaderboard": leaders, "total": len(leaders)}
