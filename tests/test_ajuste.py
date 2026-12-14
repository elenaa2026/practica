"""Pruebas del módulo ajuste (ejercicio 8.4)."""

from pathlib import Path

import numpy as np
import pytest

from t08_paquete.ajuste import ajuste_polinomico, cargar_datos, estimar_g

RUTA = Path(__file__).resolve().parents[1] / "datos" / "pendulo.csv"


def test_cargar_datos():
    longitudes, periodos = cargar_datos(RUTA)
    assert longitudes.shape == periodos.shape == (11,)
    assert longitudes[0] == pytest.approx(0.2)
    assert periodos[-1] == pytest.approx(2.194)


def test_ajuste_exacto_recta():
    coefs, ecm = ajuste_polinomico(np.array([0, 1, 2, 3]), np.array([1, 3, 5, 7]), 1)
    assert np.allclose(coefs, [2, 1])
    assert ecm == pytest.approx(0, abs=1e-12)


def test_ajuste_parabola():
    x = np.linspace(-1, 1, 21)
    coefs, ecm = ajuste_polinomico(x, 3 * x**2 - x + 2, 2)
    assert np.allclose(coefs, [3, -1, 2])
    assert ecm == pytest.approx(0, abs=1e-12)


def test_ajuste_devuelve_float():
    _, ecm = ajuste_polinomico(np.array([0.0, 1.0, 2.0]), np.array([0.0, 1.0, 0.0]), 1)
    assert isinstance(ecm, float)
    assert ecm == pytest.approx(np.sqrt(2) / 3)


@pytest.mark.parametrize(
    "x, y, grado",
    [
        (np.arange(3), np.arange(4), 1),  # longitudes distintas
        (np.arange(3), np.arange(3), -1),  # grado negativo
        (np.arange(3), np.arange(3), 3),  # pocos puntos para el grado
    ],
)
def test_ajuste_precondiciones(x, y, grado):
    with pytest.raises(ValueError):
        ajuste_polinomico(x, y, grado)


def test_linealizar_mejora_el_ajuste():
    longitudes, periodos = cargar_datos(RUTA)
    _, ecm_t = ajuste_polinomico(longitudes, periodos, 1)
    _, ecm_t2 = ajuste_polinomico(longitudes, periodos**2, 1)
    assert ecm_t2 < ecm_t / 4


def test_estimar_g():
    assert estimar_g(*cargar_datos(RUTA)) == pytest.approx(9.797, abs=1e-3)


def test_estimar_g_datos_exactos():
    longitudes = np.array([0.25, 0.5, 1.0, 2.0])
    periodos = 2 * np.pi * np.sqrt(longitudes / 9.81)
    assert estimar_g(longitudes, periodos) == pytest.approx(9.81)
