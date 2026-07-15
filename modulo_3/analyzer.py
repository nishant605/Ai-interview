from  modulo_3.main import analyze_resume
from fastapi import APIRouter
from database.resume_repo import get_resume
from pydantic import BaseModel

class SkillGapRequest(BaseModel):
    session_id: str
    role: str

router = APIRouter()

@router.post("/analyze")
def skill_gap(request: SkillGapRequest):
    session_id = request.session_id
    role = request.role

    # Assuming you have a way to retrieve the resume text based on session_id
    resume_text = get_resume(session_id)

    if not resume_text:
        return {"error": "Resume not found for the given session_id"}

    result = analyze_resume(resume_text, role)
    return result