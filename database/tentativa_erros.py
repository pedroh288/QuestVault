from database.connection import conectar


CATEGORIAS_ERRO = (
    "conceito",
    "formula",
    "calculo",
    "interpretacao",
    "atencao",
    "estrategia",
    "chute"
)


def registrar_erros(tentativa_id, categorias):
    if not categorias:
        return 0

    categorias = set(categorias)

    categorias_invalidas = categorias - set(CATEGORIAS_ERRO)

    if categorias_invalidas:
        raise ValueError(
            f"Categorias inválidas: {', '.join(categorias_invalidas)}"
        )

    conexao = conectar()

    try:
        for categoria in categorias:
            conexao.execute(
                """
                INSERT INTO tentativa_erros (
                    tentativa_id,
                    categoria
                )
                VALUES (?, ?)
                """,
                (tentativa_id, categoria)
            )

        conexao.commit()

        return len(categorias)

    finally:
        conexao.close()


def listar_erros_por_tentativa(tentativa_id):
    conexao = conectar()

    try:
        cursor = conexao.execute(
            """
            SELECT categoria
            FROM tentativa_erros
            WHERE tentativa_id = ?
            ORDER BY categoria
            """,
            (tentativa_id,)
        )

        erros = cursor.fetchall()

        return [erro[0] for erro in erros]

    finally:
        conexao.close()


def listar_todos_erros():
    conexao = conectar()

    try:
        cursor = conexao.execute(
            """
            SELECT
                tentativa_erros.tentativa_id,
                tentativa_erros.categoria
            FROM tentativa_erros
            ORDER BY tentativa_erros.tentativa_id
            """
        )

        erros = cursor.fetchall()

        return erros

    finally:
        conexao.close()
