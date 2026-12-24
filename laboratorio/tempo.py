"""Funções de tempo."""


def formatar_duracao(segundos: int) -> str:
    """Formata uma duração em segundos: 3661 vira "1h1min1s"."""
    if segundos < 0:
        raise ValueError("a duração não pode ser negativa")
    horas, resto = divmod(segundos, 3600)
    minutos, segs = divmod(resto, 60)
    partes = ((horas, "h"), (minutos, "min"), (segs, "s"))
    return "".join(f"{valor}{unidade}" for valor, unidade in partes if valor) or "0s"
