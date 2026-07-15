from modulo_3.main import analyze_resume
from module_2.rewriter import improve_resume
from module_2.combine_text import combine_text

def optimize_resume(resume_text, role, session_id: str):

    combined_text = combine_text(session_id)  # Assuming you have a session_id available    
    result = analyze_resume(combined_text, role)

    missing_skills = result["missing_skills"]

    response = improve_resume(combined_text, missing_skills)

    return{
        "score" : result["score"],
        "missing_skills": missing_skills,
        "recommendations": result["recommendations"],
        "optimized_resume": response
    }