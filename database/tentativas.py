import sqlite3
from database.connection import usar_conexao


# O resultado de um simulado só aparece depois da finalização (RN-017). Por
# isso, as respostas de um simulado aberto ficam fora do histórico e do
# desempenho. As de um quiz aparecem na hora.
SEM_SIMULADO_ABERTO = """
    NOT EXISTS (
        SELECT 1
        FROM simulado_questoes
        INNER JOIN simulados
            ON simulado_questoes.simulado_id = simulados.id
        WHERE simulado_questoes.id = tentativas.simulado_questao_id
            AND simulados.modo = 'simulado'
            AND simulados.finalizado_em IS NULL
    )
"""


def registrar_tentativa(
    questao_id,
    resposta,
    acertou,
    observacao=None,
    simulado_questao_id=None,
    conexao=None
):
    if not isinstance(acertou, bool):
        raise ValueError("O resultado deve ser True ou False.")

    if resposta is not None:
        resposta = resposta.strip()

    try:
        with usar_conexao(conexao) as conexao:
            return conexao.execute(
                """
                INSERT INTO tentativas (
                    questao_id,
                    simulado_questao_id,
                    resposta,
                    acertou,
                    observacao
                )
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    questao_id,
                    simulado_questao_id,
                    resposta,
                    int(acertou),
                    observacao
                )
            ).lastrowid

    except sqlite3.IntegrityError as erro:
        if "FOREIGN KEY constraint failed" in str(erro):
            raise ValueError(
                "A questão não existe ou não faz parte do quiz ou simulado."
            )

        if "UNIQUE constraint failed" in str(erro):
            raise ValueError("Essa questão do quiz ou simulado já foi respondida.")

        raise


def buscar_tentativa(tentativa_id, conexao=None):
    with usar_conexao(conexao) as conexao:
        return conexao.execute(
            "SELECT * FROM tentativas WHERE id = ?",
            (tentativa_id,)
        ).fetchone()


def atualizar_observacao(tentativa_id, observacao, conexao=None):
    with usar_conexao(conexao) as conexao:
        return conexao.execute(
            "UPDATE tentativas SET observacao = ? WHERE id = ?",
            (observacao, tentativa_id)
        ).rowcount > 0


def listar_tentativas_por_questao(questao_id, conexao=None):
    return listar_todas_tentativas(questao_id, conexao)


def listar_todas_tentativas(questao_id=None, conexao=None):
    """Lista as tentativas, da mais recente para a mais antiga."""
    with usar_conexao(conexao) as conexao:
        return conexao.execute(
            f"""
            SELECT
                tentativas.id,
                tentativas.questao_id,
                questoes.enunciado,
                tentativas.resposta,
                tentativas.acertou,
                tentativas.observacao,
                datetime(tentativas.respondida_em, 'localtime') AS respondida_em,
                (
                    SELECT group_concat(categoria)
                    FROM tentativa_erros
                    WHERE tentativa_id = tentativas.id
                ) AS erros
            FROM tentativas
            INNER JOIN questoes
                ON tentativas.questao_id = questoes.id
            WHERE (:questao IS NULL OR questoes.id = :questao)
                AND {SEM_SIMULADO_ABERTO}
            ORDER BY tentativas.respondida_em DESC, tentativas.id DESC
            """,
            {"questao": questao_id}
        ).fetchall()


def calcular_desempenho(conexao=None):
    with usar_conexao(conexao) as conexao:
        total, acertos = conexao.execute(
            f"""
            SELECT COUNT(*), COALESCE(SUM(acertou), 0)
            FROM tentativas
            WHERE {SEM_SIMULADO_ABERTO}
            """
        ).fetchone()

    return resumir(total, acertos)


def resumir(total, acertos):
    return {
        "total": total,
        "acertos": acertos,
        "erros": total - acertos,
        "aproveitamento": round(acertos / total * 100, 2) if total else 0
    }
