from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.7)

def improve_resume(resume_text: str , missing_skills: str):

    prompt = PromptTemplate(
    template="""
Analyze the following resume carefully.

Resume:
{resume_text}

Missing Skills:
{missing_skills}

Your task:

1. Identify ADVANTAGES (strengths of the resume)
2. Identify DISADVANTAGES (weaknesses / missing areas)
3. Suggest IMPROVEMENTS
4. Rewrite the resume by naturally including missing skills

IMPORTANT:
- Be concise but clear
- Do not add fake experience
- Use bullet points

OUTPUT FORMAT:

Advantages:
- point 1
- point 2

Disadvantages:
- point 1
- point 2

Suggestions:
- point 1
- point 2

Optimized Resume:
- improved bullet points
""",
    input_variables=["resume_text", "missing_skills"],
)

    parser = StrOutputParser()

    chain = prompt | llm | parser

    response = chain.invoke({"resume_text": resume_text, "missing_skills":", ".join(missing_skills)})
    return response