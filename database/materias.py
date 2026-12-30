import sqlite3
from database.connection import usar_conexao


def cadastrar_materia(nome, conexao=None):
    nome = nome.strip()

    if not nome:
        raise ValueError("O nome da matéria não pode estar vazio.")

    try:
        with usar_conexao(conexao) as conexao:
            return conexao.execute(
                "INSERT INTO materias (nome) VALUES (?)",
                (nome,)
            ).lastrowid

    except sqlite3.IntegrityError:
        raise ValueError("Essa matéria já está cadastrada.")


def listar_materias(conexao=None):
    with usar_conexao(conexao) as conexao:
        return conexao.execute(
            "SELECT id, nome FROM materias ORDER BY nome"
        ).fetchall()
