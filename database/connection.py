from pathlib import Path
import sqlite3

# O programa se auto-localiza e cria a pasta data/ e o banco de dados "questvault.db" automaticamente.
ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
DB_PATH = DATA_DIR / "questvault.db"
SCHEMA_PATH = ROOT_DIR / "database" / "schema.sql"


def conectar():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    conexao = sqlite3.connect(DB_PATH)
    conexao.execute("PRAGMA foreign_keys = ON")

    return conexao


def inicializar_banco():
    conexao = conectar()

    try:
        with open(SCHEMA_PATH, "r", encoding="utf-8") as arquivo:
            schema = arquivo.read()

        conexao.executescript(schema)
        conexao.commit()

    finally:
        conexao.close()