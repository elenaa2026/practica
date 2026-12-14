import marimo

__generated_with = "0.16.5"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _():
    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    from matplotlib.figure import Figure

    return Figure, mo, np, plt


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    # Ejercicios del Tema 8 — Ecosistema Científico de Python (8.1 y 8.2)

    En cada ejercicio hay una celda con el **esqueleto de las funciones** (nombre,
    parámetros y anotaciones de tipo, con `pass` en el cuerpo) y, debajo, una celda con
    ejemplos y la salida esperada (indicada en los comentarios).

    Reglas (las mismas de los temas anteriores):

    - cada función debe tener docstring y anotaciones de tipo;
    - si no se cumple una precondición, se lanza `ValueError` con un mensaje descriptivo;
    - en este tema, además, **no se usan bucles `for` ni `while` para recorrer los
      elementos de un arreglo**: las operaciones se escriben de forma vectorizada.

    La primera celda del notebook ya importa `numpy` (como `np`), `matplotlib.pyplot`
    (como `plt`), la clase `Figure` (para las anotaciones de tipo) y `marimo`.
    **No vuelvas a importarlos en otra celda**: Marimo no permite que dos celdas definan
    el mismo nombre.
    """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    ## Ejercicio 8.1: vectorización con NumPy

    **8.1.1** `sumas_leibniz(n)`: devuelve un arreglo de longitud `n` con las sumas
    parciales $S_1, S_2, \ldots, S_n$ de la serie de Leibniz,

    $$S_m = 4 \sum_{k=0}^{m-1} \frac{(-1)^k}{2k + 1} = 4\left(1 - \frac13 + \frac15 - \cdots\right),$$

    que converge a $\pi$. Construye con `np.arange` el arreglo de los términos y obtén
    todas las sumas parciales a la vez con `np.cumsum`. Precondición: `n >= 1`.

    **8.1.2** `paseos_aleatorios(n_paseos, n_pasos, semilla)`: simula `n_paseos`
    **paseos aleatorios** en la recta. Cada paseo empieza en 0 y en cada paso avanza
    $+1$ o $-1$ con la misma probabilidad. Devuelve una matriz de enteros de forma
    `(n_paseos, n_pasos + 1)`: la fila `i` contiene las posiciones del paseo `i`
    (empezando por el 0 inicial). Para que los resultados sean reproducibles, genera
    **todos** los pasos con una sola llamada:

    ```python
    rng = np.random.default_rng(semilla)
    pasos = rng.choice([-1, 1], size=(n_paseos, n_pasos))
    ```

    y obtén las posiciones con `np.cumsum` a lo largo del eje adecuado. Para añadir la
    columna inicial de ceros, puedes usar `np.hstack` o `np.zeros` y asignación por
    *slicing*. Precondiciones: `n_paseos >= 1` y `n_pasos >= 1`.
    """
    )
    return


@app.cell
def _(np):
    def sumas_leibniz(n: int) -> np.ndarray:
        pass

    def paseos_aleatorios(n_paseos: int, n_pasos: int, semilla: int) -> np.ndarray:
        pass

    return paseos_aleatorios, sumas_leibniz


