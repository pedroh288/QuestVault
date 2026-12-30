"""Criação e realização de quizzes e simulados (UC-08 a UC-11)."""

import random

from database import simulados as banco
from database.connection import usar_conexao
from database.questoes import listar_questoes
from database.tentativas import registrar_tentativa, resumir
from services import resolucao


def selecionar(quantidade, materia_id=None, conteudo_id=None, dificuldade=None):
    """Sorteia questões com gabarito, sem repetição. Pode devolver menos."""
    if quantidade < 1:
        raise ValueError("A quantidade deve ser de ao menos uma questão.")

    encontradas = listar_questoes(
        materia_id, conteudo_id, dificuldade, com_gabarito=True
    )

    return random.sample(encontradas, min(quantidade, len(encontradas)))


def criar(nome, modo, questoes_ids):
    return banco.cadastrar_simulado(nome, modo, questoes_ids)


def _obter_aberto(simulado_id, conexao=None):
    simulado = banco.buscar_simulado(simulado_id, conexao)

    if simulado is None:
        raise ValueError("Quiz ou simulado não encontrado.")

    if simulado["finalizado_em"]:
        raise ValueError("Já foi finalizado e não recebe novas respostas.")

    return simulado


def pendentes(simulado_id):
    """Questões ainda sem resposta, em ordem."""
    return [
        item for item in banco.listar_questoes_do_simulado(simulado_id)
        if item["tentativa_id"] is None
    ]


def responder(simulado_id, item, resposta):
    """Registra a resposta. Só o quiz devolve a correção na hora (RN-017)."""
    simulado = _obter_aberto(simulado_id)
    correcao = resolucao.responder(item["questao_id"], resposta, item["id"])

    return correcao if simulado["modo"] == "treino" else None


def finalizar(simulado_id):
    """Finaliza e registra em branco o que faltar no simulado (RN-011)."""
    with usar_conexao() as conexao:
        simulado = _obter_aberto(simulado_id, conexao)
        itens = banco.listar_questoes_do_simulado(simulado_id, conexao)
        em_branco = [item for item in itens if item["tentativa_id"] is None]

        if em_branco and simulado["modo"] == "treino":
            raise ValueError("O quiz só termina depois da última questão.")

        for item in em_branco:
            registrar_tentativa(
                item["questao_id"],
                None,
                False,
                simulado_questao_id=item["id"],
                conexao=conexao
            )

        banco.marcar_finalizado(simulado_id, conexao)


def resultado(simulado_id):
    simulado = banco.buscar_simulado(simulado_id)

    if simulado is None:
        raise ValueError("Quiz ou simulado não encontrado.")

    if not simulado["finalizado_em"]:
        raise ValueError("O resultado só aparece depois da finalização.")

    itens = banco.listar_questoes_do_simulado(simulado_id)
    resumo = resumir(len(itens), sum(item["acertou"] for item in itens))
    resumo["em_branco"] = sum(item["resposta"] is None for item in itens)
    resumo["itens"] = itens

    return resumo
