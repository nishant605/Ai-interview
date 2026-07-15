from fastapi import APIRouter
from database.db import get_connection
from database.db_helper import execute_query

router = APIRouter()

def save_to_db(user_id, question_id, candidate_answer, score):
    connection = get_connection()

    if connection is None:
        raise Exception("Database connection failed")
    
    cursor = connection.cursor()

    query = """
    INSERT INTO user_answers (
        user_id,
        question_id,
        candidate_answer,
        score
    )
    VALUES (%s, %s, %s, %s)
    """

    cursor.execute(query, (user_id, question_id, candidate_answer, score))

    connection.commit()
    cursor.close()
    connection.close()

def get_question_from_db(question_id):

    query = "SELECT question, correct_answer, ideal_answer,explanation FROM questions WHERE id = %s"
    result = execute_query(query, (question_id,), fetch_one=True)

    if result:
        return {
            "question": result["question"],
            "correct_option": result["correct_answer"],
            "ideal_answer": result["ideal_answer"],
            "explanation": result["explanation"],
        }
    else:
        return None 

model = None  
def get_model():
    global model
    if model is None:
        from sentence_transformers import SentenceTransformer
        model = SentenceTransformer('all-MiniLM-L6-v2')
    return model


def evaluate_mcq(selected_option, correct_option):
    score = 1.0 if selected_option == correct_option else 0.0
    return {"score": score, "verdict": "correct" if score else "wrong"}

def evaluate_short_answer(student_answer, ideal_answer):
    # Implement short answer evaluation logic here
    model = get_model()   

    from sentence_transformers import util

    student_embedding = model.encode(student_answer, convert_to_tensor=True)
    ideal_embedding = model.encode(ideal_answer, convert_to_tensor=True)    

    score = util.cos_sim(student_embedding,ideal_embedding).item()

    if score >= 0.65: 
        verdict = "correct"
    elif score >= 0.40: 
        verdict = "partial"
    else: 
        verdict = "wrong"
    return {"score": round(score, 3), "verdict": verdict}

@router.post("/evaluate")
def evaluate(question_id: int, q_type: str, user_id: int, answer: str):
    q = get_question_from_db(question_id) # Implement this function to fetch question details from the database

    if q is None:
        return {"error": "Question not found"}
    if q_type == "mcq":
        result = evaluate_mcq(answer, q['correct_option'])
    elif q_type == "text":
        result = evaluate_short_answer(answer, q['ideal_answer'])
    else:
        return {"error": "Invalid question type"}
    
    result["explanation"] = q.get("explanation")
 
    save_to_db(user_id, question_id, answer, result["score"])
    return result 
