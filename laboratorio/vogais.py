"""Contagem de vogais."""

import unicodedata


def contar_vogais(texto: str) -> int:
    """Conta as vogais (a, e, i, o, u), ignorando maiúsculas e acentos."""
    normalizado = unicodedata.normalize("NFKD", texto.casefold())
    return sum(c in "aeiou" for c in normalizado)
