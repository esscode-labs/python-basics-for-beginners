# Laboratorio 10

Lección 10 del curso 'Python Basics for Beginners' (Fundamentos de Python para principiantes). Unos 7 minutos. Trabaja en esta carpeta y ejecuta la comprobación desde la raíz del playground (la carpeta que contiene `checks/`). Nada aquí usa red, paquetes ni datos de personas reales: la panadería ficticia Copperleaf Bakery y todos los números son inventados.

## Tarea

Archivo inicial: `safe_numbers.py` (el propio archivo indica las líneas exactas que debes imprimir).

1. Lee el traceback de abajo y completa `traceback-notes.txt` (el nombre del error y el número de la línea que falló).
2. Escribe las tres funciones con `try` / `except`, capturando solo el error que esperas.
3. Lanza `ValueError` con el mensaje exacto del archivo.
4. Rómpelo a propósito: Cambia `except ValueError` por un `except:` vacío y pruébalo con `Ctrl+C` en un archivo de prueba. Mira por qué capturar todo es mala costumbre y deshazlo.
5. Compruébalo: `python -m checks lab-10`.

## El traceback

```
Traceback (most recent call last):
  File "shift_report.py", line 14, in <module>
    print(first_two(trays))
  File "shift_report.py", line 8, in first_two
    return trays[0] + trays[1]
IndexError: list index out of range
```

## Resultado esperado

La comprobación imprime `PASS lab-10`. Si falla, nombra la primera línea o llamada que difiere y da una pista.

La respuesta de referencia está en `solutions/lab-10-read-the-traceback/`: ábrela solo después de aprobar, o tras dos intentos honestos.
