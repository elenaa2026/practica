# ajuste.py
"""Ajuste por mínimos cuadrados: el péndulo simple (ejercicio 8.4)."""

from pathlib import Path

import numpy as np


def cargar_datos(ruta: Path | str) -> tuple[np.ndarray, np.ndarray]:
    """Lee un CSV de dos columnas numéricas y devuelve las dos columnas (8.4.1)."""
    pass


def ajuste_polinomico(
    x: np.ndarray, y: np.ndarray, grado: int
) -> tuple[np.ndarray, float]:
    """Coeficientes del ajuste por mínimos cuadrados y raíz del ECM (8.4.2)."""
    pass


def estimar_g(longitudes: np.ndarray, periodos: np.ndarray) -> float:
    """Estimación de la gravedad a partir de medidas de un péndulo (8.4.3)."""
    pass
