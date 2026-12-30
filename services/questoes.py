"""Cadastro e manutenção de questões (UC-02 e UC-03)."""

from string import ascii_uppercase

from database import alternativas as banco_alternativas
from database import questoes as banco_questoes
from database.connection import usar_conexao


def montar_alternativas(tipo, textos, correta):
    """Devolve as alternativas como (letra, texto, correta) (RN-007).

    Em verdadeiro ou falso, `textos` é ignorado e `correta` é "V" ou "F".
    """
    if tipo == "verdadeiro_falso":
        opcoes = [("V", "Verdadeiro"), ("F", "Falso")]
    else:
        if len(textos) < 2:
            raise ValueError("A questão precisa de ao menos duas alternativas.")

        if len(textos) > len(ascii_uppercase):
            raise ValueError("A questão tem alternativas demais.")

        opcoes = list(zip(ascii_uppercase, textos))

    correta = correta.strip().upper()

    if correta not in [letra for letra, _ in opcoes]:
        raise ValueError("A alternativa correta não está entre as opções.")

    return [(letra, texto, letra == correta) for letra, texto in opcoes]


def cadastrar(conteudo_id, enunciado, dificuldade, tipo, textos, correta, **opcionais):
    """Grava questão e alternativas juntas: ou tudo, ou nada (RN-009)."""
    alternativas = montar_alternativas(tipo, textos, correta)

    with usar_conexao() as conexao:
        questao_id = banco_questoes.cadastrar_questao(
            conteudo_id, enunciado, dificuldade, tipo, **opcionais, conexao=conexao
        )

        for letra, texto, eh_correta in alternativas:
            banco_alternativas.cadastrar_alternativa(
                questao_id, letra, texto, eh_correta, conexao=conexao
            )

    return questao_id


def obter(questao_id):
    """Devolve a questão e suas alternativas."""
    questao = banco_questoes.buscar_questao(questao_id)

    if questao is None:
        raise ValueError("Questão não encontrada.")

    return questao, banco_alternativas.listar_alternativas(questao_id)


def editar(questao_id, enunciado, dificuldade, resolucao):
    # Editar uma questão com histórico depende da DP-08.
    if banco_questoes.questao_em_uso(questao_id):
        raise ValueError(
            "A questão já tem tentativas ou faz parte de um quiz ou simulado "
            "e não pode ser editada."
        )

    if not banco_questoes.atualizar_questao(
        questao_id, enunciado, dificuldade, resolucao
    ):
        raise ValueError("Questão não encontrada.")


def excluir(questao_id):
    if not banco_questoes.excluir_questao(questao_id):
        raise ValueError("Questão não encontrada.")
