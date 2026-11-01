import sqlite3
from database.connection import conectar


def registrar_tentativa(
    questao_id,
    resposta,
    acertou,
    observacao=None
):
    if not isinstance(acertou, bool):
        raise ValueError("O resultado deve ser True ou False.")

    if resposta is not None:
        resposta = resposta.strip()

    conexao = conectar()

    try:
        cursor = conexao.execute(
            """
            INSERT INTO tentativas (
                questao_id,
                resposta,
                acertou,
                observacao
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                questao_id,
                resposta,
                int(acertou),
                observacao
            )
        )

        conexao.commit()

        return cursor.lastrowid

    except sqlite3.IntegrityError as erro:
        if "FOREIGN KEY constraint failed" in str(erro):
            raise ValueError("A questão informada não existe.")

        raise

    finally:
        conexao.close()


def buscar_tentativa(tentativa_id):
    conexao = conectar()

    try:
        cursor = conexao.execute(
            """
            SELECT *
            FROM tentativas
            WHERE id = ?
            """,
            (tentativa_id,)
        )

        tentativa = cursor.fetchone()

        return tentativa

    finally:
        conexao.close()


def listar_tentativas_por_questao(questao_id):
    conexao = conectar()

    try:
        cursor = conexao.execute(
            """
            SELECT
                id,
                resposta,
                acertou,
                observacao,
                respondida_em
            FROM tentativas
            WHERE questao_id = ?
            ORDER BY respondida_em DESC
            """,
            (questao_id,)
        )

        tentativas = cursor.fetchall()

        return tentativas

    finally:
        conexao.close()


def listar_todas_tentativas():
    conexao = conectar()

    try:
        cursor = conexao.execute(
            """
            SELECT
                tentativas.id,
                questoes.enunciado,
                tentativas.resposta,
                tentativas.acertou,
                tentativas.observacao,
                tentativas.respondida_em
            FROM tentativas
            INNER JOIN questoes
                ON tentativas.questao_id = questoes.id
            ORDER BY tentativas.respondida_em DESC
            """
        )

        tentativas = cursor.fetchall()

        return tentativas

    finally:
        conexao.close()


def calcular_desempenho():
    conexao = conectar()

    try:
        cursor = conexao.execute(
            """
            SELECT
                COUNT(*) AS total,
                SUM(acertou) AS acertos,
                COUNT(*) - SUM(acertou) AS erros
            FROM tentativas
            """
        )

        desempenho = cursor.fetchone()

        total, acertos, erros = desempenho

        if total == 0:
            return {
                "total": 0,
                "acertos": 0,
                "erros": 0,
                "aproveitamento": 0
            }

        aproveitamento = (acertos / total) * 100

        return {
            "total": total,
            "acertos": acertos,
            "erros": erros,
            "aproveitamento": round(aproveitamento, 2)
        }

    finally:
        conexao.close()
