"""Telas de matérias, conteúdos e questões (UC-01 a UC-03)."""

from database import conteudos, materias
from database.questoes import DIFICULDADES, TIPOS, listar_questoes
from interface.entrada import (
    Cancelado, aviso, confirmar, erro, escolher, ler_inteiro, ler_opcional, ler_texto,
    menu, mostrar, perguntar, resumir, sucesso, titulo
)
from services import questoes


def _pares(registros):
    return [(registro["id"], registro["nome"]) for registro in registros]


async def escolher_materia(vazio=None):
    registros = materias.listar_materias()

    if not registros:
        raise ValueError("Não há matérias. Cadastre uma em Matérias e conteúdos.")

    return await escolher("Matéria", _pares(registros), vazio)


async def escolher_conteudo(materia_id, vazio=None):
    registros = conteudos.listar_conteudos(materia_id)

    if not registros:
        raise ValueError(
            "A matéria não tem conteúdos. Cadastre um em Matérias e conteúdos."
        )

    return await escolher("Conteúdo", _pares(registros), vazio)


async def escolher_dificuldade(vazio=None):
    return await escolher("Dificuldade", list(DIFICULDADES.items()), vazio)


async def ler_filtros():
    """Lê os filtros opcionais de matéria, conteúdo e dificuldade."""
    filtros = {"materia_id": await escolher_materia("para todas")}

    if filtros["materia_id"] and conteudos.listar_conteudos(filtros["materia_id"]):
        filtros["conteudo_id"] = await escolher_conteudo(
            filtros["materia_id"], "para todos"
        )

    filtros["dificuldade"] = await escolher_dificuldade("para todas")

    return filtros


async def escolher_questao(com_gabarito=False):
    encontradas = listar_questoes(**(await ler_filtros()), com_gabarito=com_gabarito)

    if not encontradas:
        raise ValueError("Nenhuma questão encontrada com esses filtros.")

    return await escolher("Questão", [
        (
            questao["id"],
            f"{resumir(questao['enunciado'])} "
            f"[{questao['materia']} / {questao['conteudo']}, "
            f"{DIFICULDADES[questao['dificuldade']].lower()}]"
        )
        for questao in encontradas
    ])


# MATÉRIAS E CONTEÚDOS

async def listar_estrutura():
    registros = materias.listar_materias()

    if not registros:
        aviso("Não há matérias cadastradas.")

    for materia in registros:
        nomes = [c["nome"] for c in conteudos.listar_conteudos(materia["id"])]
        mostrar("\n".join([materia["nome"], *(f"  • {nome}" for nome in nomes)]))


async def cadastrar_materia():
    materias.cadastrar_materia(await ler_texto("Nome da matéria"))
    sucesso("Matéria cadastrada.")


async def cadastrar_conteudo():
    materia_id = await escolher_materia()
    conteudos.cadastrar_conteudo(materia_id, await ler_texto("Nome do conteúdo"))
    sucesso("Conteúdo cadastrado.")


# QUESTÕES

async def _ler_alternativas():
    textos = []

    while True:
        texto = await perguntar(
            f"Alternativa {chr(ord('A') + len(textos))}",
            dica="Uma por vez; vazio ou Esc para terminar"
        )

        if texto:
            textos.append(texto)

            if len(textos) == 26:
                return textos

        elif len(textos) >= 2:
            return textos

        elif not textos:
            aviso("São necessárias ao menos duas alternativas.")
            if not await confirmar("Continuar o cadastro?"):
                raise Cancelado

        else:
            erro("São necessárias ao menos duas alternativas.")


async def cadastrar_questao():
    conteudo_id = await escolher_conteudo(await escolher_materia())
    tipo = await escolher("Tipo", list(TIPOS.items()))
    dificuldade = await escolher_dificuldade()
    enunciado = await ler_texto("Enunciado")
    textos = await _ler_alternativas() if tipo == "multipla_escolha" else []

    while True:
        correta = await ler_texto("Alternativa correta" if textos else "Correta: V ou F")

        try:
            questoes.montar_alternativas(tipo, textos, correta)
            break
        except ValueError as problema:
            erro(str(problema))

    opcionais = {
        "resolucao": await ler_opcional("Resolução"),
        "fonte": await ler_opcional("Fonte"),
        "prova": await ler_opcional("Prova"),
        "ano": await ler_inteiro("Ano", opcional=True),
        "especificacao": await ler_opcional("Especificação")
    }

    if not await confirmar("Salvar a questão?"):
        aviso("Cadastro cancelado. Nada foi salvo.")
        return

    questoes.cadastrar(
        conteudo_id, enunciado, dificuldade, tipo, textos, correta, **opcionais
    )
    sucesso("Questão cadastrada.")


def mostrar_questao(questao, alternativas, com_gabarito=False):
    linhas = [questao["enunciado"], ""]

    for alternativa in alternativas:
        marca = "  ✓ correta" if com_gabarito and alternativa["correta"] else ""
        linhas.append(f"  {alternativa['letra']}) {alternativa['texto']}{marca}")

    mostrar("\n".join(linhas))


async def gerenciar_questao():
    questao_id = await escolher_questao()
    questao, alternativas = questoes.obter(questao_id)

    titulo("Questão")
    mostrar_questao(questao, alternativas, com_gabarito=True)
    detalhes = [f"Dificuldade: {DIFICULDADES[questao['dificuldade']]}"]

    for rotulo, campo in (
        ("Resolução", "resolucao"), ("Fonte", "fonte"), ("Prova", "prova"),
        ("Ano", "ano"), ("Especificação", "especificacao")
    ):
        if questao[campo]:
            detalhes.append(f"{rotulo}: {questao[campo]}")

    mostrar("\n".join(detalhes))

    acao = await escolher("Ação", [("editar", "Editar"), ("excluir", "Excluir")])

    if acao == "excluir":
        if await confirmar("Excluir esta questão definitivamente?"):
            questoes.excluir(questao_id)
            sucesso("Questão excluída.")
        return

    mostrar("Deixe vazio para manter o valor atual.")
    questoes.editar(
        questao_id,
        await ler_opcional("Enunciado") or questao["enunciado"],
        await escolher_dificuldade("para manter") or questao["dificuldade"],
        await ler_opcional("Resolução") or questao["resolucao"]
    )
    sucesso("Questão atualizada.")


async def tela_estrutura():
    await menu("Matérias e conteúdos", [
        ("Ver matérias e conteúdos", listar_estrutura),
        ("Cadastrar matéria", cadastrar_materia),
        ("Cadastrar conteúdo", cadastrar_conteudo)
    ])


async def tela_questoes():
    await menu("Questões", [
        ("Cadastrar questão", cadastrar_questao),
        ("Consultar, editar ou excluir", gerenciar_questao)
    ])
