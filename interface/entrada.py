"""Leitura e exibição, comuns a todas as telas."""

from interface.janela import janela_atual


class Cancelado(Exception):
    """O usuário deixou o campo vazio para voltar."""


def mostrar(texto):
    janela_atual.get().mostrar(texto, "texto")


def titulo(texto):
    janela_atual.get().mostrar(texto, "titulo")


def sucesso(texto):
    janela_atual.get().mostrar(texto, "texto sucesso")


def aviso(texto):
    janela_atual.get().mostrar(texto, "texto aviso")


def negativo(texto):
    """Resultado desfavorável, que deve continuar visível na conversa."""
    janela_atual.get().mostrar(texto, "texto erro")


def erro(texto):
    """Problema a corrigir, em uma notificação temporária."""
    janela_atual.get().notify(texto, title="Erro", severity="error", markup=False)


def resumir(texto, tamanho=60):
    texto = " ".join(texto.split())
    return texto if len(texto) <= tamanho else texto[:tamanho - 1] + "…"


async def perguntar(rotulo, opcoes=(), dica=""):
    return await janela_atual.get().perguntar(rotulo, opcoes, dica)


async def ler_opcional(rotulo):
    return await perguntar(rotulo, dica="Opcional: vazio ou Esc para pular") or None


async def ler_texto(rotulo):
    texto = await perguntar(rotulo, dica="Vazio ou Esc para voltar")

    if not texto:
        raise Cancelado

    return texto


async def ler_inteiro(rotulo, opcional=False):
    while True:
        texto = await (ler_opcional(rotulo) if opcional else ler_texto(rotulo))

        if texto is None:
            return None

        try:
            return int(texto)
        except ValueError:
            erro("Digite um número inteiro.")


async def confirmar(pergunta):
    while True:
        resposta = (await perguntar(
            pergunta, [("s", "Sim"), ("n", "Não")], "s ou n, ou ↑ ↓ e Enter"
        )).lower()

        if resposta in ("s", "sim"):
            return True

        if resposta in ("n", "não", "nao"):
            return False

        erro("Responda com s ou n.")


async def escolher(rotulo, opcoes, vazio=None):
    """Mostra as opções numeradas e devolve o valor da escolhida.

    `opcoes` é uma lista de (valor, texto). Se `vazio` for informado, ele
    explica o que acontece ao não escolher, e o retorno é None. Sem ele,
    deixar vazio volta para a tela anterior.
    """
    numeradas = [
        (str(numero), f"{numero}. {texto}")
        for numero, (_, texto) in enumerate(opcoes, start=1)
    ]
    dica = f"Número, ou ↑ ↓ e Enter; vazio ou Esc {vazio or 'para voltar'}"

    while True:
        escolha = await perguntar(rotulo, numeradas, dica)

        if not escolha:
            if vazio:
                return None
            raise Cancelado

        if escolha.isdecimal() and 1 <= int(escolha) <= len(opcoes):
            return opcoes[int(escolha) - 1][0]

        erro(f"Digite um número de 1 a {len(opcoes)}.")


async def menu(nome, opcoes, saida="voltar"):
    """Repete um menu até o usuário sair. Cada opção é (texto, função assíncrona)."""
    while True:
        janela_atual.get().sub_title = nome

        try:
            acao = await escolher(
                nome,
                [(funcao, texto) for texto, funcao in opcoes],
                vazio=f"para {saida}"
            )

            if acao is None:
                return

            await acao()

        except Cancelado:
            aviso("Voltando.")

        except ValueError as problema:
            erro(str(problema))
