import pytest
from src.utils import saudar_usuario, somar_numeros


def test_saudar_usuario_nome():
    assert "Filipe" in saudar_usuario("Filipe")


def test_saudar_usuario_sem_nome():
    assert "visitante" in saudar_usuario("")


@pytest.mark.parametrize("a,b,resultado", [
    (1, 2, 3),
    (2.5, 3.5, 6.0),
    ("4", "5", 9.0),
])
def test_somar_numeros_sucesso(a, b, resultado):
    assert somar_numeros(a, b) == pytest.approx(resultado)


def test_somar_numeros_erro():
    with pytest.raises(ValueError):
        somar_numeros("abc", 2)
