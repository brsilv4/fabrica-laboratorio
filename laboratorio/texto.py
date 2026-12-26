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


def maior_palavra(texto: str) -> str:
    """Devolve a palavra mais longa do texto (a primeira, se empatar), ou "" se não houver."""
    return max(texto.split(), key=len, default="")


def truncar(texto: str, limite: int) -> str:
    """Encurta o texto para caber no limite de caracteres, terminando em "…" se cortar."""
    if limite < 1:
        raise ValueError("limite deve ser pelo menos 1")
    if len(texto) <= limite:
        return texto
    return texto[: limite - 1] + "…"
