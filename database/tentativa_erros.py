from database.connection import usar_conexao


CATEGORIAS_ERRO = (
    "conceito",
    "formula",
    "calculo",
    "interpretacao",
    "atencao",
    "estrategia",
    "chute"
)


def registrar_erros(tentativa_id, categorias, conexao=None):
    """Associa categorias à tentativa. As que ela já tem são mantidas."""
    if not categorias:
        return 0

    categorias = set(categorias)

    categorias_invalidas = categorias - set(CATEGORIAS_ERRO)

    if categorias_invalidas:
        raise ValueError(
            f"Categorias inválidas: {', '.join(sorted(categorias_invalidas))}"
        )

    with usar_conexao(conexao) as conexao:
        tentativa = conexao.execute(
            "SELECT acertou FROM tentativas WHERE id = ?",
            (tentativa_id,)
        ).fetchone()

        if tentativa is None:
            raise ValueError("A tentativa informada não existe.")

        if tentativa["acertou"]:
            raise ValueError("Só tentativas incorretas podem ser classificadas.")

        conexao.executemany(
            """
            INSERT INTO tentativa_erros (tentativa_id, categoria)
            VALUES (?, ?)
            ON CONFLICT DO NOTHING
            """,
            [(tentativa_id, categoria) for categoria in sorted(categorias)]
        )

    return len(categorias)


def listar_erros_por_tentativa(tentativa_id, conexao=None):
    with usar_conexao(conexao) as conexao:
        erros = conexao.execute(
            """
            SELECT categoria
            FROM tentativa_erros
            WHERE tentativa_id = ?
            ORDER BY categoria
            """,
            (tentativa_id,)
        ).fetchall()

        return [erro["categoria"] for erro in erros]


def listar_todos_erros(conexao=None):
    with usar_conexao(conexao) as conexao:
        return conexao.execute(
            """
            SELECT tentativa_id, categoria
            FROM tentativa_erros
            ORDER BY tentativa_id
            """
        ).fetchall()
