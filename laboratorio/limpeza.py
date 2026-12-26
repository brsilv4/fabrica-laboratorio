"""Limpeza de arquivos."""

import os


def apagar_vazios(pasta):
    """Apaga os arquivos vazios diretamente em `pasta` e devolve os nomes."""
    with os.scandir(pasta) as entradas:
        vazios = sorted(
            (
                entrada
                for entrada in entradas
                if entrada.is_file(follow_symlinks=False)
                and entrada.stat(follow_symlinks=False).st_size == 0
            ),
            key=lambda entrada: entrada.name,
        )
    for entrada in vazios:
        os.remove(entrada.path)
    return [entrada.name for entrada in vazios]
