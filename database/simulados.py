from database.connection import usar_conexao


# O quiz é o modo "treino" (ADR-003).
MODOS = {
    "treino": "Quiz",
    "simulado": "Simulado"
}


def cadastrar_simulado(nome, modo, questoes_ids, conexao=None):
    """Grava o quiz ou simulado e suas questões, na ordem recebida."""
    nome = nome.strip()

    if not nome:
        raise ValueError("O nome não pode estar vazio.")

    if modo not in MODOS:
        raise ValueError("O modo deve ser treino ou simulado.")

    if not questoes_ids:
        raise ValueError("É preciso ter ao menos uma questão.")

    if len(set(questoes_ids)) != len(questoes_ids):
        raise ValueError("Uma questão não pode se repetir.")

    with usar_conexao(conexao) as conexao:
        simulado_id = conexao.execute(
            "INSERT INTO simulados (nome, modo) VALUES (?, ?)",
            (nome, modo)
        ).lastrowid

        conexao.executemany(
            """
            INSERT INTO simulado_questoes (simulado_id, questao_id, ordem)
            VALUES (?, ?, ?)
            """,
            [
                (simulado_id, questao_id, ordem)
                for ordem, questao_id in enumerate(questoes_ids, start=1)
            ]
        )

        return simulado_id


def buscar_simulado(simulado_id, conexao=None):
    with usar_conexao(conexao) as conexao:
        return conexao.execute(
            "SELECT * FROM simulados WHERE id = ?",
            (simulado_id,)
        ).fetchone()


def listar_simulados(conexao=None):
    with usar_conexao(conexao) as conexao:
        return conexao.execute(
            """
            SELECT
                simulados.id,
                simulados.nome,
                simulados.modo,
                datetime(simulados.criado_em, 'localtime') AS criado_em,
                datetime(simulados.finalizado_em, 'localtime') AS finalizado_em,
                COUNT(simulado_questoes.id) AS questoes,
                COUNT(tentativas.id) AS respondidas
            FROM simulados
            LEFT JOIN simulado_questoes
                ON simulado_questoes.simulado_id = simulados.id
            LEFT JOIN tentativas
                ON tentativas.simulado_questao_id = simulado_questoes.id
            GROUP BY simulados.id
            ORDER BY simulados.id DESC
            """
        ).fetchall()


def listar_questoes_do_simulado(simulado_id, conexao=None):
    """Lista as questões em ordem, com a tentativa de cada uma, se houver."""
    with usar_conexao(conexao) as conexao:
        return conexao.execute(
            """
            SELECT
                simulado_questoes.id,
                simulado_questoes.questao_id,
                simulado_questoes.ordem,
                tentativas.id AS tentativa_id,
                tentativas.resposta,
                tentativas.acertou
            FROM simulado_questoes
            LEFT JOIN tentativas
                ON tentativas.simulado_questao_id = simulado_questoes.id
            WHERE simulado_questoes.simulado_id = ?
            ORDER BY simulado_questoes.ordem
            """,
            (simulado_id,)
        ).fetchall()


def marcar_finalizado(simulado_id, conexao=None):
    with usar_conexao(conexao) as conexao:
        return conexao.execute(
            """
            UPDATE simulados
            SET finalizado_em = CURRENT_TIMESTAMP
            WHERE id = ? AND finalizado_em IS NULL
            """,
            (simulado_id,)
        ).rowcount > 0
