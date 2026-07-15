from langchain_core.runnables import RunnableLambda
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from operator import itemgetter
from dotenv import load_dotenv

load_dotenv()
def create_interviewer(retriever):

    if not hasattr(retriever,"invoke"):
        retriever = retriever.as_retriever()  # Ensure we have a retriever with an invoke method

    llm = ChatGroq(model="llama-3.3-70b-versatile",temperature=0.7)

    prompt = ChatPromptTemplate.from_messages([
        ("system",
         """You are a professional interviewer.

         Use ONLY the provided resume context to ask questions.
    Do NOT assume anything not mentioned in the resume.
        Rules:
        - Ask one question at a time
        - Use resume context
        - Evaluate answers
        - Ask follow-up questions
        - Be strict but helpful
        
        Resume Context:
        {context}"""),

        MessagesPlaceholder(variable_name="chat_history"),

        ("human", "{input}")
    ])

    def format_docs(docs):
        return "\n\n".join([doc.page_content for doc in docs])

    chain = (
        {
            "context": RunnableLambda(lambda x: x["input"])  | retriever | RunnableLambda(format_docs),
            "input": itemgetter("input"),
            "chat_history": itemgetter("chat_history"),
        }
        | prompt
        | llm
        | StrOutputParser()
    )

    return chain