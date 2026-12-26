"""Limpeza de arquivos."""

import os
from pathlib import Path


def apagar_vazios(pasta):
    """Apaga os arquivos vazios diretamente na pasta e devolve seus nomes em ordem."""
    # Path tira a barra final, que faria islink olhar o destino do link.
    if Path(pasta).is_symlink():
        raise NotADirectoryError(f"a pasta é um link simbólico: {pasta}")
    apagados = []
    with os.scandir(pasta) as entradas:
        for entrada in entradas:
            if (
                entrada.is_file(follow_symlinks=False)
                and entrada.stat(follow_symlinks=False).st_size == 0
            ):
                os.remove(entrada.path)
                apagados.append(entrada.name)
    return sorted(apagados)
