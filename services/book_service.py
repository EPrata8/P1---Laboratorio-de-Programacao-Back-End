from repositories.book_repository import *

def formatar_livro(livro):
    livro["_id"] = str(livro["_id"])
    return livro

def servico_criar_livro(livro):
    resultado = criar_livro(livro.model_dump())
    return {"mensagem": "Livro criado", "id": str(resultado.inserted_id)}

def servico_buscar_todos_livros():
    livros = buscar_todos_livros()
    return [formatar_livro(livro) for livro in livros]

def servico_buscar_livro_por_id(id_livro):
    try:
        livro = buscar_livro_por_id(id_livro)
    except:
        return {"erro": "ID inválido"}
    if not livro:
        return {"erro": "Livro não encontrado"}
    return formatar_livro(livro)

def servico_atualizar_livro(id_livro, livro):
    try:
        resultado = atualizar_livro(id_livro, livro.model_dump())
    except:
        return {"erro": "ID inválido"}
    if resultado.matched_count == 0:
        return {"erro": "Livro não encontrado"}
    return {"mensagem": "Livro atualizado"}

def servico_deletar_livro(id_livro):
    try:
        resultado = deletar_livro(id_livro)
    except:
        return {"erro": "ID inválido"}
    if resultado.deleted_count == 0:
        return {"erro": "Livro não encontrado"}
    return {"mensagem": "Livro deletado"}
