"""Consulta local por nome exato."""


def consultar(conexao, nome):
    return conexao.execute(
        "SELECT codigo FROM catalogo WHERE nome = ?", (nome,)
    ).fetchall()
