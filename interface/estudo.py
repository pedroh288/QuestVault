"""Telas de resolução, quizzes, simulados e histórico (UC-04 a UC-12)."""

from database.simulados import MODOS, listar_simulados
from database.tentativa_erros import CATEGORIAS_ERRO
from database.tentativas import calcular_desempenho, listar_todas_tentativas
from interface.acervo import escolher_questao, ler_filtros, mostrar_questao
from interface.entrada import (
    Cancelado, aviso, confirmar, erro, escolher, ler_inteiro, ler_opcional,
    ler_texto, menu, mostrar, negativo, perguntar, resumir, sucesso, titulo
)
from services import questoes, resolucao, simulados


NOMES_ERRO = dict(zip(CATEGORIAS_ERRO, (
    "Conceito", "Fórmula", "Cálculo", "Interpretação", "Atenção",
    "Estratégia", "Chute"
)))


async def _perguntar(questao_id, enviar):
    """Mostra a questão e insiste até receber uma resposta válida."""
    questao, alternativas = questoes.obter(questao_id)
    mostrar(questao["enunciado"])
    opcoes = [(a["letra"], f"{a['letra']}) {a['texto']}") for a in alternativas]

    while True:
        resposta = await perguntar(
            "Sua resposta", opcoes, "Letra, ou ↑ ↓ e Enter; vazio ou Esc para voltar"
        )

        if not resposta:
            raise Cancelado

        try:
            return enviar(resposta)
        except ValueError as problema:
            erro(str(problema))


async def _mostrar_correcao(correcao):
    gabarito = correcao["gabarito"]

    if correcao["acertou"]:
        sucesso("✓ Resposta correta!")
    else:
        negativo("✗ Resposta incorreta.")
        mostrar(f"Correta: {gabarito['letra']}) {gabarito['texto']}")

    if correcao["resolucao"]:
        mostrar(f"Resolução: {correcao['resolucao']}")

    if not correcao["acertou"]:
        await classificar(correcao["tentativa_id"])


async def classificar(tentativa_id):
    """Pergunta os tipos de erro. Deixar vazio adia a classificação."""
    opcoes = [
        (str(numero), f"{numero}. {nome}")
        for numero, nome in enumerate(NOMES_ERRO.values(), start=1)
    ]

    while True:
        texto = (await perguntar(
            "Por que errou?", opcoes,
            "Um ou mais números, separados por espaço; vazio ou Esc para depois"
        )).replace(",", " ").split()

        if not texto:
            return

        if all(t.isdecimal() and 1 <= int(t) <= len(CATEGORIAS_ERRO) for t in texto):
            break

        erro(f"Use números de 1 a {len(CATEGORIAS_ERRO)}.")

    categorias = {CATEGORIAS_ERRO[int(numero) - 1] for numero in texto}
    resolucao.classificar(tentativa_id, categorias, await ler_opcional("Observação"))
    sucesso("Erro classificado.")


async def resolver_questao():
    questao_id = await escolher_questao(com_gabarito=True)
    await _mostrar_correcao(await _perguntar(
        questao_id, lambda resposta: resolucao.responder(questao_id, resposta)
    ))


# QUIZZES E SIMULADOS

async def _selecionar():
    filtros = await ler_filtros()
    quantidade = await ler_inteiro("Quantidade de questões")
    selecionadas = simulados.selecionar(quantidade, **filtros)

    if not selecionadas:
        raise ValueError("Nenhuma questão encontrada. Reveja os filtros.")

    if len(selecionadas) < quantidade:
        aviso(f"Só há {len(selecionadas)} questão(ões) com esses filtros.")

    return selecionadas


async def novo_quiz():
    ids = [questao["id"] for questao in await _selecionar()]
    await realizar(simulados.criar("Quiz", "treino", ids), "treino")


async def novo_simulado():
    nome = await ler_texto("Nome do simulado")
    selecionadas = await _selecionar()

    mostrar("\n".join(
        f"{ordem}. {resumir(questao['enunciado'])}"
        for ordem, questao in enumerate(selecionadas, start=1)
    ))

    if not await confirmar("Criar o simulado com essas questões?"):
        aviso("Nada foi salvo.")
        return

    simulado_id = simulados.criar(
        nome, "simulado", [questao["id"] for questao in selecionadas]
    )
    sucesso("Simulado criado.")

    if await confirmar("Começar agora?"):
        await realizar(simulado_id, "simulado")


