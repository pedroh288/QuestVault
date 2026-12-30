from database.tentativas import (
    calcular_desempenho, listar_todas_tentativas, registrar_tentativa
)
from services import resolucao, simulados
from tests.base import TesteComBanco


class TesteResolucao(TesteComBanco):
    def setUp(self):
        super().setUp()
        self.preparar()
        self.questao = self.nova_questao(resolucao="2 x 2 x 2")

    def test_correcao_e_historico(self):
        errada = resolucao.responder(self.questao, "a")
        certa = resolucao.responder(self.questao, " b ")
        self.assertFalse(errada["acertou"])
        self.assertTrue(certa["acertou"])
        self.assertEqual(certa["resolucao"], "2 x 2 x 2")
        # As duas ficam guardadas, da mais recente para a mais antiga.
        self.assertEqual(
            [t["id"] for t in listar_todas_tentativas()],
            [certa["tentativa_id"], errada["tentativa_id"]]
        )

    def test_resposta_invalida_nao_e_registrada(self):
        for resposta in ("", "Z"):
            with self.assertRaises(ValueError):
                resolucao.responder(self.questao, resposta)
        self.assertEqual(self.contar("tentativas"), 0)

    def test_classificacao(self):
        tentativa = resolucao.responder(self.questao, "A")["tentativa_id"]
        resolucao.classificar(tentativa, {"calculo", "atencao"}, "Pressa")
        resolucao.classificar(tentativa, {"calculo"})
        registro = listar_todas_tentativas()[0]
        self.assertEqual(set(registro["erros"].split(",")), {"calculo", "atencao"})
        self.assertEqual(registro["observacao"], "Pressa")

    def test_classificacao_recusada(self):
        certa = resolucao.responder(self.questao, "B")["tentativa_id"]
        errada = resolucao.responder(self.questao, "A")["tentativa_id"]
        for tentativa, tipos in (
            (certa, {"chute"}), (errada, {"preguica"}), (errada, set()), (999, {"chute"})
        ):
            with self.subTest(tipos), self.assertRaises(ValueError):
                resolucao.classificar(tentativa, tipos)
        self.assertEqual(self.contar("tentativa_erros"), 0)

    def test_desempenho(self):
        self.assertEqual(calcular_desempenho()["aproveitamento"], 0)
        for resposta in "BBA":
            resolucao.responder(self.questao, resposta)
        self.assertEqual(
            calcular_desempenho(),
            {"total": 3, "acertos": 2, "erros": 1, "aproveitamento": 66.67}
        )


class TesteSimulados(TesteComBanco):
    def setUp(self):
        super().setUp()
        self.preparar()
        self.questoes = [self.nova_questao() for _ in range(3)]

    def criar(self, modo):
        return simulados.criar("Teste", modo, self.questoes)

    def test_selecao(self):
        ids = [q["id"] for q in simulados.selecionar(10)]
        self.assertEqual(sorted(ids), self.questoes)
        self.assertEqual(len(simulados.selecionar(2)), 2)
        self.assertEqual(simulados.selecionar(2, dificuldade=1), [])
        with self.assertRaises(ValueError):
            simulados.selecionar(0)

    def test_criacao_invalida(self):
        for argumentos in (
            ("", "treino", [1]), ("x", "outro", [1]), ("x", "treino", []),
            ("x", "treino", [1, 1])
        ):
            with self.subTest(argumentos), self.assertRaises(ValueError):
                simulados.criar(*argumentos)
        self.assertEqual(self.contar("simulados"), 0)

    def test_quiz_corrige_na_hora(self):
        quiz = self.criar("treino")
        with self.assertRaises(ValueError):
            simulados.finalizar(quiz)
        for item in simulados.pendentes(quiz):
            self.assertTrue(simulados.responder(quiz, item, "B")["acertou"])
        self.assertEqual(calcular_desempenho()["total"], 3)
        simulados.finalizar(quiz)
        self.assertEqual(simulados.resultado(quiz)["acertos"], 3)

    def test_simulado_so_mostra_o_resultado_no_final(self):
        simulado = self.criar("simulado")
        primeira, segunda, _ = simulados.pendentes(simulado)
        self.assertIsNone(simulados.responder(simulado, primeira, "B"))
        simulados.responder(simulado, segunda, "A")

        with self.assertRaises(ValueError):
            simulados.resultado(simulado)
        self.assertEqual(listar_todas_tentativas(), [])
        self.assertEqual(calcular_desempenho()["total"], 0)
        # Interrompido, continua de onde parou.
        self.assertEqual([i["ordem"] for i in simulados.pendentes(simulado)], [3])

        simulados.finalizar(simulado)
        resultado = simulados.resultado(simulado)
        self.assertEqual(
            (resultado["acertos"], resultado["erros"], resultado["em_branco"]),
            (1, 2, 1)
        )
        self.assertEqual(len(listar_todas_tentativas()), 3)

    def test_finalizado_e_repetido_nao_recebem_resposta(self):
        simulado = self.criar("simulado")
        item = simulados.pendentes(simulado)[0]
        simulados.responder(simulado, item, "A")
        with self.assertRaisesRegex(ValueError, "já foi respondida"):
            simulados.responder(simulado, item, "B")
        simulados.finalizar(simulado)
        for acao in (
            lambda: simulados.responder(simulado, item, "B"),
            lambda: simulados.finalizar(simulado)
        ):
            with self.assertRaisesRegex(ValueError, "finalizado"):
                acao()

    def test_tentativa_de_outra_questao_e_recusada(self):
        item = simulados.pendentes(self.criar("simulado"))[0]
        with self.assertRaises(ValueError):
            registrar_tentativa(
                self.questoes[1], "B", True, simulado_questao_id=item["id"]
            )
