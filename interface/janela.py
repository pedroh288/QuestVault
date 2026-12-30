"""Janela do terminal: conversa com rolagem, painel de opções e campo de entrada."""

import asyncio
from contextvars import ContextVar

from rich.text import Text
from textual import events
from textual.app import App
from textual.containers import VerticalScroll
from textual.widgets import Footer, Header, Input, OptionList, Static
from textual.widgets.option_list import Option


# Janela em uso pelas telas. É definida quando o roteiro começa.
janela_atual = ContextVar("janela_atual")


class Conversa(VerticalScroll, can_focus=False):
    """O que já foi mostrado e respondido."""


class Painel(OptionList, can_focus=False):
    """Opções da pergunta atual. O foco fica sempre no campo de entrada."""


class Campo(Input):
    def on_paste(self, event: events.Paste):
        """Junta as linhas coladas; o padrão guardaria só a primeira."""
        event.stop()
        event.prevent_default()
        self.insert_text_at_cursor(" ".join(event.text.split()))


class Janela(App):
    """Executa um roteiro: uma função assíncrona que mostra textos e pergunta."""

    TITLE = "QuestVault"
    ENABLE_COMMAND_PALETTE = False
    BINDINGS = [
        ("escape", "voltar", "Voltar ou pular"),
        ("ctrl+l", "limpar", "Limpar"),
        ("ctrl+q", "quit", "Sair"),
        ("up", "destacar(-1)"),
        ("down", "destacar(1)"),
        ("pageup", "rolar(-1)"),
        ("pagedown", "rolar(1)")
    ]
    CSS = """
    Conversa { height: 1fr; padding: 0 2; }
    .resposta { margin: 1 0 0 0; text-style: bold; color: $accent; }
    .texto { margin: 1 0 0 2; }
    .titulo { margin: 1 0 0 2; text-style: bold; border-bottom: solid $primary; }
    .sucesso { color: $text-success; }
    .aviso { color: $text-warning; }
    .erro { color: $text-error; }
    Painel { height: auto; max-height: 50%; margin: 0 1; border: round $primary; }
    Campo { border: round $accent; margin: 0 1; }
    """

    def __init__(self, roteiro, comandos):
        super().__init__()
        self.roteiro = roteiro
        self.comandos = comandos  # texto digitado -> texto a mostrar, ou None
        self.espera = None  # resposta aguardada pelo roteiro
        self.opcoes = {}  # chave -> texto, da pergunta atual
        self.ancora = None  # última resposta mostrada na conversa

    def compose(self):
        yield Header()
        yield Conversa()
        yield Painel()
        yield Campo()
        yield Footer()

    def on_mount(self):
        self.query_one(Painel).display = False
        self.query_one(Campo).focus()
        self.run_worker(self._executar())

    async def _executar(self):
        janela_atual.set(self)
        await self.roteiro()
        self.exit()

    # USADO PELAS TELAS

    def mostrar(self, texto, classe=""):
        # Text, e não marcação: colchetes de um enunciado não podem virar estilo.
        bloco = Static(Text(texto), classes=classe)
        self.query_one(Conversa).mount(bloco)
        return bloco

    async def perguntar(self, rotulo, opcoes=(), dica=""):
        """Espera uma resposta e a devolve como texto, sem espaços nas pontas.

        `opcoes` é uma lista de (chave, texto). Escolher uma opção no painel
        equivale a digitar a sua chave.
        """
        self.opcoes = dict(opcoes)
        painel = self.query_one(Painel)
        painel.set_options([
            Option(Text(texto), id=chave) for chave, texto in opcoes
        ])
        painel.highlighted = None
        painel.border_title = rotulo
        painel.display = bool(opcoes)

        campo = self.query_one(Campo)
        campo.border_title = "" if opcoes else rotulo
        campo.placeholder = dica

        self.call_after_refresh(self._rolar_ate_a_resposta)
        self.espera = asyncio.get_running_loop().create_future()

        resposta = await self.espera
        self._registrar(rotulo, resposta)
        return resposta

    # APOIO

    def _registrar(self, rotulo, resposta):
        """Mostra na conversa o que foi respondido, se for válido."""
        if self.opcoes:
            chaves = {chave.lower(): chave for chave in self.opcoes}
            chave = chaves.get(resposta.lower())

            if chave is None:
                return

            resposta = self.opcoes[chave].removeprefix(f"{chave}. ")

        if resposta:
            separador = " " if rotulo.endswith("?") else ": "
            self.ancora = self.mostrar(f"❯ {rotulo}{separador}{resposta}", "resposta")

    def _rolar_ate_a_resposta(self):
        """Leva a última resposta ao topo, para ler do início o que veio depois."""
        if self.ancora is not None and self.ancora.is_attached:
            self.ancora.scroll_visible(top=True, animate=False)

    def _executar_comando(self, texto):
        """Trata um comando com barra. A pergunta atual continua esperando."""
        if not texto.startswith("/"):
            return False

        resultado = self.comandos(texto)

        if resultado is None:
            # Em um campo livre, a barra pode fazer parte do texto.
            if not self.opcoes:
                return False

            self.notify(
                "Comando desconhecido. Digite /ajuda para ver a lista.",
                title="Erro", severity="error", markup=False
            )
        else:
            # A âncora não muda: Ctrl+L deve manter a questão em andamento.
            bloco = self.mostrar(f"❯ {texto}", "resposta")
            self.mostrar(resultado, "texto")
            self.call_after_refresh(
                bloco.scroll_visible, top=True, animate=False
            )

        self.query_one(Campo).clear()
        return True

    def _responder(self, texto):
        if self.espera is not None and not self.espera.done():
            self.query_one(Campo).clear()
            self.espera.set_result(texto.strip())

    # EVENTOS

    def on_input_submitted(self, event):
        if self._executar_comando(event.value.strip()):
            return

        painel = self.query_one(Painel)

        if not event.value.strip() and painel.highlighted is not None:
            self._responder(painel.highlighted_option.id)
        else:
            self._responder(event.value)

    def on_option_list_option_selected(self, event):
        self._responder(event.option_id)

    def action_voltar(self):
        campo = self.query_one(Campo)

        if campo.value:
            campo.clear()
        else:
            self._responder("")

    def action_limpar(self):
        """Remove o que já passou e mantém a partir da última resposta."""
        blocos = list(self.query_one(Conversa).children)
        fim = blocos.index(self.ancora) if self.ancora in blocos else len(blocos)
        self.query_one(Conversa).remove_children(blocos[:fim])

    def action_destacar(self, passo):
        painel = self.query_one(Painel)

        if passo > 0:
            painel.action_cursor_down()
        else:
            painel.action_cursor_up()

    def action_rolar(self, passo):
        conversa = self.query_one(Conversa)

        if passo > 0:
            conversa.scroll_page_down()
        else:
            conversa.scroll_page_up()
