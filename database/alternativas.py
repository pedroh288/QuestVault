import sqlite3
from database.connection import conectar


def cadastrar_alternativa(questao_id, letra, texto, correta=False):
    letra = letra.strip().upper()
    texto = texto.strip()

    if not letra:
        raise ValueError("A letra da alternativa não pode estar vazia.")

    if not texto:
        raise ValueError("O texto da alternativa não pode estar vazio.")

    if not isinstance(correta, bool):
        raise ValueError("O campo correta deve ser True ou False.")

    conexao = conectar()

    try:
        cursor = conexao.execute(
            """
            INSERT INTO alternativas (
                questao_id,
                letra,
                texto,
                correta
            )
            VALUES (?, ?, ?, ?)
            """,
            (questao_id, letra, texto, int(correta))
        )

        conexao.commit()

        return cursor.lastrowid

    except sqlite3.IntegrityError as erro:
        if "FOREIGN KEY constraint failed" in str(erro):
            raise ValueError("A questão informada não existe.")

        if "UNIQUE constraint failed" in str(erro):
            raise ValueError("Essa letra já está cadastrada nessa questão.")

        raise

    finally:
        conexao.close()


def listar_alternativas(questao_id):
    conexao = conectar()

    try:
        cursor = conexao.execute(
            """
            SELECT id, letra, texto, correta
            FROM alternativas
            WHERE questao_id = ?
            ORDER BY letra
            """,
            (questao_id,)
        )

        alternativas = cursor.fetchall()

        return alternativas

    finally:
        conexao.close()


def buscar_alternativa_correta(questao_id):
    conexao = conectar()

    try:
        cursor = conexao.execute(
            """
            SELECT id, letra, texto
            FROM alternativas
            WHERE questao_id = ? AND correta = 1
            """,
            (questao_id,)
        )

        alternativa = cursor.fetchone()

        return alternativa

    finally:
        conexao.close()


def excluir_alternativas(questao_id):
    conexao = conectar()

    try:
        cursor = conexao.execute(
            """
            DELETE FROM alternativas
            WHERE questao_id = ?
            """,
            (questao_id,)
        )

        conexao.commit()

        return cursor.rowcount

    finally:
        conexao.close()
