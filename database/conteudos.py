import sqlite3
from database.connection import usar_conexao


def cadastrar_conteudo(materia_id, nome, conexao=None):
    nome = nome.strip()

    if not nome:
        raise ValueError("O nome do conteúdo não pode estar vazio.")

    try:
        with usar_conexao(conexao) as conexao:
            return conexao.execute(
                """
                INSERT INTO conteudos (materia_id, nome)
                VALUES (?, ?)
                """,
                (materia_id, nome)
            ).lastrowid

    except sqlite3.IntegrityError as erro:
        if "FOREIGN KEY constraint failed" in str(erro):
            raise ValueError("A matéria informada não existe.")

        if "UNIQUE constraint failed" in str(erro):
            raise ValueError("Esse conteúdo já está cadastrado nessa matéria.")

        raise


def listar_conteudos(materia_id, conexao=None):
    with usar_conexao(conexao) as conexao:
        return conexao.execute(
            """
            SELECT id, nome
            FROM conteudos
            WHERE materia_id = ?
            ORDER BY nome
            """,
            (materia_id,)
        ).fetchall()


def listar_todos_conteudos(conexao=None):
    with usar_conexao(conexao) as conexao:
        return conexao.execute(
            """
            SELECT
                conteudos.id,
                conteudos.nome,
                materias.nome AS materia
            FROM conteudos
            INNER JOIN materias
                ON conteudos.materia_id = materias.id
            ORDER BY materias.nome, conteudos.nome
            """
        ).fetchall()
