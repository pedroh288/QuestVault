"""Leitura e exibição no terminal, comuns a todas as telas."""

import os
import sys

from utils import colors


class Cancelado(Exception):
    """O usuário deixou o campo vazio para voltar."""


def pintar(texto, cor):
    if not sys.stdout.isatty() or os.environ.get("NO_COLOR"):
        return texto

    return f"{cor}{texto}{colors.cor_reset}"


def titulo(texto):
    print("\n" + pintar(f"== {texto} ==", colors.cor_ciano_negrito))


def sucesso(texto):
    print(pintar(texto, colors.cor_verde))


def aviso(texto):
    print(pintar(texto, colors.cor_amarelo))


def erro(texto):
    print(pintar(texto, colors.cor_vermelho))


def resumir(texto, tamanho=60):
    texto = " ".join(texto.split())
    return texto if len(texto) <= tamanho else texto[:tamanho - 1] + "…"


def ler_opcional(rotulo):
    return input(f"{rotulo} (opcional): ").strip() or None


def ler_texto(rotulo):
    texto = input(f"{rotulo} (vazio para voltar): ").strip()

    if not texto:
        raise Cancelado

    return texto


def ler_inteiro(rotulo, opcional=False):
    while True:
        texto = ler_opcional(rotulo) if opcional else ler_texto(rotulo)

        if texto is None:
            return None

        try:
            return int(texto)
        except ValueError:
            erro("Digite um número inteiro.")


def confirmar(pergunta):
    while True:
        resposta = input(f"{pergunta} (s/n): ").strip().lower()

        if resposta in ("s", "sim"):
            return True

        if resposta in ("n", "não", "nao"):
            return False

        erro("Responda com s ou n.")


def escolher(rotulo, opcoes, vazio=None):
    """Mostra as opções numeradas e devolve o valor da escolhida.

    `opcoes` é uma lista de (valor, texto). Se `vazio` for informado, ele
    explica o que acontece ao não escolher, e o retorno é None. Sem ele,
    deixar vazio volta para a tela anterior.
    """
    print()

    for numero, (_, texto) in enumerate(opcoes, start=1):
        print(f"  {numero}. {texto}")

    while True:
        escolha = input(f"{rotulo} (vazio {vazio or 'para voltar'}): ").strip()

        if not escolha:
            if vazio:
                return None
            raise Cancelado

        if escolha.isdecimal() and 1 <= int(escolha) <= len(opcoes):
            return opcoes[int(escolha) - 1][0]

        erro(f"Digite um número de 1 a {len(opcoes)}.")


def menu(nome, opcoes, saida="voltar"):
    """Repete um menu até o usuário sair. Cada opção é (texto, função)."""
    while True:
        titulo(nome)

        try:
            acao = escolher(
                "Opção",
                [(funcao, texto) for texto, funcao in opcoes],
                vazio=f"para {saida}"
            )

            if acao is None:
                return

            acao()

        except Cancelado:
            aviso("Voltando.")

        except ValueError as problema:
            erro(str(problema))
