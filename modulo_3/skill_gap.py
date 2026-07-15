from fastapi import APIRouter
from modulo_3.main import analyze_resume

router = APIRouter()

@router.post("/analyze")
def analyze(resume_text: str, role: str):
    result = analyze_resume(resume_text, role)
    return result