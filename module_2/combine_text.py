from storage import chat_history,resume_texts
from langchain_core.messages import HumanMessage 

def combine_text(session_id : str):
    history = chat_history.get(session_id,[])
    resume_text = resume_texts.get(session_id,"")
    answers = [msg.content for msg in history if isinstance(msg, HumanMessage)]

    return resume_text + " " + "\n".join(answers)