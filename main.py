from fastapi import FastAPI
from routers.book_router import roteador

aplicacao = FastAPI()

aplicacao.include_router(roteador)

@aplicacao.get("/")
def inicio():
    return {"mensagem": "FastAPI + MongoDB + Docker"}
