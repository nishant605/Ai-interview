from database.db_helper import execute_query

def save_resume(session_id, resume_text):
    query = """
    INSERT INTO resumes (session_id, resume_text)
    VALUES (%s, %s)
    ON DUPLICATE KEY UPDATE resume_text = VALUES(resume_text)
    """
    execute_query(query, (session_id, resume_text))


def get_resume(session_id):
    query = "SELECT resume_text FROM resumes WHERE session_id = %s"
    result = execute_query(query, (session_id,), fetch_one=True)

    return result["resume_text"] if result else None