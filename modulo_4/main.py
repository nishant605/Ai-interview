from fastapi import FastAPI
from modulo_4.generation import router as gen_router
from modulo_4.evaluate import router as eval_router

app = FastAPI()

app.include_router(gen_router)
app.include_router(eval_router)     