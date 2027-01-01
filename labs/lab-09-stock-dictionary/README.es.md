# Laboratorio 09

Lección 9 del curso 'Python Basics for Beginners' (Fundamentos de Python para principiantes). Unos 7 minutos. Trabaja en esta carpeta y ejecuta la comprobación desde la raíz del playground (la carpeta que contiene `checks/`). Nada aquí usa red, paquetes ni datos de personas reales: la panadería ficticia Copperleaf Bakery y todos los números son inventados.

## Tarea

Archivo inicial: `stock.py` (el propio archivo indica las líneas exactas que debes imprimir).

1. Escribe `parse_menu` con `splitlines()` y `rsplit(",", 1)`.
2. Escribe las funciones de inventario con `stock.get(name, 0)`.
3. Usa `set()` para los sabores únicos. Ejecuta `python labs/lab-09-stock-dictionary/stock.py` para ver tu menú.
4. Rómpelo a propósito: Lee `stock["tart"]` de un artículo que no existe y lee el KeyError. Luego usa `.get`.
5. Compruébalo: `python -m checks lab-09`.

## Resultado esperado

La comprobación imprime `PASS lab-09`. Si falla, nombra la primera línea o llamada que difiere y da una pista.

La respuesta de referencia está en `solutions/lab-09-stock-dictionary/`: ábrela solo después de aprobar, o tras dos intentos honestos.
