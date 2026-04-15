from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-1.5-flash")

router = APIRouter()


class ExplainRequest(BaseModel):
    concept: str
    context: str = ""


class SimulateRequest(BaseModel):
    type: str  # "spam", "sentiment", "classify"
    text: str


@router.post("/explain")
async def explain_concept(request: ExplainRequest):
    prompt = f"""You are an expert ML tutor. Explain the following concept clearly and concisely for a student learning Machine Learning:

Concept: {request.concept}
{f'Context: {request.context}' if request.context else ''}

Provide:
1. A clear, simple explanation (2-3 sentences)
2. One real-world analogy
3. One key takeaway

Keep the total response under 200 words. Be engaging and educational."""

    try:
        response = model.generate_content(prompt)
        return {"explanation": response.text, "concept": request.concept}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI explanation failed: {str(e)}")


@router.post("/simulate")
async def run_simulation(request: SimulateRequest):
    if request.type == "spam":
        prompt = f"""Analyze this text for spam detection:
Text: "{request.text}"

Respond in JSON format:
{{
  "classification": "SPAM" or "NOT SPAM",
  "confidence": <0-100 number>,
  "indicators": ["list", "of", "spam", "indicators", "found"],
  "explanation": "Brief explanation of the classification"
}}

Return ONLY valid JSON."""

    elif request.type == "sentiment":
        prompt = f"""Perform sentiment analysis on this text:
Text: "{request.text}"

Respond in JSON format:
{{
  "sentiment": "POSITIVE", "NEGATIVE", or "NEUTRAL",
  "confidence": <0-100 number>,
  "emotions": ["detected", "emotions"],
  "explanation": "Brief explanation"
}}

Return ONLY valid JSON."""

    elif request.type == "classify":
        prompt = f"""Classify this text into a category (e.g., Technology, Sports, Politics, Entertainment, Science, Business, Health, Education):
Text: "{request.text}"

Respond in JSON format:
{{
  "category": "<category name>",
  "confidence": <0-100 number>,
  "subcategory": "<more specific category>",
  "keywords": ["key", "words", "found"],
  "explanation": "Brief explanation"
}}

Return ONLY valid JSON."""

    else:
        raise HTTPException(status_code=400, detail="Invalid simulation type")

    try:
        response = model.generate_content(prompt)
        import json, re
        text = response.text.strip()
        json_match = re.search(r'\{[\s\S]*\}', text)
        if json_match:
            result = json.loads(json_match.group())
            return {"type": request.type, "input": request.text, "result": result}
        raise ValueError("No JSON found in response")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Simulation failed: {str(e)}")


@router.post("/hint")
async def get_coding_hint(request: ExplainRequest):
    prompt = f"""A student is working on a coding exercise. Provide a helpful hint, NOT the full solution.

Problem/Code: {request.concept}

Give:
1. A helpful conceptual hint (don't give the answer)
2. Which Python library/function they should look into
3. A pseudocode skeleton if helpful

Keep it under 150 words."""

    try:
        response = model.generate_content(prompt)
        return {"hint": response.text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Hint generation failed: {str(e)}")
