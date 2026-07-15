from modulo_1.splitter import split_documents
from modulo_1.vectore_store import create_vectorstore
from modulo_1.interviwer import create_interviewer
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from dotenv import load_dotenv
from fastapi import APIRouter
from fastapi import UploadFile, File
import tempfile
import os
from langchain_community.document_loaders import PyPDFLoader
from database.resume_repo import save_resume

load_dotenv()

router = APIRouter()

from storage import chat_history, retrievers, resume_texts

def get_history(session_id):
    if session_id not in chat_history:
        chat_history[session_id] = []
    return chat_history[session_id] 


@router.post("/upload")
def upload_resume(session_id: str, file: UploadFile = File(...)):

    temp_dir = tempfile.gettempdir()
    file_path = os.path.join(temp_dir, file.filename)

    with open(file_path, "wb") as f:
        f.write(file.file.read())

    documents = PyPDFLoader(file_path).load()

    chunks = split_documents(documents)
    retriever = create_vectorstore(chunks)
    retrievers[session_id] = retriever.as_retriever()

    save_resume(session_id, "\n".join([doc.page_content for doc in documents]))
    
    return {"message": "Resume uploaded and processed successfully"}


@router.post("/start")
def start_interview(session_id: str):
    history = get_history(session_id)
    history.clear()  # Clear any existing chat history at the start of a new interview

    retriever = retrievers.get(session_id)
    if retriever is None:
        return {"error": "No resume found for this session_id. Please upload a resume first."}
    
    qa = create_interviewer(retriever)
    response = qa.invoke({
        "input": "Start the interview based on the resume",
        "chat_history": history
    })
    answer = response
    history.append(HumanMessage(content="Start interview"))
    history.append(AIMessage(content=answer))
    return {"question": answer}

@router.post("/answer")
def answer_question(session_id: str, user_input: str):
    history = get_history(session_id)

    retriever = retrievers.get(session_id)
    if retriever is None:
        return {"error": "No resume found for this session_id. Please upload a resume first."}
    
    qa = create_interviewer(retriever)

    history.append(HumanMessage(content=user_input))
    response = qa.invoke({"input": user_input, "chat_history": history})
    answer = response
    history.append(AIMessage(content=answer))
    return {"question": answer}