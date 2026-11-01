import sqlite3
from database.connection import conectar

def cadastrar_materia(nome):
    nome = nome.strip()

    if not nome:
        raise ValueError("O nome da disciplina não pode estar vazio.")

    conexao = conectar()

    try:
        cursor = conexao.execute(
            "INSERT INTO materias (nome) VALUES (?)",
            (nome,)
        )

        conexao.commit()

        return cursor.lastrowid

    except sqlite3.IntegrityError:
        raise ValueError("Essa disciplina já está cadastrada.")

    finally:
        conexao.close()


def listar_materias():
    conexao = conectar()

    try:
        cursor = conexao.execute(
            "SELECT id, nome FROM materias ORDER BY nome"
        )

        materias = cursor.fetchall()

        return materias

    finally:
        conexao.close()