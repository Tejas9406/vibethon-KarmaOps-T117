from fastapi import APIRouter, Depends
from database import get_db
from routes.auth import get_current_user

router = APIRouter()


@router.get("/me")
async def get_my_progress(current_user: dict = Depends(get_current_user)):
    db = get_db()
    user_id = current_user["id"]

    progress_list = await db.progress.find({"user_id": user_id}).to_list(length=100)
    for p in progress_list:
        p["id"] = str(p.pop("_id"))

    modules = await db.modules.find({}, {"content": 0}).sort("order", 1).to_list(length=100)
    module_map = {m["_id"]: m for m in modules}

    completed_module_ids = current_user.get("completed_modules", [])
    completed_count = len(completed_module_ids)
    total_modules = len(modules)

    # Calculate average quiz score
    scores = [p["quiz_score"] for p in progress_list if "quiz_score" in p]
    avg_score = round(sum(scores) / len(scores), 1) if scores else 0

    return {
        "user_id": user_id,
        "completed_modules": completed_module_ids,
        "completed_count": completed_count,
        "total_modules": total_modules,
        "completion_percentage": round((completed_count / total_modules) * 100) if total_modules else 0,
        "average_score": avg_score,
        "total_score": current_user.get("total_score", 0),
        "streak": current_user.get("streak", 0),
        "badges": current_user.get("badges", []),
        "progress_details": progress_list
    }
