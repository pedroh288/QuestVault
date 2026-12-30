"""Comandos iniciados por barra, aceitos em qualquer pergunta."""

import unicodedata

from database.conteudos import listar_todos_conteudos
from database.materias import listar_materias
from database.questoes import listar_questoes
from database.simulados import listar_simulados
from database.tentativas import calcular_desempenho


SINONIMOS = {"/help": "/ajuda", "/version": "/versao"}


def _normalizar(texto):
    """Minúsculas e sem acentos: /Versão e /versao são o mesmo comando."""
    decomposto = unicodedata.normalize("NFD", texto.strip().lower())
    return "".join(c for c in decomposto if not unicodedata.combining(c))


def _situacao():
    abertos = sum(not s["finalizado_em"] for s in listar_simulados())
    desempenho = calcular_desempenho()
    linhas = [
        f"Matérias: {len(listar_materias())}",
        f"Conteúdos: {len(listar_todos_conteudos())}",
        f"Questões: {len(listar_questoes())}",
        f"Quizzes e simulados em aberto: {abertos}",
        f"Tentativas: {desempenho['total']}"
    ]

    if desempenho["total"]:
        aproveitamento = str(desempenho["aproveitamento"]).replace(".", ",")
        linhas.append(f"Aproveitamento: {aproveitamento}%")

    return "\n".join(linhas)


def criar_comandos(versao):
    """Devolve a função que recebe o texto digitado e executa o comando.

    O retorno é o texto a mostrar, ou None se não for um comando.
    """
    def ajuda():
        return "\n".join(
            ["Comandos, aceitos em qualquer pergunta:"]
            + [f"  {nome}: {descricao}" for nome, descricao, _ in comandos]
            + [
                "",
                "Para responder, digite o número ou a letra da opção, use ↑ ↓ e "
                "Enter, ou clique.",
                "Esc volta ou pula, Page Up e Page Down rolam a conversa, "
                "Ctrl+L limpa e Ctrl+Q sai."
            ]
        )

    comandos = [
        ("/ajuda", "mostra esta lista", ajuda),
        ("/status", "resume o que há no QuestVault e o seu desempenho", _situacao),
        ("/versão", "mostra a versão do programa", lambda: f"QuestVault {versao}")
    ]
    funcoes = {_normalizar(nome): funcao for nome, _, funcao in comandos}

    def executar(texto):
        nome = _normalizar(texto)
        funcao = funcoes.get(SINONIMOS.get(nome, nome))
        return funcao() if funcao else None

    return executar
