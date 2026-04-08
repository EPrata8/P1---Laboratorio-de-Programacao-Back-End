from database import colecao_livros
from bson import ObjectId

def criar_livro(dicionario_livro):
    return colecao_livros.insert_one(dicionario_livro)

def buscar_todos_livros():
    return list(colecao_livros.find())

def buscar_livro_por_id(id_livro):
    return colecao_livros.find_one({"_id": ObjectId(id_livro)})

def atualizar_livro(id_livro, dicionario_livro):
    return colecao_livros.update_one(
        {"_id": ObjectId(id_livro)},
        {"$set": dicionario_livro}
    )

def deletar_livro(id_livro):
    return colecao_livros.delete_one(
        {"_id": ObjectId(id_livro)}
    )
