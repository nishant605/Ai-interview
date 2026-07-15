from fastapi import APIRouter
from database.resume_repo import get_resume
from module_2.optimizer import optimize_resume
from pydantic import BaseModel

class OptimizeRequest(BaseModel):
    session_id: str
    job_description: str

router = APIRouter()

@router.post("/optimize")
def optimize(req: OptimizeRequest):
    
    resume_text = get_resume(req.session_id)
    if not resume_text:
        return {"error": "Resume text not found for the given session_id."}
    
    result = optimize_resume(resume_text, req.job_description, req.session_id)
    return result