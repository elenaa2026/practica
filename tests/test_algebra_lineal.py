"""Pruebas del módulo algebra_lineal (ejercicio 8.3)."""

import numpy as np
import pytest

from t08_paquete.algebra_lineal import (
    distribucion_estacionaria,
    es_estocastica,
    resolver,
)

TIEMPO = np.array([[0.9, 0.5], [0.1, 0.5]])
TRES_ESTADOS = np.array([[0.8, 0.3, 0.2], [0.15, 0.6, 0.3], [0.05, 0.1, 0.5]])


def test_resolver_2x2():
    x = resolver(np.array([[2.0, 1.0], [1.0, 3.0]]), np.array([3.0, 5.0]))
    assert np.allclose(x, [0.8, 1.4])


def test_resolver_cumple_el_sistema():
    rng = np.random.default_rng(0)
    A = rng.normal(size=(5, 5))
    b = rng.normal(size=5)
    assert np.allclose(A @ resolver(A, b), b)


def test_resolver_acepta_listas():
    assert np.allclose(resolver([[1, 0], [0, 2]], [3, 4]), [3, 2])


@pytest.mark.parametrize(
    "A, b",
    [
        (np.ones((2, 3)), np.ones(2)),  # no cuadrada
        (np.eye(3), np.ones(2)),  # b de longitud incorrecta
        (np.array([[1.0, 2.0], [2.0, 4.0]]), np.ones(2)),  # singular
    ],
)
def test_resolver_precondiciones(A, b):
    with pytest.raises(ValueError):
        resolver(A, b)


def test_es_estocastica():
    assert es_estocastica(TIEMPO) is True
    assert es_estocastica(TRES_ESTADOS)
    assert es_estocastica(np.eye(3))


@pytest.mark.parametrize(
    "P",
    [
        np.array([[0.5, 0.5], [0.6, 0.5]]),  # una columna no suma 1
        np.array([[1.2, 0.0], [-0.2, 1.0]]),  # elemento negativo
        np.array([[0.5, 0.5, 0.5], [0.5, 0.5, 0.5]]),  # no cuadrada
        TIEMPO.T,  # estocástica por filas, no por columnas
    ],
)
def test_no_es_estocastica(P):
    assert es_estocastica(P) is False


def test_estacionaria_dos_estados():
    assert np.allclose(distribucion_estacionaria(TIEMPO), [5 / 6, 1 / 6])


def test_estacionaria_tres_estados():
    p = distribucion_estacionaria(TRES_ESTADOS)
    assert np.allclose(p, [34 / 59, 18 / 59, 7 / 59])
    assert np.allclose(TRES_ESTADOS @ p, p)  # es un punto fijo
    assert np.isrealobj(p)


def test_estacionaria_precondicion():
    with pytest.raises(ValueError):
        distribucion_estacionaria(np.array([[0.5, 0.5], [0.6, 0.5]]))
