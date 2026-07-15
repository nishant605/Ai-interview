from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from uuid import uuid4
from modulo_1.chatbot import router as chatbot_router
from modulo_3.analyzer import router as analyzer_router
from modulo_4.generation import router as gen_router
from modulo_4.evaluate import router as eval_router
from module_2.router import router as optimizer_router

app = FastAPI(title="AI App") 


@app.on_event("startup")
def create_session_id():
    app.state.session_id = uuid4().hex

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chatbot_router, prefix="/chatbot")
app.include_router(analyzer_router, prefix="/analyzer")
app.include_router(gen_router, prefix="/generation")
app.include_router(eval_router, prefix="/evaluation")
app.include_router(optimizer_router, prefix="/optimizer")
@app.get("/")
def read_root():
    return {
        "message": "Welcome to the AI App!",
        "session_id": app.state.session_id,
    }


@app.get("/session-id")
def get_session_id():
    return {"session_id": app.state.session_id}