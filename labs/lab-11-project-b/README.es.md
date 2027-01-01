# Laboratorio 11

Lección 11 del curso 'Python Basics for Beginners' (Fundamentos de Python para principiantes). Unos 6 minutos. Trabaja en esta carpeta y ejecuta la comprobación desde la raíz del playground (la carpeta que contiene `checks/`). Nada aquí usa red, paquetes ni datos de personas reales: la panadería ficticia Copperleaf Bakery y todos los números son inventados.

## Tarea

Archivo inicial: `stock_counter.py` (el propio archivo indica las líneas exactas que debes imprimir).

1. Lee la lista de comandos de abajo y construye el contador en pasos pequeños.
2. Comandos: `add <name> <quantity>`, `remove <name> <quantity>`, `report`, `quit`. Los nombres se guardan en minúsculas.
3. Rechaza la entrada incorrecta con una línea `Error: ...` y sigue. Ejecuta `python -m checks lab-11` y luego `python -m checks capstone`.
4. Rómpelo a propósito: Escribe `add bun lots` y `remove cake 1` a propósito y asegúrate de que el programa nunca se caiga.
5. Compruébalo: `python -m checks lab-11`.

## Mensajes

- `add croissant 12` imprime `Added 12 croissant. Now 12.`
- `remove croissant 5` imprime `Removed 5 croissant. Now 7.` Un artículo que llega a 0 se quita del inventario.
- `report` imprime una línea `name: quantity` por artículo, ordenada por nombre, y luego `Total: N`; un inventario vacío imprime `Stock is empty.`
- `quit` imprime `Bye.` y termina; el fin de la entrada también termina, sin mensaje. Las líneas en blanco se ignoran.
- Errores: `Error: unknown command "sell"`, `Error: usage: add <name> <quantity>`, `Error: quantity must be a whole number above zero`, `Error: unknown item cake`, `Error: not enough bun (have 3, asked 5)`.

La comprobación usa más casos que los de esta lista. Piensa en los tuyos antes de ejecutarla.

## Resultado esperado

La comprobación imprime `PASS lab-11`. Si falla, nombra la primera línea o llamada que difiere y da una pista.

La respuesta de referencia está en `solutions/lab-11-project-b/`: ábrela solo después de aprobar, o tras dos intentos honestos.
