import sqlite3
from database.connection import usar_conexao


DIFICULDADES = {
    1: "Muito fácil",
    2: "Fácil",
    3: "Médio",
    4: "Difícil",
    5: "Muito difícil"
}

TIPOS = {
    "multipla_escolha": "Múltipla escolha",
    "verdadeiro_falso": "Verdadeiro ou falso"
}


def _validar(enunciado, dificuldade, ano):
    if not enunciado:
        raise ValueError("O enunciado não pode estar vazio.")

    if dificuldade not in DIFICULDADES:
        raise ValueError("A dificuldade deve ser de 1 a 5.")

    if ano is not None and ano <= 0:
        raise ValueError("O ano informado é inválido.")


def cadastrar_questao(
    conteudo_id,
    enunciado,
    dificuldade,
    tipo,
    fonte=None,
    prova=None,
    ano=None,
    especificacao=None,
    resolucao=None,
    conexao=None
):
    enunciado = enunciado.strip()
    _validar(enunciado, dificuldade, ano)

    if tipo not in TIPOS:
        raise ValueError("Tipo de questão inválido.")

    try:
        with usar_conexao(conexao) as conexao:
            return conexao.execute(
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
            ).lastrowid

    except sqlite3.IntegrityError as erro:
        if "FOREIGN KEY constraint failed" in str(erro):
            raise ValueError("O conteúdo informado não existe.")

        raise


def buscar_questao(questao_id, conexao=None):
    with usar_conexao(conexao) as conexao:
        return conexao.execute(
            "SELECT * FROM questoes WHERE id = ?",
            (questao_id,)
        ).fetchone()


def listar_questoes(
    materia_id=None,
    conteudo_id=None,
    dificuldade=None,
    com_gabarito=False,
    conexao=None
):
    """Lista as questões. Cada filtro informado restringe o resultado."""
    with usar_conexao(conexao) as conexao:
        return conexao.execute(
            """
            SELECT
                questoes.id,
                questoes.enunciado,
                questoes.dificuldade,
                questoes.tipo,
                conteudos.nome AS conteudo,
                materias.nome AS materia
            FROM questoes
            INNER JOIN conteudos
                ON questoes.conteudo_id = conteudos.id
            INNER JOIN materias
                ON conteudos.materia_id = materias.id
            WHERE (:materia IS NULL OR materias.id = :materia)
                AND (:conteudo IS NULL OR conteudos.id = :conteudo)
                AND (:dificuldade IS NULL OR questoes.dificuldade = :dificuldade)
                AND (
                    NOT :com_gabarito
                    OR EXISTS (
                        SELECT 1 FROM alternativas
                        WHERE questao_id = questoes.id AND correta = 1
                    )
                )
            ORDER BY questoes.id
            """,
            {
                "materia": materia_id,
                "conteudo": conteudo_id,
                "dificuldade": dificuldade,
                "com_gabarito": com_gabarito
            }
        ).fetchall()


def listar_questoes_por_conteudo(conteudo_id, conexao=None):
    with usar_conexao(conexao) as conexao:
        return conexao.execute(
            """
            SELECT id, enunciado, dificuldade, tipo
            FROM questoes
            WHERE conteudo_id = ?
            ORDER BY id
            """,
            (conteudo_id,)
        ).fetchall()


def questao_em_uso(questao_id, conexao=None):
    """Indica se a questão tem tentativa ou está em um quiz ou simulado."""
    with usar_conexao(conexao) as conexao:
        return bool(conexao.execute(
            """
            SELECT
                EXISTS (SELECT 1 FROM tentativas WHERE questao_id = :id)
                OR EXISTS (SELECT 1 FROM simulado_questoes WHERE questao_id = :id)
            """,
            {"id": questao_id}
        ).fetchone()[0])


def atualizar_questao(questao_id, enunciado, dificuldade, resolucao, conexao=None):
    enunciado = enunciado.strip()
    _validar(enunciado, dificuldade, None)

    with usar_conexao(conexao) as conexao:
        return conexao.execute(
            """
            UPDATE questoes
            SET enunciado = ?, dificuldade = ?, resolucao = ?
            WHERE id = ?
            """,
            (enunciado, dificuldade, resolucao, questao_id)
        ).rowcount > 0


def excluir_questao(questao_id, conexao=None):
    try:
        with usar_conexao(conexao) as conexao:
            return conexao.execute(
                "DELETE FROM questoes WHERE id = ?",
                (questao_id,)
            ).rowcount > 0

    except sqlite3.IntegrityError:
        raise ValueError(
            "A questão não pode ser excluída porque já tem tentativas "
            "ou faz parte de um quiz ou simulado."
        )
