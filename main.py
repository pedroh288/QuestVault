from database.connection import inicializar_banco
from interface.acervo import tela_estrutura, tela_questoes
from interface.entrada import erro, menu
from interface.estudo import resolver_questao, tela_historico, tela_simulados


def main():
    try:
        inicializar_banco()
    except RuntimeError as problema:
        erro(str(problema))
        return 1

    try:
        menu("QuestVault", [
            ("Resolver uma questão", resolver_questao),
            ("Quizzes e simulados", tela_simulados),
            ("Histórico e desempenho", tela_historico),
            ("Questões", tela_questoes),
            ("Matérias e conteúdos", tela_estrutura)
        ], saida="sair")
    except (EOFError, KeyboardInterrupt):
        print()

    print("Até a próxima!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
