"""Ordem das palavras."""


def inverter_palavras(texto: str) -> str:
    """Devolve as palavras na ordem inversa, separadas por um só espaço."""
    return " ".join(reversed(texto.split()))
