"""Limpeza de arquivos."""

import os


def apagar_vazios(pasta):
    """Apaga os arquivos vazios diretamente na pasta e devolve seus nomes em ordem."""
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
