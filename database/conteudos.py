import sqlite3
from database.connection import conectar

def cadastrar_conteudo(materia_id, nome):
    nome = nome.strip()

    if not nome:
        raise ValueError("O nome do conteúdo não pode estar vazio.")

    conexao = conectar()

    try:
        cursor = conexao.execute(
            """
            INSERT INTO conteudos (materia_id, nome)
            VALUES (?, ?)
            """,
            (materia_id, nome)
        )

        conexao.commit()

        return cursor.lastrowid

    except sqlite3.IntegrityError as erro:
        if "FOREIGN KEY constraint failed" in str(erro):
            raise ValueError("A disciplina informada não existe.")

        if "UNIQUE constraint failed" in str(erro):
            raise ValueError("Esse conteúdo já está cadastrado nessa disciplina.")

        raise

    finally:
        conexao.close()


def listar_conteudos(materia_id):
    conexao = conectar()

    try:
        cursor = conexao.execute(
            """
            SELECT id, nome
            FROM conteudos
            WHERE materia_id = ?
            ORDER BY nome
            """,
            (materia_id,)
        )

        conteudos = cursor.fetchall()

        return conteudos

    finally:
        conexao.close()


def listar_todos_conteudos():
    conexao = conectar()

    try:
        cursor = conexao.execute(
            """
            SELECT
                conteudos.id,
                conteudos.nome,
                materias.nome
            FROM conteudos
            INNER JOIN materias
                ON conteudos.materia_id = materias.id
            ORDER BY materias.nome, conteudos.nome
            """
        )

        conteudos = cursor.fetchall()

        return conteudos

    finally:
        conexao.close()
