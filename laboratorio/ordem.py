"""Ordem das palavras de um texto."""


def inverter_palavras(texto: str) -> str:
    """Devolve as palavras na ordem inversa, separadas por um único espaço."""
    return " ".join(reversed(texto.split()))
