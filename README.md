# t08-ecosistema

Repositorio con los ejercicios del tema 8 ["Ecosistema Científico de Python"](https://uib-23200-programacion.github.io/website/es/contenido/tema8.html).

> [!WARNING]
> **Es OBLIGATORIO que leas los [ejercicios del tema 8](https://uib-23200-programacion.github.io/website/es/ejercicios/tema8.html) para conocer los enunciados completos**.

Este repositorio contiene:

- el notebook de Marimo `notebooks/ejer_t08_01-02_mo.py` con los ejercicios 8.1 y 8.2: el enunciado de cada ejercicio, el esqueleto de las funciones que debes programar y una celda de ejemplos (en el ejercicio 8.2, las figuras se muestran debajo de su celda);
- el paquete `t08_paquete` bajo la carpeta `src/`, con los módulos `algebra_lineal`, `ajuste` y `simbolico` (ejercicios 8.3 a 8.5). Cada módulo contiene el esqueleto de sus funciones: nombres, parámetros y anotaciones de tipo, con `pass` en el cuerpo;
- la carpeta `datos/`, con el fichero `pendulo.csv` (medidas **simuladas** de un péndulo) del ejercicio 8.4;
- la carpeta `tests/`, con pruebas de los ejercicios 8.3 a 8.5.

> [!IMPORTANT]
> **Lee las secciones a continuación para que puedas resolver correctamente los ejercicios en tu propio repositorio y Codespace**.

---

## 1. Crear tu propia copia del repositorio

Este repositorio es una **plantilla** ("Template repository") de GitHub. Eso significa que puedes crear tu propio repositorio, con tu propio historial y bajo tu propia cuenta, a partir de este, sin necesidad de hacer un fork.

1. En la página de este repositorio en GitHub, pulsa el botón verde **"Use this template"** (arriba a la derecha, junto a "Code").
2. Elige **"Create a new repository"**.
3. Selecciona tu cuenta personal como propietario ("Owner"), ponle un nombre a tu repositorio (**mantén `t08-ecosistema` preferiblemente**) y márcalo como **privado**.
4. Pulsa **"Create repository"**.

> No necesitas clonar nada en tu ordenador. Todo el trabajo se hace en un Codespace, como se explica a continuación.

---

## 2. Levantar un Codespace

1. Entra en **tu** repositorio (el que has creado en el paso anterior), no en la plantilla original.
2. Pulsa el botón verde **"Code"**.
3. Ve a la pestaña **"Codespaces"**.
4. Pulsa **"Create codespace on main"**.

GitHub construirá el contenedor definido en [.devcontainer/devcontainer.json](.devcontainer/devcontainer.json) e instalará automáticamente todas las dependencias del proyecto, incluidas NumPy, Matplotlib y SymPy (`uv sync`). La primera vez puede tardar uno o dos minutos. **Espera a que termine la instalación antes de abrir el notebook.**

---

## 3. Resolver los ejercicios

### Ejercicios 8.1 y 8.2 (notebook)

Abre [notebooks/ejer_t08_01-02_mo.py](notebooks/ejer_t08_01-02_mo.py) con Marimo. Si no se abre automáticamente en modo notebook, haz clic en el botón **"Open in Marimo"** de la parte superior derecha del editor. Como kernel, elige el Python del proyecto (la ruta que termina en `.venv/bin/python`).

### Ejercicios 8.3 a 8.5 (paquete `t08_paquete`)

Completa las funciones de [src/t08_paquete/algebra_lineal.py](src/t08_paquete/algebra_lineal.py), [src/t08_paquete/ajuste.py](src/t08_paquete/ajuste.py) y [src/t08_paquete/simbolico.py](src/t08_paquete/simbolico.py). **No cambies los nombres de las funciones ni de sus parámetros**: las pruebas dependen de ellos.

### Pruebas

Ejecuta las pruebas desde la terminal:

```bash
uv run pytest            # todas las pruebas
uv run pytest -v         # mostrando el nombre de cada prueba
```

**Mientras no implementes las funciones, las pruebas fallarán**, y la comprobación automática de GitHub (pestaña **"Actions"**) aparecerá en rojo ❌. Es lo esperado: a medida que completes los ejercicios, irán pasando, hasta que todo aparezca en verde ✅.

---

## 4. Guardar y subir tus cambios (`push`)

Desde VS Code (en el Codespace), sin usar la terminal:

1. Abre la pestaña **"Source Control"** de la barra lateral (icono de rama con un punto).
2. Escribe un mensaje breve describiendo qué has hecho (por ejemplo: `Implementado resolver`).
3. Pulsa **"Commit"** (el símbolo ✓).
4. Pulsa **"Sync Changes"** (o "Push") para subir el commit a tu repositorio en GitHub.

Si prefieres usar la terminal:

```bash
git add .
git commit -m "Implementado resolver"
git push
```

---

## 5. Terminar la ejecución del Codespace

**Esto es muy importante**: un Codespace que se deja abierto sigue consumiendo horas de cómputo aunque no estés trabajando en él, y la cuota mensual gratuita es limitada.

**Desde el Codespace:** abre la paleta de comandos con `F1` (o `Ctrl+Shift+P`) y escribe **"Stop Current Codespace"** → Enter.

**Desde la página del repositorio en GitHub:** pestaña **Code** → sección **Codespaces** → tres puntos **⋯** junto al Codespace activo → **Stop Codespace**.
