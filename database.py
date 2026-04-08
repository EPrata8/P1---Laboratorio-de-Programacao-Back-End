from pymongo import MongoClient

URL_MONGO = "mongodb://mongodb:27017"

cliente = MongoClient(URL_MONGO)

banco = cliente["books_db"]

colecao_livros = banco["livros"]
