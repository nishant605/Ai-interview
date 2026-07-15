from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
from dotenv import load_dotenv

prompt = ChatPromptTemplate.from_template("""
List top 10 required skills for a {role}.
Return as comma-separated list.
Rules:
- Return only skill names
- No explanations
- No sentences
- No words like "skills", "experience", "knowledge"
- Each skill should be 1–2 words max

Format:
python, sql, machine learning, pandas""")

load_dotenv()
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.7)

def get_role_skills(role):
    chain = prompt | llm | StrOutputParser()
    return chain.invoke({"role": role})