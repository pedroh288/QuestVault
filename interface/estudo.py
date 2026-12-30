"""Telas de resolução, quizzes, simulados e histórico (UC-04 a UC-12)."""

from database.simulados import MODOS, listar_simulados
from database.tentativa_erros import CATEGORIAS_ERRO
from database.tentativas import calcular_desempenho, listar_todas_tentativas
from interface.acervo import escolher_questao, ler_filtros, mostrar_questao
from interface.entrada import (
    Cancelado, aviso, confirmar, erro, escolher, ler_inteiro, ler_opcional,
    ler_texto, menu, resumir, sucesso, titulo
)
from services import questoes, resolucao, simulados


NOMES_ERRO = dict(zip(CATEGORIAS_ERRO, (
    "Conceito", "Fórmula", "Cálculo", "Interpretação", "Atenção",
    "Estratégia", "Chute"
)))


def _perguntar(questao_id, enviar):
    """Mostra a questão e insiste até receber uma resposta válida."""
    mostrar_questao(*questoes.obter(questao_id))

    while True:
        resposta = ler_texto("\nSua resposta")

        try:
            return enviar(resposta)
        except ValueError as problema:
            erro(str(problema))


def _mostrar_correcao(correcao):
    gabarito = correcao["gabarito"]

    if correcao["acertou"]:
        sucesso("\nResposta correta!")
    else:
        erro("\nResposta incorreta.")
        print(f"Correta: {gabarito['letra']}) {gabarito['texto']}")

    if correcao["resolucao"]:
        print(f"Resolução: {correcao['resolucao']}")

    if not correcao["acertou"]:
        classificar(correcao["tentativa_id"])


def classificar(tentativa_id):
    """Pergunta os tipos de erro. Deixar vazio adia a classificação."""
    print("\nPor que errou?")

    for numero, nome in enumerate(NOMES_ERRO.values(), start=1):
        print(f"  {numero}. {nome}")

    while True:
        texto = input(
            "Tipos, separados por espaço (vazio para classificar depois): "
        ).replace(",", " ").split()

        if not texto:
            return

        if all(t.isdecimal() and 1 <= int(t) <= len(CATEGORIAS_ERRO) for t in texto):
            break

        erro(f"Use números de 1 a {len(CATEGORIAS_ERRO)}.")

    categorias = {CATEGORIAS_ERRO[int(numero) - 1] for numero in texto}
    resolucao.classificar(tentativa_id, categorias, ler_opcional("Observação"))
    sucesso("Erro classificado.")


def resolver_questao():
    questao_id = escolher_questao(com_gabarito=True)
    _mostrar_correcao(_perguntar(
        questao_id, lambda resposta: resolucao.responder(questao_id, resposta)
    ))


# QUIZZES E SIMULADOS

def _selecionar():
    filtros = ler_filtros()
    quantidade = ler_inteiro("Quantidade de questões")
    selecionadas = simulados.selecionar(quantidade, **filtros)

    if not selecionadas:
        raise ValueError("Nenhuma questão encontrada. Reveja os filtros.")

    if len(selecionadas) < quantidade:
        aviso(f"Só há {len(selecionadas)} questão(ões) com esses filtros.")

    return selecionadas


def novo_quiz():
    ids = [questao["id"] for questao in _selecionar()]
    realizar(simulados.criar("Quiz", "treino", ids), "treino")


def novo_simulado():
    nome = ler_texto("Nome do simulado")
    selecionadas = _selecionar()

    print()
    for ordem, questao in enumerate(selecionadas, start=1):
        print(f"  {ordem}. {resumir(questao['enunciado'])}")

    if not confirmar("Criar o simulado com essas questões?"):
        aviso("Nada foi salvo.")
        return

    simulado_id = simulados.criar(
        nome, "simulado", [questao["id"] for questao in selecionadas]
    )
    sucesso("Simulado criado.")

    if confirmar("Começar agora?"):
        realizar(simulado_id, "simulado")


