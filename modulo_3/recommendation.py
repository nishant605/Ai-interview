from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()
llm = ChatGroq(model="llama-3.3-70b-versatile",temperature=0.7)

prompt = ChatPromptTemplate.from_template("""ser is missing these skills: {skills}
For each skill, suggest:
- best course
- project idea
- time to learn""")

def recommend_learning(skills):
    chain = prompt | llm | StrOutputParser()
    return chain.invoke({"skills": ", ".join(skills)})