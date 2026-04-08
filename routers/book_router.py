from fastapi import APIRouter
from schemas.book_schema import Livro
from services.book_service import *

roteador = APIRouter()

@roteador.get("/livros")
def listar_livros():
    return servico_buscar_todos_livros()

@roteador.post("/livros")
def criar_livro(livro: Livro):
    return servico_criar_livro(livro)

@roteador.get("/livros/{id_livro}")
def buscar_livro(id_livro: str):
    return servico_buscar_livro_por_id(id_livro)

@roteador.put("/livros/{id_livro}")
def atualizar_livro(id_livro: str, livro: Livro):
    return servico_atualizar_livro(id_livro, livro)

@roteador.delete("/livros/{id_livro}")
def deletar_livro(id_livro: str):
    return servico_deletar_livro(id_livro)
