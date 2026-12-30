import sqlite3

from database import connection
from database.conteudos import cadastrar_conteudo
from database.materias import cadastrar_materia, listar_materias
from tests.base import TesteComBanco

# Parte do esquema anterior à versão 1 que importa para a migração.
ESQUEMA_ANTIGO = """
CREATE TABLE materias (id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL UNIQUE);
CREATE TABLE conteudos (id INTEGER PRIMARY KEY AUTOINCREMENT,
    materia_id INTEGER NOT NULL REFERENCES materias(id), nome TEXT NOT NULL);
CREATE TABLE questoes (id INTEGER PRIMARY KEY AUTOINCREMENT,
    conteudo_id INTEGER NOT NULL REFERENCES conteudos(id), enunciado TEXT NOT NULL,
    dificuldade INTEGER NOT NULL CHECK (dificuldade IN (1, 2, 3)));
CREATE TABLE tentativas (id INTEGER PRIMARY KEY AUTOINCREMENT,
    questao_id INTEGER NOT NULL REFERENCES questoes(id));
INSERT INTO materias (nome) VALUES ('Física');
INSERT INTO conteudos (materia_id, nome) VALUES (1, 'Óptica');
"""


class TesteBanco(TesteComBanco):
    def criar_antigo(self, extra=""):
        conexao = sqlite3.connect(self.banco)
        conexao.executescript(ESQUEMA_ANTIGO + extra)
        conexao.close()

    def versao(self):
        with connection.usar_conexao() as conexao:
            return conexao.execute("PRAGMA user_version").fetchone()[0]

    def test_banco_novo_e_repeticao(self):
        connection.inicializar_banco()
        cadastrar_materia("Química")
        connection.inicializar_banco()
        self.assertEqual(self.versao(), connection.VERSAO_ESQUEMA)
        self.assertEqual(len(listar_materias()), 1)

    def test_migracao_preserva_materias_e_faz_copia(self):
        self.criar_antigo()
        connection.inicializar_banco()
        self.assertEqual(self.versao(), 1)
        self.assertEqual([m["nome"] for m in listar_materias()], ["Física"])
        self.assertTrue(self.banco.with_name("teste-antes-da-v1.db").exists())
        self.materia = self.conteudo = 1
        self.nova_questao(dificuldade=5)

    def test_migracao_recusa_banco_com_questoes(self):
        self.criar_antigo(
            "INSERT INTO questoes (conteudo_id, enunciado, dificuldade) VALUES (1, 'x', 2);"
        )
        with self.assertRaises(RuntimeError):
            connection.inicializar_banco()
        self.assertEqual(self.versao(), 0)
        self.assertEqual(self.contar("questoes"), 1)

    def test_falha_na_migracao_desfaz_tudo(self):
        self.criar_antigo()
        quebrado = self.banco.with_name("quebrado.sql")
        quebrado.write_text("CREATE TABLE nova (id INTEGER); ERRO;", "utf-8")
        original, connection.SCHEMA_PATH = connection.SCHEMA_PATH, quebrado
        self.addCleanup(setattr, connection, "SCHEMA_PATH", original)
        with self.assertRaises(sqlite3.Error):
            connection.inicializar_banco()
        self.assertEqual(self.versao(), 0)
        self.assertEqual(self.contar("questoes"), 0)

    def test_banco_mais_novo_e_recusado(self):
        connection.inicializar_banco()
        with connection.usar_conexao() as conexao:
            conexao.execute("PRAGMA user_version = 99")
        with self.assertRaises(RuntimeError):
            connection.inicializar_banco()

    def test_materias_e_conteudos(self):
        self.preparar()
        for acao in (
            lambda: cadastrar_materia("  "),
            lambda: cadastrar_materia("Matemática"),
            lambda: cadastrar_conteudo(self.materia, "Potenciação"),
            lambda: cadastrar_conteudo(999, "Outro"),
        ):
            with self.assertRaises(ValueError):
                acao()
        # O mesmo nome pode existir em outra matéria (RN-002).
        cadastrar_conteudo(cadastrar_materia("Física"), "Potenciação")
