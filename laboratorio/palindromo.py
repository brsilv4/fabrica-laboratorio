"""Detecção de palíndromos."""

import unicodedata


def eh_palindromo(texto: str) -> bool:
    """Diz se o texto é um palíndromo, considerando só letras e números.

    Ignora maiúsculas e acentos. Sem letras nem números, devolve False.
    """
    normalizado = unicodedata.normalize("NFKD", texto.casefold())
    letras = [c for c in normalizado if c.isalnum()]
    return bool(letras) and letras == letras[::-1]
