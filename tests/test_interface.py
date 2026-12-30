import contextlib
import io
from unittest import mock

import main
from tests.base import TesteComBanco


class TesteInterface(TesteComBanco):
    def executar(self, *entradas):
        """Roda o programa com as linhas digitadas e devolve o que apareceu."""
        saida = io.StringIO()
        with mock.patch("builtins.input", side_effect=[*entradas, EOFError]):
            with contextlib.redirect_stdout(saida):
                self.assertEqual(main.main(), 0)
        return saida.getvalue()

    def test_primeiro_uso_ate_a_classificacao(self):
        self.executar(
            "5", "2", "Matemática", "3", "1", "Potenciação", "",
            "4", "1", "1", "1", "1", "3", "Quanto é 2³?", "6", "8", "", "B",
            "2x2x2", "", "", "", "", "s", ""
        )
        self.assertEqual(self.contar("alternativas"), 2)

        saida = self.executar(
            "1", "", "", "1", "Z", "A", "3 5", "Pressa", "3", "3"
        )
        self.assertIn("Escolha uma das alternativas", saida)
        self.assertIn("Correta: B) 8", saida)
        self.assertIn("Erro classificado.", saida)
        self.assertIn("Aproveitamento: 0,0%", saida)

    def test_banco_vazio_e_opcao_invalida(self):
        saida = self.executar("9", "1", "3", "1")
        self.assertIn("Digite um número de 1 a 5", saida)
        self.assertIn("Não há matérias", saida)
        self.assertIn("Não há tentativas", saida)

    def test_simulado_interrompido_e_retomado(self):
        self.preparar()
        self.nova_questao()
        self.nova_questao()
        saida = self.executar(
            "2", "2", "Prova", "", "", "2", "s", "s", "B", "", "n"
        )
        self.assertIn("continua aberto", saida)
        self.assertNotIn("Resposta correta", saida)

        saida = self.executar("2", "3", "1", "A", "s")
        self.assertIn("Aproveitamento: 50,0%", saida)

    def test_quiz_completo(self):
        self.preparar()
        self.nova_questao()
        saida = self.executar("2", "1", "", "", "5", "B")
        self.assertIn("Só há 1", saida)
        self.assertIn("Resposta correta!", saida)
        self.assertIn("Aproveitamento: 100,0%", saida)

    def test_cancelar_nao_grava(self):
        self.preparar()
        self.executar("4", "1", "1", "1", "2", "1", "Pergunta", "V", "", "", "", "", "", "n")
        self.executar("4", "1", "1", "1", "1", "1", "Pergunta", "", "n")
        self.assertEqual(self.contar("questoes"), 0)
