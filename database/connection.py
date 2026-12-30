from contextlib import contextmanager
from pathlib import Path
import sqlite3

# O programa se auto-localiza e cria a pasta data/ e o banco de dados "questvault.db" automaticamente.
ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
DB_PATH = DATA_DIR / "questvault.db"
SCHEMA_PATH = ROOT_DIR / "database" / "schema.sql"

VERSAO_ESQUEMA = 1


def conectar():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    conexao = sqlite3.connect(DB_PATH)
    conexao.row_factory = sqlite3.Row
    conexao.execute("PRAGMA foreign_keys = ON")

    return conexao


@contextmanager
def usar_conexao(conexao=None):
    """Usa a conexão recebida ou abre uma nova.

    A nova é confirmada no final, desfeita em caso de erro e sempre fechada.
    A recebida não é confirmada aqui: quem a abriu decide. Assim, várias
    operações podem fazer parte da mesma transação.
    """
    if conexao is not None:
        yield conexao
        return

    conexao = conectar()

    try:
        with conexao:
            yield conexao
    finally:
        conexao.close()


def inicializar_banco():
    """Cria o banco ou o atualiza para a versão atual do esquema."""
    conexao = conectar()

    try:
        versao = conexao.execute("PRAGMA user_version").fetchone()[0]

        if versao > VERSAO_ESQUEMA:
            raise RuntimeError(
                "O banco foi criado por uma versão mais nova do QuestVault."
            )

        if versao == VERSAO_ESQUEMA:
            return

        existe = conexao.execute(
            "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = 'questoes'"
        ).fetchone()

        remocao = _preparar_migracao_para_v1(conexao) if existe else ""
        schema = SCHEMA_PATH.read_text(encoding="utf-8")

        try:
            conexao.executescript(
                f"BEGIN;\n{remocao}\n{schema}\n"
                f"PRAGMA user_version = {VERSAO_ESQUEMA};\nCOMMIT;"
            )
        except sqlite3.Error:
            conexao.rollback()
            raise

    finally:
        conexao.close()


def _preparar_migracao_para_v1(conexao):
    """Confere o banco antigo, faz uma cópia e devolve o SQL que o prepara.

    Mudar o CHECK da dificuldade exige recriar a tabela. A conversão da escala
    antiga (1 a 3) não foi definida, por isso só migra bancos sem questões.
    """
    if conexao.execute("SELECT COUNT(*) FROM questoes").fetchone()[0]:
        raise RuntimeError(
            "O banco tem questões na escala antiga de dificuldade (1 a 3) e "
            "não pode ser atualizado automaticamente. Nada foi alterado."
        )

    copia = sqlite3.connect(DB_PATH.with_name(f"{DB_PATH.stem}-antes-da-v1.db"))

    try:
        conexao.backup(copia)
    finally:
        copia.close()

    tabelas = (
        "tentativa_erros",
        "tentativas",
        "simulado_questoes",
        "alternativas",
        "questoes"
    )

    return "\n".join(f"DROP TABLE IF EXISTS {tabela};" for tabela in tabelas)