@app.cell
def _(np, paseos_aleatorios, sumas_leibniz):
    print(sumas_leibniz(5))
    # [4.         2.66666667 3.46666667 2.8952381  3.33968254]

    s = sumas_leibniz(1000)
    print(s[-1], abs(s[-1] - np.pi))    # 3.140592653839794 0.000999999749998981

    print(paseos_aleatorios(3, 10, 23200))
    # [[ 0  1  0 -1  0 -1  0  1  2  1  2]
    #  [ 0 -1 -2 -1 -2 -1  0  1  0  1  0]
    #  [ 0  1  2  3  2  1  2  3  2  3  2]]

    P = paseos_aleatorios(2000, 100, 1)
    finales = P[:, -1]
    print(P.shape, finales.mean(), (finales**2).mean())   # (2000, 101) -0.189 104.81
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    /// admonition | Conexión matemática

    Con 1000 términos, la serie de Leibniz solo da tres cifras
    de $\pi$: el error de $S_m$ es aproximadamente $1/m$, así que cada cifra correcta
    adicional exige multiplicar por 10 el número de términos. Es una serie que converge
    **muy lentamente**.

    En el paseo aleatorio, la posición final $X_n$ es una suma de $n$ pasos
    independientes de media 0 y varianza 1, así que $E[X_n] = 0$ y $E[X_n^2] = n$. Los
    2000 paseos de 100 pasos del ejemplo lo confirman: la media de las posiciones
    finales es casi 0 y la media de sus cuadrados, casi 100. La distancia típica al
    origen después de $n$ pasos no es $n$, sino $\sqrt{n}$.
    ///
    """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    ## Ejercicio 8.2: figuras con Matplotlib

    Las dos funciones de este ejercicio **construyen y devuelven** una figura
    (`Figure`) con dos paneles, creada con `fig, (ax1, ax2) = plt.subplots(1, 2, ...)`.
    No llaman a `plt.show()`: en Marimo, una figura que es la última expresión de una
    celda se muestra debajo de ella. Cada panel debe tener **título**, **nombre en los
    dos ejes** y, si tiene más de una curva, **leyenda**.

    **8.2.1** `figura_leibniz(n)`: usa `sumas_leibniz` del ejercicio 8.1.

    - Panel izquierdo: las sumas parciales $S_m$ frente a $m = 1, \ldots, n$, con
      puntos unidos por líneas, y una línea horizontal discontinua en $y = \pi$
      (`ax.axhline`). Se ve cómo las sumas oscilan alrededor de $\pi$.
    - Panel derecho, en **escala log-log** (`ax.loglog`): el error $|S_m - \pi|$ y,
      como referencia, la curva $1/m$ con línea discontinua. Las dos deben aparecer
      prácticamente superpuestas: una recta de pendiente $-1$.

    Precondición: `n >= 1` (la comprueba `sumas_leibniz`).

    **8.2.2** `figura_paseos(paseos, k)`: recibe una matriz como la que devuelve
    `paseos_aleatorios`.

    - Panel izquierdo: las trayectorias de los `k` primeros paseos (o de todos, si hay
      menos de `k`), es decir, la posición frente al número de paso. Usa líneas finas
      (`linewidth=0.8`).
    - Panel derecho: el **histograma** de las posiciones finales de **todos** los
      paseos, con una línea vertical discontinua en su media. Cuidado con los
      intervalos: después de $n$ pasos, la posición tiene la misma paridad que $n$
      (con 100 pasos, solo hay posiciones pares). Si usas `bins=30`, algunos
      intervalos contienen dos valores posibles y otros uno, y el histograma sale con
      «dientes». Usa intervalos de anchura 2 centrados en esos valores:
      `bins=np.arange(finales.min() - 1, finales.max() + 2, 2)`.

    El parámetro `k` tiene el valor por defecto 20. Precondición: `k >= 1`.
    """
    )
    return


@app.cell
def _(Figure, np, plt, sumas_leibniz):
    def figura_leibniz(n: int) -> Figure:
        pass

    def figura_paseos(paseos: np.ndarray, k: int = 20) -> Figure:
        pass

    return figura_leibniz, figura_paseos


@app.cell
def _(figura_leibniz):
    figura_leibniz(200)
    return


@app.cell
def _(figura_paseos, paseos_aleatorios):
    figura_paseos(paseos_aleatorios(2000, 100, 1))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    /// tip | Comprueba tus figuras

    En la figura de Leibniz, el error y la referencia $1/m$
    deben ser casi la misma recta. En la de los paseos, el histograma debe tener forma
    de campana centrada en 0, con casi todas las posiciones finales entre $-30$ y $30$
    (unas tres veces $\sqrt{100} = 10$): es el **teorema central del límite** en acción.
    ///
    """
    )
    return


if __name__ == "__main__":
    app.run()
