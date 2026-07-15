from modulo_3.skills import extract_skills
from modulo_3.role_skill import get_role_skills
from modulo_3.scorer import compare_skill
from modulo_3.recommendation import recommend_learning

def clean_skills(skills):
    cleaned = []
    for s in skills:
        s = s.strip().lower()
        cleaned.append(s)
    return cleaned

def analyze_resume(resume, role):

    user_skills = clean_skills(extract_skills(resume).split(","))
    role_skills = clean_skills(get_role_skills(role).split(","))

    results = compare_skill(user_skills, role_skills)

    recs = recommend_learning(results["missing_skills"])

    return{
        "score": results["score"],
        "common_skills": results["common_skills"],
        "missing_skills": results["missing_skills"],
        "recommendations": recs
    }