async def realizar(simulado_id, modo):
    pendentes = simulados.pendentes(simulado_id)

    try:
        for restantes, item in enumerate(pendentes):
            titulo(f"Questão {item['ordem']} — faltam {len(pendentes) - restantes}")
            correcao = await _perguntar(
                item["questao_id"],
                lambda resposta: simulados.responder(simulado_id, item, resposta)
            )

            if correcao:
                await _mostrar_correcao(correcao)
            else:
                mostrar("Resposta registrada.")

    except Cancelado:
        if modo == "treino":
            aviso("Quiz interrompido. Continue depois em Quizzes e simulados.")
            return

    if modo == "simulado":
        faltam = len(simulados.pendentes(simulado_id))

        if faltam:
            aviso(f"{faltam} sem resposta. Ao finalizar, contam como erro.")

        if not await confirmar("Finalizar o simulado?"):
            aviso("O simulado continua aberto.")
            return

    simulados.finalizar(simulado_id)
    await mostrar_resultado(simulado_id, modo)


async def mostrar_resultado(simulado_id, modo):
    resultado = simulados.resultado(simulado_id)
    titulo("Resultado")
    _mostrar_resumo(resultado)

    if modo == "treino":
        return

    for item in resultado["itens"]:
        questao, alternativas = questoes.obter(item["questao_id"])
        titulo(f"Questão {item['ordem']}: {'certa' if item['acertou'] else 'errada'}")
        mostrar_questao(questao, alternativas, com_gabarito=True)
        mostrar(f"Sua resposta: {item['resposta'] or 'em branco'}")

        if questao["resolucao"]:
            mostrar(f"Resolução: {questao['resolucao']}")

    if resultado["erros"]:
        mostrar("Para classificar os erros, use Histórico e desempenho.")


async def abrir_existente():
    registros = listar_simulados()

    if not registros:
        raise ValueError("Ainda não há quizzes nem simulados.")

    escolhido = await escolher("Abrir", [
        (
            registro,
            f"{MODOS[registro['modo']]}: {registro['nome']}, {registro['criado_em']}, "
            + (
                "finalizado" if registro["finalizado_em"]
                else f"{registro['respondidas']} de {registro['questoes']} respondidas"
            )
        )
        for registro in registros
    ])

    if escolhido["finalizado_em"]:
        await mostrar_resultado(escolhido["id"], escolhido["modo"])
    else:
        await realizar(escolhido["id"], escolhido["modo"])


# HISTÓRICO E DESEMPENHO

def _mostrar_resumo(resumo):
    linhas = [
        f"Total: {resumo['total']}",
        f"Acertos: {resumo['acertos']}",
        f"Erros: {resumo['erros']}"
    ]

    if resumo.get("em_branco"):
        linhas.append(f"Em branco: {resumo['em_branco']}")

    linhas.append(f"Aproveitamento: {resumo['aproveitamento']}%".replace(".", ","))
    mostrar("\n".join(linhas))


async def ver_desempenho():
    desempenho = calcular_desempenho()

    if not desempenho["total"]:
        aviso("Ainda não há tentativas.")

    _mostrar_resumo(desempenho)


def _nomes_dos_erros(tentativa):
    erros = (tentativa["erros"] or "").split(",")
    return ", ".join(NOMES_ERRO[e].lower() for e in erros if e)


async def _ver_historico(questao_id=None):
    tentativas = listar_todas_tentativas(questao_id)

    if not tentativas:
        raise ValueError("Não há tentativas.")

    def descrever(tentativa):
        situacao = "certa" if tentativa["acertou"] else "errada"

        if not tentativa["acertou"]:
            situacao += f" ({_nomes_dos_erros(tentativa) or 'sem classificação'})"

        return (
            f"{tentativa['respondida_em']} | {resumir(tentativa['enunciado'], 40)}"
            f" | {tentativa['resposta'] or 'em branco'} | {situacao}"
        )

    tentativa = await escolher("Ver tentativa", [(t, descrever(t)) for t in tentativas])

    mostrar_questao(*questoes.obter(tentativa["questao_id"]), com_gabarito=True)
    mostrar(descrever(tentativa))

    if tentativa["observacao"]:
        mostrar(f"Observação: {tentativa['observacao']}")

    if not tentativa["acertou"] and not tentativa["erros"]:
        await classificar(tentativa["id"])


async def _historico_de_uma_questao():
    await _ver_historico(await escolher_questao())


async def tela_simulados():
    await menu("Quizzes e simulados", [
        ("Novo quiz (correção a cada questão)", novo_quiz),
        ("Novo simulado (correção no final)", novo_simulado),
        ("Continuar ou ver resultado", abrir_existente)
    ])


async def tela_historico():
    await menu("Histórico e desempenho", [
        ("Todas as tentativas", _ver_historico),
        ("Tentativas de uma questão", _historico_de_uma_questao),
        ("Desempenho geral", ver_desempenho)
    ])
