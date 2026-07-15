def compare_skill(user_skill, job_skill):

    user_skills_set = set(user_skill)
    job_skills_set = set(job_skill)

    common_skills = user_skills_set.intersection(job_skills_set)
    missing_skills = job_skills_set - user_skills_set

    score = len(common_skills) / len(job_skills_set) * 100

    return {
        "score": round(score, 2),
        "common_skills": list(common_skills),
        "missing_skills": list(missing_skills)
    }