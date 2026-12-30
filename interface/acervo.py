"""Telas de matérias, conteúdos e questões (UC-01 a UC-03)."""

from database import conteudos, materias
from database.questoes import DIFICULDADES, TIPOS, listar_questoes
from interface.entrada import (
    Cancelado, aviso, confirmar, erro, escolher, ler_inteiro, ler_opcional, ler_texto,
    menu, resumir, sucesso, titulo
)
from services import questoes


def _pares(registros):
    return [(registro["id"], registro["nome"]) for registro in registros]


def escolher_materia(vazio=None):
    registros = materias.listar_materias()

    if not registros:
        raise ValueError("Não há matérias. Cadastre uma em Matérias e conteúdos.")

    return escolher("Matéria", _pares(registros), vazio)


def escolher_conteudo(materia_id, vazio=None):
    registros = conteudos.listar_conteudos(materia_id)

    if not registros:
        raise ValueError(
            "A matéria não tem conteúdos. Cadastre um em Matérias e conteúdos."
        )

    return escolher("Conteúdo", _pares(registros), vazio)


def escolher_dificuldade(vazio=None):
    return escolher("Dificuldade", list(DIFICULDADES.items()), vazio)


def ler_filtros():
    """Lê os filtros opcionais de matéria, conteúdo e dificuldade."""
    filtros = {"materia_id": escolher_materia("para todas")}

    if filtros["materia_id"] and conteudos.listar_conteudos(filtros["materia_id"]):
        filtros["conteudo_id"] = escolher_conteudo(
            filtros["materia_id"], "para todos"
        )

    filtros["dificuldade"] = escolher_dificuldade("para todas")

    return filtros


def escolher_questao(com_gabarito=False):
    encontradas = listar_questoes(**ler_filtros(), com_gabarito=com_gabarito)

    if not encontradas:
        raise ValueError("Nenhuma questão encontrada com esses filtros.")

    return escolher("Questão", [
        (
            questao["id"],
            f"{resumir(questao['enunciado'])} "
            f"[{questao['materia']} / {questao['conteudo']}, "
            f"{DIFICULDADES[questao['dificuldade']].lower()}]"
        )
        for questao in encontradas
    ])


# MATÉRIAS E CONTEÚDOS

def listar_estrutura():
    registros = materias.listar_materias()

    if not registros:
        aviso("Não há matérias cadastradas.")

    for materia in registros:
        print(f"\n{materia['nome']}")

        for conteudo in conteudos.listar_conteudos(materia["id"]):
            print(f"  - {conteudo['nome']}")


def cadastrar_materia():
    materias.cadastrar_materia(ler_texto("Nome da matéria"))
    sucesso("Matéria cadastrada.")


def cadastrar_conteudo():
    materia_id = escolher_materia()
    conteudos.cadastrar_conteudo(materia_id, ler_texto("Nome do conteúdo"))
    sucesso("Conteúdo cadastrado.")


# QUESTÕES

def _ler_alternativas():
    print("\nDigite uma alternativa por vez. Deixe vazio para terminar.")
    textos = []

    while True:
        texto = input(f"  {chr(ord('A') + len(textos))}) ").strip()

        if texto:
            textos.append(texto)

            if len(textos) == 26:
                return textos

        elif len(textos) >= 2:
            return textos

        elif not textos:
            aviso("São necessárias ao menos duas alternativas.")
            if not confirmar("Continuar o cadastro?"):
                raise Cancelado

        else:
            erro("São necessárias ao menos duas alternativas.")


def cadastrar_questao():
    conteudo_id = escolher_conteudo(escolher_materia())
    tipo = escolher("Tipo", list(TIPOS.items()))
    dificuldade = escolher_dificuldade()
    enunciado = ler_texto("Enunciado")
    textos = _ler_alternativas() if tipo == "multipla_escolha" else []

    while True:
        correta = ler_texto("Alternativa correta" if textos else "Correta: V ou F")

        try:
            questoes.montar_alternativas(tipo, textos, correta)
            break
        except ValueError as problema:
            erro(str(problema))

    opcionais = {
        "resolucao": ler_opcional("Resolução"),
        "fonte": ler_opcional("Fonte"),
        "prova": ler_opcional("Prova"),
        "ano": ler_inteiro("Ano", opcional=True),
        "especificacao": ler_opcional("Especificação")
    }

    if not confirmar("Salvar a questão?"):
        aviso("Cadastro cancelado. Nada foi salvo.")
        return

    questoes.cadastrar(
        conteudo_id, enunciado, dificuldade, tipo, textos, correta, **opcionais
    )
    sucesso("Questão cadastrada.")


def mostrar_questao(questao, alternativas, com_gabarito=False):
    print(f"\n{questao['enunciado']}\n")

    for alternativa in alternativas:
        marca = "  <- correta" if com_gabarito and alternativa["correta"] else ""
        print(f"  {alternativa['letra']}) {alternativa['texto']}{marca}")


def gerenciar_questao():
    questao_id = escolher_questao()
    questao, alternativas = questoes.obter(questao_id)

    titulo("Questão")
    mostrar_questao(questao, alternativas, com_gabarito=True)
    print(f"\nDificuldade: {DIFICULDADES[questao['dificuldade']]}")

    for rotulo, campo in (
        ("Resolução", "resolucao"), ("Fonte", "fonte"), ("Prova", "prova"),
        ("Ano", "ano"), ("Especificação", "especificacao")
    ):
        if questao[campo]:
            print(f"{rotulo}: {questao[campo]}")

    acao = escolher("Ação", [("editar", "Editar"), ("excluir", "Excluir")])

    if acao == "excluir":
        if confirmar("Excluir esta questão definitivamente?"):
            questoes.excluir(questao_id)
            sucesso("Questão excluída.")
        return

    print("\nDeixe vazio para manter o valor atual.")
    questoes.editar(
        questao_id,
        ler_opcional("Enunciado") or questao["enunciado"],
        escolher_dificuldade("para manter") or questao["dificuldade"],
        ler_opcional("Resolução") or questao["resolucao"]
    )
    sucesso("Questão atualizada.")


def tela_estrutura():
    menu("Matérias e conteúdos", [
        ("Ver matérias e conteúdos", listar_estrutura),
        ("Cadastrar matéria", cadastrar_materia),
        ("Cadastrar conteúdo", cadastrar_conteudo)
    ])


def tela_questoes():
    menu("Questões", [
        ("Cadastrar questão", cadastrar_questao),
        ("Consultar, editar ou excluir", gerenciar_questao)
    ])
