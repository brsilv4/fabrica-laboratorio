"""Funções de texto."""

import re
import unicodedata


def slug(texto: str) -> str:
    """Converte um título em identificador para URL: "Olá, Mundo!" vira "ola-mundo"."""
    sem_acento = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", sem_acento.lower()).strip("-")


def contar_palavras(texto: str) -> int:
    """Conta as palavras de um texto, separadas por espaços em branco."""
    return len(texto.split())
