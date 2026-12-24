"""Informa onde o código está rodando."""

import os


def ambiente() -> str:
    """Devolve "ci" se a variável CI existe e não está vazia; senão, "local"."""
    return "ci" if os.environ.get("CI") else "local"
