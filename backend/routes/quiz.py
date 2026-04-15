from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from database import get_db
from routes.auth import get_current_user
from datetime import datetime
import google.generativeai as genai
import os
import json
import re
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-1.5-flash")

router = APIRouter()

# In-memory quiz cache to avoid regenerating every request
quiz_cache: dict = {}


class QuizSubmission(BaseModel):
    module_id: str
    answers: list[int]  # Index of selected option for each question


async def generate_quiz_questions(topic: str, module_id: str) -> list:
    if module_id in quiz_cache:
        return quiz_cache[module_id]

    prompt = f"""Generate exactly 5 multiple choice questions about: "{topic}"

Return ONLY a valid JSON array with this exact structure:
[
  {{
    "question": "Question text here?",
    "options": ["Option A", "Option B", "Option C", "Option D"],
    "correct": 0,
    "explanation": "Brief explanation of why this answer is correct."
  }}
]

Rules:
- correct is the 0-based index of the correct option
- Make questions educational and progressively harder
- Keep explanations concise (1-2 sentences)
- Return ONLY the JSON array, no other text"""

    try:
        response = model.generate_content(prompt)
        text = response.text.strip()
        # Extract JSON from response
        json_match = re.search(r'\[[\s\S]*\]', text)
        if json_match:
            questions = json.loads(json_match.group())
            quiz_cache[module_id] = questions
            return questions
    except Exception as e:
        print(f"Gemini quiz generation error: {e}")

    # Fallback questions if AI fails
    return [
        {
            "question": f"Which best describes {topic.split()[0]}?",
            "options": ["A mathematical formula", "A learning algorithm", "A database", "A programming language"],
            "correct": 1,
            "explanation": "ML algorithms learn patterns from data."
        }
    ]


@router.get("/{module_id}")
async def get_quiz(module_id: str):
    db = get_db()
    module = await db.modules.find_one({"_id": module_id})
    if not module:
        raise HTTPException(status_code=404, detail="Module not found")

    topic = module.get("quiz_topic", module.get("title"))
    questions = await generate_quiz_questions(topic, module_id)

    # Strip correct answers before sending to frontend
    safe_questions = [
        {
            "question": q["question"],
            "options": q["options"],
            "explanation": ""  # Hidden until submitted
        }
        for q in questions
    ]
    return {"module_id": module_id, "questions": safe_questions, "total": len(safe_questions)}


@router.post("/submit")
async def submit_quiz(submission: QuizSubmission, current_user: dict = Depends(get_current_user)):
    db = get_db()
    module_id = submission.module_id

    module = await db.modules.find_one({"_id": module_id})
    if not module:
        raise HTTPException(status_code=404, detail="Module not found")

    topic = module.get("quiz_topic", module.get("title"))
    questions = await generate_quiz_questions(topic, module_id)

    if len(submission.answers) != len(questions):
        raise HTTPException(status_code=400, detail="Answer count mismatch")

    # Score the quiz
    score = 0
    results = []
    for i, (answer, question) in enumerate(zip(submission.answers, questions)):
        is_correct = answer == question["correct"]
        if is_correct:
            score += 1
        results.append({
            "question": question["question"],
            "your_answer": question["options"][answer] if 0 <= answer < len(question["options"]) else "N/A",
            "correct_answer": question["options"][question["correct"]],
            "is_correct": is_correct,
            "explanation": question["explanation"]
        })

    percentage = round((score / len(questions)) * 100)
    points_earned = score * 10

    # Save progress
    user_id = current_user["id"]
    existing = await db.progress.find_one({"user_id": user_id, "module_id": module_id})

    if existing:
        if percentage > existing.get("quiz_score", 0):
            await db.progress.update_one(
                {"user_id": user_id, "module_id": module_id},
                {"$set": {"quiz_score": percentage, "updated_at": datetime.utcnow()}}
            )
    else:
        await db.progress.insert_one({
            "user_id": user_id,
            "module_id": module_id,
            "quiz_score": percentage,
            "completed": True,
            "points_earned": points_earned,
            "completed_at": datetime.utcnow()
        })
        # Update user total score and completed modules
        await db.users.update_one(
            {"_id": __import__("bson").ObjectId(user_id)},
            {
                "$inc": {"total_score": points_earned},
                "$addToSet": {"completed_modules": module_id}
            }
        )
        # Award badges
        completed_count = len(current_user.get("completed_modules", [])) + 1
        badges_to_award = []
        if completed_count == 1:
            badges_to_award.append("🎯 First Quiz")
        if percentage == 100:
            badges_to_award.append("💯 Perfect Score")
        if percentage >= 80:
            badges_to_award.append("🌟 High Achiever")
        if badges_to_award:
            await db.users.update_one(
                {"_id": __import__("bson").ObjectId(user_id)},
                {"$addToSet": {"badges": {"$each": badges_to_award}}}
            )

    # Update leaderboard
    updated_user = await db.users.find_one({"_id": __import__("bson").ObjectId(user_id)})
    await db.leaderboard.replace_one(
        {"user_id": user_id},
        {
            "user_id": user_id,
            "name": updated_user["name"],
            "total_score": updated_user.get("total_score", 0),
            "completed_modules": len(updated_user.get("completed_modules", [])),
            "badges": updated_user.get("badges", []),
            "streak": updated_user.get("streak", 0),
            "updated_at": datetime.utcnow()
        },
        upsert=True
    )

    return {
        "score": score,
        "total": len(questions),
        "percentage": percentage,
        "points_earned": points_earned,
        "results": results
    }
