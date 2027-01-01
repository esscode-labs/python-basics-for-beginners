# Laboratorio 12

Lección 12 del curso 'Python Basics for Beginners' (Fundamentos de Python para principiantes). Unos 6 minutos. Trabaja en esta carpeta y ejecuta la comprobación desde la raíz del playground (la carpeta que contiene `checks/`). Nada aquí usa red, paquetes ni datos de personas reales: la panadería ficticia Copperleaf Bakery y todos los números son inventados.

## Tarea

Archivo inicial: `stock_counter.py` (el propio archivo indica las líneas exactas que debes imprimir).

1. El archivo funciona pero es difícil de leer. No cambies lo que imprime.
2. Arregla un punto de la lista a la vez: docstrings, nombres, funciones cortas, la guarda `__main__`, largo de línea.
3. Ejecuta `python -m checks lab-12` después de cada cambio; los casos de comportamiento deben seguir pasando.
4. Rómpelo a propósito: Cambia el nombre de una variable y olvida cambiarlo en todos lados. Lee el NameError y corrígelo.
5. Compruébalo: `python -m checks lab-12`.

## La lista de control

1. Un docstring al principio del archivo.
2. Ningún nombre de una sola letra.
3. Un docstring en cada función.
4. Al menos 3 funciones, ninguna de más de 25 líneas.
5. El inicio protegido con `if __name__ == "__main__":`.
6. Ninguna línea de más de 100 caracteres.

## Resultado esperado

La comprobación imprime `PASS lab-12`. Si falla, nombra la primera línea o llamada que difiere y da una pista.

La respuesta de referencia está en `solutions/lab-12-style-pass/`: ábrela solo después de aprobar, o tras dos intentos honestos.
