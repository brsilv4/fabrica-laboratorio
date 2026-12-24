"""Funções de linhas.

Revisão: c62e619d57ae
"""


def contar_linhas(texto: str) -> int:
    """Conta as linhas não vazias; linhas só com espaços não contam."""
    return sum(1 for linha in texto.splitlines() if linha.strip())
