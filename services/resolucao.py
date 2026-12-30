"""Correção, registro de tentativas e classificação de erros (UC-04 a UC-06)."""

from database.connection import usar_conexao
from database.tentativa_erros import registrar_erros
from database.tentativas import atualizar_observacao, registrar_tentativa
from services import questoes


def responder(questao_id, resposta, simulado_questao_id=None):
    """Corrige a resposta e registra uma nova tentativa."""
    questao, alternativas = questoes.obter(questao_id)
    resposta = resposta.strip().upper()
    gabarito = next((a for a in alternativas if a["correta"]), None)

    if gabarito is None:
        raise ValueError("A questão não tem gabarito e não pode ser corrigida.")

    if resposta not in [a["letra"] for a in alternativas]:
        raise ValueError("Escolha uma das alternativas apresentadas.")

    acertou = resposta == gabarito["letra"]

    tentativa_id = registrar_tentativa(
        questao_id, resposta, acertou, simulado_questao_id=simulado_questao_id
    )

    return {
        "tentativa_id": tentativa_id,
        "acertou": acertou,
        "gabarito": gabarito,
        "resolucao": questao["resolucao"]
    }


def classificar(tentativa_id, categorias, observacao=None):
    if not categorias:
        raise ValueError("Escolha ao menos um tipo de erro.")

    with usar_conexao() as conexao:
        registrar_erros(tentativa_id, categorias, conexao=conexao)

        if observacao:
            atualizar_observacao(tentativa_id, observacao, conexao=conexao)
