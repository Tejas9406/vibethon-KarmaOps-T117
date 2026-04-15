from fastapi import APIRouter, HTTPException
from database import get_db

router = APIRouter()


@router.get("/")
async def get_all_modules():
    db = get_db()
    modules = await db.modules.find(
        {}, {"content": 0}
    ).sort("order", 1).to_list(length=100)
    for m in modules:
        m["id"] = m.pop("_id")
    return {"modules": modules}


@router.get("/{module_id}")
async def get_module(module_id: str):
    db = get_db()
    module = await db.modules.find_one({"_id": module_id})
    if not module:
        raise HTTPException(status_code=404, detail="Module not found")
    module["id"] = module.pop("_id")
    return module
