import asyncio
from unittest import mock

from textual import events
from textual.widgets import Static

import main
from database.connection import inicializar_banco
from interface.janela import Campo, Conversa, Painel
from tests.base import TesteComBanco


class TesteInterface(TesteComBanco):
    def abrir(self, roteiro, tamanho=(100, 35)):
        """Abre a janela e executa `roteiro(janela, pilot)` dentro dela."""
        async def executar():
            janela = main.criar_janela()
            async with janela.run_test(size=tamanho) as pilot:
                await self.esperar(janela, pilot)
                await roteiro(janela, pilot)

        inicializar_banco()
        asyncio.run(executar())

    async def esperar(self, janela, pilot):
        """Espera a próxima pergunta ou o fim do programa."""
        for _ in range(200):
            await pilot.pause()
            if not janela.is_running or (janela.espera and not janela.espera.done()):
                return
        self.fail("A interface não voltou a perguntar.")

    async def digitar(self, janela, pilot, *entradas):
        for entrada in entradas:
            janela.query_one(Campo).value = entrada
            await pilot.press("enter")
            await self.esperar(janela, pilot)

    def conversa(self, janela):
        blocos = janela.query_one(Conversa).query(Static)
        return "\n".join(str(bloco.render()) for bloco in blocos)

    def executar(self, *entradas):
        """Digita as linhas e devolve a conversa e as notificações."""
        saida = []

        async def roteiro(janela, pilot):
            with mock.patch.object(janela, "notify") as notificar:
                await self.digitar(janela, pilot, *entradas)
                saida.append(self.conversa(janela))
                saida.extend(chamada.args[0] for chamada in notificar.call_args_list)

        self.abrir(roteiro)
        return "\n".join(saida)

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

    def test_escolha_com_as_setas(self):
        async def roteiro(janela, pilot):
            await pilot.press("down", "down", "enter")
            await self.esperar(janela, pilot)
            self.assertEqual(janela.sub_title, "Quizzes e simulados")
            await pilot.press("escape")
            await self.esperar(janela, pilot)
            self.assertEqual(janela.sub_title, "Menu principal")

        self.abrir(roteiro)

    def test_clique_escolhe_e_mantem_o_foco_no_campo(self):
        async def roteiro(janela, pilot):
            await pilot.click(Conversa)
            self.assertIs(janela.focused, janela.query_one(Campo))
            await pilot.click(Painel, offset=(5, 4))
            await self.esperar(janela, pilot)
            self.assertEqual(janela.sub_title, "Questões")
            self.assertIs(janela.focused, janela.query_one(Campo))

        self.abrir(roteiro)

    def test_esc_limpa_o_campo_antes_de_voltar(self):
        async def roteiro(janela, pilot):
            await self.digitar(janela, pilot, "4")
            await pilot.press("9", "escape")
            self.assertEqual(janela.query_one(Campo).value, "")
            self.assertEqual(janela.sub_title, "Questões")

        self.abrir(roteiro)

    def test_sair_pelo_menu_encerra(self):
        async def roteiro(janela, pilot):
            await pilot.press("escape")
            await self.esperar(janela, pilot)
            self.assertFalse(janela.is_running)

        self.abrir(roteiro)

    def test_limpar_mantem_a_questao_em_andamento(self):
        self.preparar()
        self.nova_questao()

        async def roteiro(janela, pilot):
            await self.digitar(janela, pilot, "1", "", "", "1", "Z")
            await pilot.press("ctrl+l")
            await pilot.pause()
            self.assertNotIn("Bem-vindo", self.conversa(janela))
            self.assertIn("Quanto é 2³?\n", self.conversa(janela) + "\n")

        self.abrir(roteiro)

    def test_colchetes_e_linhas_coladas(self):
        self.preparar()

        async def roteiro(janela, pilot):
            await self.digitar(janela, pilot, "5", "2")
            janela.query_one(Campo).post_message(
                events.Paste("[red]Física\nmoderna[/nada]")
            )
            await pilot.pause()
            await pilot.press("enter")
            await self.esperar(janela, pilot)
            await self.digitar(janela, pilot, "1")
            self.assertEqual(
                self.conversa(janela).count("[red]Física moderna[/nada]"), 2
            )

        self.abrir(roteiro)

    def test_comandos_com_barra(self):
        self.preparar()
        self.nova_questao()
        saida = self.executar("/ajuda", "/Status", "/versao", "/versão", "/version")
        self.assertIn("/status: resume", saida)
        self.assertIn("Matérias: 1\nConteúdos: 1\nQuestões: 1", saida)
        self.assertEqual(saida.count(f"\nQuestVault {main.__version__}"), 3)

    def test_status_nao_revela_simulado_aberto(self):
        self.preparar()
        self.nova_questao()
        self.nova_questao()
        saida = self.executar(
            "2", "2", "Prova", "", "", "2", "s", "s", "B", "/status"
        )
        self.assertIn("em aberto: 1\nTentativas: 0", saida)
        self.assertNotIn("Aproveitamento", saida)

    def test_comando_nao_interrompe_a_pergunta(self):
        self.preparar()
        self.nova_questao()

        async def roteiro(janela, pilot):
            await self.digitar(janela, pilot, "1", "", "", "1", "/status")
            await pilot.press("ctrl+l")
            await pilot.pause()
            self.assertIn("Quanto é 2³?", self.conversa(janela))
            await self.digitar(janela, pilot, "B")
            self.assertIn("Resposta correta!", self.conversa(janela))

        self.abrir(roteiro)
        self.assertEqual(self.contar("tentativas"), 1)

    def test_comando_desconhecido_e_barra_em_texto_livre(self):
        saida = self.executar("/nada", "5", "2", "/status", "/etc e /home", "1")
        self.assertIn("Comando desconhecido", saida)
        self.assertIn("Matérias: 0", saida)
        self.assertIn("Matéria", saida)
        self.assertEqual(self.contar("materias"), 1)
