"""Contagem de vogais."""

import unicodedata


def contar_vogais(texto: str) -> int:
    """Conta as vogais (a, e, i, o, u), ignorando maiúsculas e acentos.

    Os indicadores ordinais ª e º não são vogais.
    """
    sem_ordinais = texto.replace("ª", "").replace("º", "")
    normalizado = unicodedata.normalize("NFKD", sem_ordinais.casefold())
    return sum(c in "aeiou" for c in normalizado)
