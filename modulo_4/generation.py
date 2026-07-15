from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from fastapi import FastAPI,APIRouter
from pydantic import BaseModel
from typing import Literal
from database.db import get_connection
from database.db_helper import execute_query

def save_questions_to_db(data, role, topic, difficulty, question_type):
    """Save generated question to DB. Non-fatal — logs warning on failure."""
    try:
        if question_type == "mcq":
            query = """
            INSERT INTO questions (
                role, topic, question,
                option_a, option_b, option_c, option_d,
                correct_answer, explanation, difficulty, type
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            return execute_query(query, (
                role, topic, data.question,
                data.options["A"], data.options["B"], data.options["C"], data.options["D"],
                data.correct_Label, data.explanation, difficulty, question_type
            ),return_id=True)

        elif question_type == "text":
            query = """
            INSERT INTO questions (
                role, topic, question,
                ideal_answer, explanation, difficulty, type
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            return execute_query(query, (
                role, topic, data.question,
                data.answer, data.explanation, difficulty, question_type
            ),return_id=True)
    except Exception as e:
        print(f"[WARN] Could not save question to DB (non-fatal): {e}")
        return None

class MCQ(BaseModel):
    question: str
    options: dict[Literal["A", "B", "C", "D"], str]
    correct_Label: Literal["A", "B", "C", "D"]
    explanation: str

class ShortAnswer(BaseModel):
    question: str
    answer: str
    explanation: str
    type: str = "text"

router = APIRouter()
load_dotenv()
llm = ChatGroq(model="llama-3.3-70b-versatile",temperature=0.7)

parser = PydanticOutputParser(pydantic_object=MCQ)

prompt = PromptTemplate(template="""Generate a multiple choice question for a {role} placement interview.

Topic: {topic}
Difficulty: {difficulty}

Return ONLY valid JSON. No extra text.

Format:
{format_instructions}""", input_variables=["role", "topic", "difficulty"], partial_variables={"format_instructions": parser.get_format_instructions()})

short_prompt = PromptTemplate(template="""Generate a SHORT ANSWER interview question.

Role: {role}
Topic: {topic}
Difficulty: {difficulty}

RULES:
- Generate a UNIQUE question each time
- Cover DIFFERENT subtopics of {topic}
- Avoid repeating similar concepts
- Make questions conceptually diverse must follow the above rules to ensure variety and depth in the generated questions.
- Answer should be 2-3 lines
- Include concept explanation
- Avoid one-word answers
                              
Most importantly, make questions diverse and non-repetitive.

Return ONLY JSON.

Format:
{format_instructions}""", input_variables=["role", "topic", "difficulty"], partial_variables={"format_instructions": PydanticOutputParser(pydantic_object=ShortAnswer).get_format_instructions()})

chain = prompt | llm | parser
short_chain = short_prompt | llm | PydanticOutputParser(pydantic_object=ShortAnswer)
questions = []

@router.post("/generate_question")
def generate_question(role: str, topic: str, n: int = 5, difficulty: str = "medium",question_type: str = "mcq"):
    seen = set()  # To track seen questions and avoid duplicates
    questions = []

    while len(questions) < n:
        if question_type == "mcq":
            result = chain.invoke({"role": role, "topic": topic, "difficulty": difficulty})
        else:
            result = short_chain.invoke({"role": role, "topic": topic, "difficulty": difficulty})
        if result.question in seen: 
            continue
        seen.add(result.question)
        
        q_id = save_questions_to_db(result, role, topic, difficulty, question_type)
        q_dict = result.model_dump()  # Convert Pydantic model to dictionary
        q_dict["id"] = q_id  

        questions.append(q_dict)
    print("Generated:", result.question)
    return questions