from unittest import mock

from database.alternativas import cadastrar_alternativa
from database.questoes import listar_questoes
from services import questoes, resolucao, simulados
from tests.base import TesteComBanco


class TesteQuestoes(TesteComBanco):
    def setUp(self):
        super().setUp()
        self.preparar()

    def cadastrar(self, **mudancas):
        dados = {
            "conteudo_id": self.conteudo, "enunciado": "Pergunta", "dificuldade": 1,
            "tipo": "multipla_escolha", "textos": ["a", "b"], "correta": "A"
        }
        return questoes.cadastrar(**{**dados, **mudancas})

    def test_cadastro_completo(self):
        questao, alternativas = questoes.obter(self.nova_questao(ano=2014))
        self.assertEqual(questao["ano"], 2014)
        self.assertEqual(
            [(a["letra"], a["correta"]) for a in alternativas],
            [("A", 0), ("B", 1), ("C", 0)]
        )

    def test_verdadeiro_ou_falso(self):
        _, alternativas = questoes.obter(
            self.cadastrar(tipo="verdadeiro_falso", textos=[], correta="f")
        )
        self.assertEqual(
            [(a["letra"], a["correta"]) for a in alternativas], [("V", 0), ("F", 1)]
        )

    def test_dados_invalidos_nao_gravam_nada(self):
        for mudanca in (
            {"enunciado": " "}, {"dificuldade": 0}, {"dificuldade": 6},
            {"tipo": "discursiva"}, {"textos": ["só uma"]}, {"correta": "C"},
            {"conteudo_id": 999}, {"textos": ["a", " "]}, {"ano": -1}
        ):
            with self.subTest(mudanca), self.assertRaises(ValueError):
                self.cadastrar(**mudanca)
        self.assertEqual(self.contar("questoes"), 0)
        self.assertEqual(self.contar("alternativas"), 0)

    def test_falha_no_meio_desfaz_a_questao(self):
        with mock.patch(
            "services.questoes.banco_alternativas.cadastrar_alternativa",
            side_effect=[1, RuntimeError]
        ), self.assertRaises(RuntimeError):
            self.cadastrar()
        self.assertEqual(self.contar("questoes"), 0)

    def test_banco_recusa_segunda_correta(self):
        with self.assertRaisesRegex(ValueError, "já tem uma alternativa correta"):
            cadastrar_alternativa(self.nova_questao(), "D", "x", True)

    def test_filtros(self):
        facil, dificil = self.nova_questao(2), self.nova_questao(4)
        ids = lambda **f: [q["id"] for q in listar_questoes(**f)]
        self.assertEqual(ids(), [facil, dificil])
        self.assertEqual(ids(dificuldade=4), [dificil])
        self.assertEqual(ids(materia_id=self.materia, dificuldade=2), [facil])
        self.assertEqual(ids(conteudo_id=999), [])

    def test_edicao_e_exclusao(self):
        questao_id = self.nova_questao()
        questoes.editar(questao_id, "Novo", 5, "Conta")
        self.assertEqual(questoes.obter(questao_id)[0]["enunciado"], "Novo")
        questoes.excluir(questao_id)
        with self.assertRaises(ValueError):
            questoes.obter(questao_id)
        self.assertEqual(self.contar("alternativas"), 0)

    def test_questao_em_uso_e_protegida(self):
        respondida, em_simulado = self.nova_questao(), self.nova_questao()
        resolucao.responder(respondida, "A")
        simulados.criar("S", "simulado", [em_simulado])
        for questao_id in (respondida, em_simulado):
            with self.assertRaises(ValueError):
                questoes.excluir(questao_id)
            with self.assertRaises(ValueError):
                questoes.editar(questao_id, "Novo", 1, None)
