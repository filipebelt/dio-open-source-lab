"""Funções utilitárias simples para o lab de Open Source da DIO."""


def saudar_usuario(nome: str) -> str:
    """Retorna uma saudação personalizada."""
    if not nome:
        nome = "visitante"
    return f"Olá, {nome}! Bem-vindo ao projeto Open Source da DIO."


def somar_numeros(a: float, b: float) -> float:
    """Retorna a soma de dois números.

    Levanta ValueError se algum parâmetro não for numérico.
    """
    try:
        return float(a) + float(b)
    except (TypeError, ValueError) as exc:
        raise ValueError("Os parâmetros precisam ser números.") from exc
