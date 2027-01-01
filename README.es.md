# Python Basics for Beginners: playground

Para usar con el curso. Datos sintéticos y una panadería de barrio ficticia (Copperleaf Bakery); nada aquí es una empresa, un cliente o un precio real. Última revisión: enero de 2027.

Repositorio de práctica del curso: doce laboratorios pequeños y dos proyectos pequeños, todo en Python puro y solo con la biblioteca estándar. Cada laboratorio corre **sin conexión**: sin red, sin paquetes, sin claves. Un script de comprobación ejecuta tu programa con entrada preparada, compara lo que imprime y da una pista cuando difiere. pytest aparece en este repositorio solo para probar el propio comprobador; el primer `assert` que escribes está en la lección 8.

## Empieza en 3 pasos

**GitHub Codespaces**
1. Pulsa "Use this template" y luego "Open in a codespace".
2. Espera a que se construya el contenedor.
3. En la terminal ejecuta `python -m checks all`. Debes ver 12 líneas que empiezan con FAIL: los laboratorios aún no están hechos. Ese es el punto de partida.

**En local (Python 3.12 o más reciente)**
1. Clona el repositorio y abre la carpeta en una terminal.
2. `python -m venv .venv`, actívalo y luego `pip install -r requirements.txt`.
3. Ejecuta `python -m checks all`.

## ¿No sabes por dónde empezar?

Haz el cuestionario de nivel al inicio del curso (10 preguntas). 8 o más: salta a la parte 2 (`python-projects-and-tools`). De 5 a 7: repasa rápido las secciones 1 y 2 y empieza en la sección 3. Menos de 5: empieza aquí. Los umbrales son una primera estimación, no una promesa.

## Cómo funciona

- `labs/lab-NN-slug/`: una carpeta por lección con un README (inglés y español) y el archivo inicial. Los comandos se ejecutan desde esta carpeta raíz.
- `solutions/`: las soluciones de referencia. Ábrelas solo después de intentarlo.
- `data/menu.txt`: el menú de ejemplo. `labs/lab-09-stock-dictionary/menu.txt` es una copia idéntica byte a byte que vigila una prueba.
- `checks/`: `python -m checks lab-03` imprime PASS o FAIL con una pista. `python -m checks all` revisa todos los laboratorios. `python -m checks capstone` califica el Proyecto B en tres dimensiones (comportamiento, robustez, estilo), cada una sobre 100. Añade `--solutions` para hacer lo mismo con las soluciones de referencia.
- `tests/`: `pytest -q` prueba el propio repositorio: los archivos iniciales fallan con una pista, las soluciones pasan y el proyecto final da 100/100/100 a la solución.

Las reglas que usan las comprobaciones (mensajes exactos, horas límite, la lista de legibilidad) son reglas del curso que puedes probar; son decisiones didácticas, no estándares.

## Laboratorios

| Lab | Lección | Carpeta | Tú escribes |
|---|---|---|---|
| 01 | 1 | `labs/lab-01-hello-and-venv/` | `hello.py` |
| 02 | 2 | `labs/lab-02-price-tags/` | `price_tags.py` |
| 03 | 3 | `labs/lab-03-receipt-line/` | `receipt.py` |
| 04 | 4 | `labs/lab-04-opening-hours/` | `opening_hours.py` |
| 05 | 5 | `labs/lab-05-count-the-rolls/` | `count_rolls.py` |
| 06 | 6 | `labs/lab-06-tip-splitter/` | `tip_splitter.py` |
| 07 | 7 | `labs/lab-07-project-a/` | `order_quiz.py` |
| 08 | 8 | `labs/lab-08-small-functions/` | `small_functions.py` |
| 09 | 9 | `labs/lab-09-stock-dictionary/` | `stock.py` |
| 10 | 10 | `labs/lab-10-read-the-traceback/` | `safe_numbers.py` |
| 11 | 11 | `labs/lab-11-project-b/` | `stock_counter.py` |
| 12 | 12 | `labs/lab-12-style-pass/` | `stock_counter.py` |
