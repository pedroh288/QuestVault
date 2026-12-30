import tempfile
import unittest
from pathlib import Path
from unittest import mock

from database import connection
from database.conteudos import cadastrar_conteudo
from database.materias import cadastrar_materia
from services import questoes


class TesteComBanco(unittest.TestCase):
    """Cada teste usa um banco temporário. O banco real nunca é aberto."""

    def setUp(self):
        pasta = tempfile.TemporaryDirectory()
        self.addCleanup(pasta.cleanup)
        self.banco = Path(pasta.name) / "teste.db"

        troca = mock.patch.object(connection, "DB_PATH", self.banco)
        troca.start()
        self.addCleanup(troca.stop)

    def preparar(self):
        connection.inicializar_banco()
        self.materia = cadastrar_materia("Matemática")
        self.conteudo = cadastrar_conteudo(self.materia, "Potenciação")

    def nova_questao(self, dificuldade=3, **opcionais):
        """Questão de múltipla escolha cuja resposta correta é B."""
        return questoes.cadastrar(
            self.conteudo, "Quanto é 2³?", dificuldade, "multipla_escolha",
            ["6", "8", "9"], "b", **opcionais
        )

    def contar(self, tabela):
        with connection.usar_conexao() as conexao:
            return conexao.execute(f"SELECT COUNT(*) FROM {tabela}").fetchone()[0]
