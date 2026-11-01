import sqlite3
from database.connection import conectar


def cadastrar_questao(
    conteudo_id,
    enunciado,
    dificuldade,
    tipo,
    fonte=None,
    prova=None,
    ano=None,
    especificacao=None,
    resolucao=None
):
    enunciado = enunciado.strip()

    if not enunciado:
        raise ValueError("O enunciado não pode estar vazio.")

    if dificuldade not in (1, 2, 3):
        raise ValueError("A dificuldade deve ser 1, 2 ou 3.")

    tipos_validos = ("multipla_escolha", "verdadeiro_falso")

    if tipo not in tipos_validos:
        raise ValueError("Tipo de questão inválido.")

    if ano is not None and ano <= 0:
        raise ValueError("O ano informado é inválido.")

    conexao = conectar()

    try:
        cursor = conexao.execute(
            """
            INSERT INTO questoes (
                conteudo_id,
                enunciado,
                dificuldade,
                tipo,
                fonte,
                prova,
                ano,
                especificacao,
                resolucao
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                conteudo_id,
                enunciado,
                dificuldade,
                tipo,
                fonte,
                prova,
                ano,
                especificacao,
                resolucao
            )
        )

        conexao.commit()

        return cursor.lastrowid

    except sqlite3.IntegrityError as erro:
        if "FOREIGN KEY constraint failed" in str(erro):
            raise ValueError("O conteúdo informado não existe.")

        raise

    finally:
        conexao.close()


def buscar_questao(questao_id):
    conexao = conectar()

    try:
        cursor = conexao.execute(
            """
            SELECT *
            FROM questoes
            WHERE id = ?
            """,
            (questao_id,)
        )

        questao = cursor.fetchone()

        return questao

    finally:
        conexao.close()


def listar_questoes():
    conexao = conectar()

    try:
        cursor = conexao.execute(
            """
            SELECT
                questoes.id,
                questoes.enunciado,
                questoes.dificuldade,
                questoes.tipo,
                conteudos.nome,
                materias.nome
            FROM questoes
            INNER JOIN conteudos
                ON questoes.conteudo_id = conteudos.id
            INNER JOIN materias
                ON conteudos.materia_id = materias.id
            ORDER BY questoes.id
            """
        )

        questoes = cursor.fetchall()

        return questoes

    finally:
        conexao.close()


def listar_questoes_por_conteudo(conteudo_id):
    conexao = conectar()

    try:
        cursor = conexao.execute(
            """
            SELECT id, enunciado, dificuldade, tipo
            FROM questoes
            WHERE conteudo_id = ?
            ORDER BY id
            """,
            (conteudo_id,)
        )

        questoes = cursor.fetchall()

        return questoes

    finally:
        conexao.close()


def excluir_questao(questao_id):
    conexao = conectar()

    try:
        cursor = conexao.execute(
            """
            DELETE FROM questoes
            WHERE id = ?
            """,
            (questao_id,)
        )

        conexao.commit()

        return cursor.rowcount > 0

    finally:
        conexao.close()