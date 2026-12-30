import sqlite3
from database.connection import usar_conexao


def cadastrar_alternativa(questao_id, letra, texto, correta=False, conexao=None):
    letra = letra.strip().upper()
    texto = texto.strip()

    if not letra:
        raise ValueError("A letra da alternativa não pode estar vazia.")

    if not texto:
        raise ValueError("O texto da alternativa não pode estar vazio.")

    if not isinstance(correta, bool):
        raise ValueError("O campo correta deve ser True ou False.")

    try:
        with usar_conexao(conexao) as conexao:
            return conexao.execute(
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
            ).lastrowid

    except sqlite3.IntegrityError as erro:
        if "FOREIGN KEY constraint failed" in str(erro):
            raise ValueError("A questão informada não existe.")

        if "alternativas.letra" in str(erro):
            raise ValueError("Essa letra já está cadastrada nessa questão.")

        if "UNIQUE constraint failed" in str(erro):
            raise ValueError("Essa questão já tem uma alternativa correta.")

        raise


def listar_alternativas(questao_id, conexao=None):
    with usar_conexao(conexao) as conexao:
        return conexao.execute(
            """
            SELECT id, letra, texto, correta
            FROM alternativas
            WHERE questao_id = ?
            ORDER BY id
            """,
            (questao_id,)
        ).fetchall()


def buscar_alternativa_correta(questao_id, conexao=None):
    with usar_conexao(conexao) as conexao:
        return conexao.execute(
            """
            SELECT id, letra, texto
            FROM alternativas
            WHERE questao_id = ? AND correta = 1
            """,
            (questao_id,)
        ).fetchone()


def excluir_alternativas(questao_id, conexao=None):
    with usar_conexao(conexao) as conexao:
        return conexao.execute(
            "DELETE FROM alternativas WHERE questao_id = ?",
            (questao_id,)
        ).rowcount
