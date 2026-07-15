from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()
llm = ChatGroq(model="llama-3.3-70b-versatile",temperature=0.7)

prompt = ChatPromptTemplate.from_template("""
Extract ONLY technical skills from the resume.
{resume}
Rules:
- Return only skill names
- No explanations
- No sentences
- No words like "skills", "experience", "knowledge"
- Each skill should be 1–2 words max

Format:
python, sql, machine learning, pandas""")

def extract_skills(resume):
    chain = prompt | llm | StrOutputParser()
    return chain.invoke({"resume": resume})