def realizar(simulado_id, modo):
    pendentes = simulados.pendentes(simulado_id)

    try:
        for restantes, item in enumerate(pendentes):
            titulo(f"Questão {item['ordem']} — faltam {len(pendentes) - restantes}")
            correcao = _perguntar(
                item["questao_id"],
                lambda resposta: simulados.responder(simulado_id, item, resposta)
            )

            if correcao:
                _mostrar_correcao(correcao)
            else:
                print("Resposta registrada.")

    except Cancelado:
        if modo == "treino":
            aviso("Quiz interrompido. Continue depois em Quizzes e simulados.")
            return

    if modo == "simulado":
        faltam = len(simulados.pendentes(simulado_id))

        if faltam:
            aviso(f"{faltam} sem resposta. Ao finalizar, contam como erro.")

        if not confirmar("Finalizar o simulado?"):
            aviso("O simulado continua aberto.")
            return

    simulados.finalizar(simulado_id)
    mostrar_resultado(simulado_id, modo)


def mostrar_resultado(simulado_id, modo):
    resultado = simulados.resultado(simulado_id)
    titulo("Resultado")
    _mostrar_resumo(resultado)

    if resultado["em_branco"]:
        print(f"Em branco: {resultado['em_branco']}")

    if modo == "treino":
        return

    for item in resultado["itens"]:
        questao, alternativas = questoes.obter(item["questao_id"])
        titulo(f"Questão {item['ordem']}: {'certa' if item['acertou'] else 'errada'}")
        mostrar_questao(questao, alternativas, com_gabarito=True)
        print(f"\nSua resposta: {item['resposta'] or 'em branco'}")

        if questao["resolucao"]:
            print(f"Resolução: {questao['resolucao']}")

    if resultado["erros"]:
        print("\nPara classificar os erros, use Histórico e desempenho.")


def abrir_existente():
    registros = listar_simulados()

    if not registros:
        raise ValueError("Ainda não há quizzes nem simulados.")

    escolhido = escolher("Abrir", [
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
        mostrar_resultado(escolhido["id"], escolhido["modo"])
    else:
        realizar(escolhido["id"], escolhido["modo"])


# HISTÓRICO E DESEMPENHO

def _mostrar_resumo(resumo):
    print(f"\nTotal: {resumo['total']}")
    print(f"Acertos: {resumo['acertos']}")
    print(f"Erros: {resumo['erros']}")
    print(f"Aproveitamento: {resumo['aproveitamento']}%".replace(".", ","))


def ver_desempenho():
    desempenho = calcular_desempenho()

    if not desempenho["total"]:
        aviso("Ainda não há tentativas.")

    _mostrar_resumo(desempenho)


def _nomes_dos_erros(tentativa):
    erros = (tentativa["erros"] or "").split(",")
    return ", ".join(NOMES_ERRO[e].lower() for e in erros if e)


def _ver_historico(questao_id=None):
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

    tentativa = escolher("Ver tentativa", [(t, descrever(t)) for t in tentativas])

    mostrar_questao(*questoes.obter(tentativa["questao_id"]), com_gabarito=True)
    print(f"\n{descrever(tentativa)}")

    if tentativa["observacao"]:
        print(f"Observação: {tentativa['observacao']}")

    if not tentativa["acertou"] and not tentativa["erros"]:
        classificar(tentativa["id"])


def tela_simulados():
    menu("Quizzes e simulados", [
        ("Novo quiz (correção a cada questão)", novo_quiz),
        ("Novo simulado (correção no final)", novo_simulado),
        ("Continuar ou ver resultado", abrir_existente)
    ])


def tela_historico():
    menu("Histórico e desempenho", [
        ("Todas as tentativas", _ver_historico),
        ("Tentativas de uma questão", lambda: _ver_historico(escolher_questao())),
        ("Desempenho geral", ver_desempenho)
    ])
