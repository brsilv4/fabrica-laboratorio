"""Resumo de textos gravado em arquivo."""

from pathlib import Path

from laboratorio.texto import contar_palavras

CAMINHO_RESUMO = "/tmp/fabrica-resumo.txt"


def gravar_resumo(texto: str) -> str:
    """Grava a quantidade de palavras do texto em CAMINHO_RESUMO e devolve o caminho."""
    Path(CAMINHO_RESUMO).write_text(f"palavras: {contar_palavras(texto)}\n", encoding="utf-8")
    return CAMINHO_RESUMO
