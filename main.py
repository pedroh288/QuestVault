"""Ponto de entrada: `python main.py` abre o QuestVault no terminal."""

import importlib.util
import os
import subprocess
import sys
from pathlib import Path

from database.connection import inicializar_banco


__version__ = "0.3.0"

RAIZ = Path(__file__).resolve().parent
VENV = RAIZ / ".venv"
PYTHON_DO_VENV = VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


async def tela_inicial():
    from interface.acervo import tela_estrutura, tela_questoes
    from interface.entrada import menu, mostrar
    from interface.estudo import resolver_questao, tela_historico, tela_simulados

    mostrar(
        f"Bem-vindo ao QuestVault {__version__}! Escolha uma opção para começar "
        "ou digite /ajuda."
    )

    await menu("Menu principal", [
        ("Resolver uma questão", resolver_questao),
        ("Quizzes e simulados", tela_simulados),
        ("Histórico e desempenho", tela_historico),
        ("Questões", tela_questoes),
        ("Matérias e conteúdos", tela_estrutura)
    ], saida="sair")


def criar_janela():
    from interface.comandos import criar_comandos
    from interface.janela import Janela

    return Janela(tela_inicial, criar_comandos(__version__))


def main():
    if importlib.util.find_spec("textual") is None:
        # Usa o ambiente do projeto quando ele existe, mesmo sem estar ativado.
        if PYTHON_DO_VENV.exists() and Path(sys.prefix).resolve() != VENV.resolve():
            return subprocess.call([str(PYTHON_DO_VENV), str(RAIZ / "main.py")])

        print(
            "Falta a biblioteca Textual. Instale com:\n"
            "  python -m venv .venv\n"
            "  .venv/bin/python -m pip install -r requirements.txt",
            file=sys.stderr
        )
        return 1

    try:
        inicializar_banco()
    except RuntimeError as problema:
        print(problema, file=sys.stderr)
        return 1

    janela = criar_janela()
    janela.run()

    if not janela.return_code:
        print("Até a próxima!")

    return janela.return_code or 0


if __name__ == "__main__":
    raise SystemExit(main())
