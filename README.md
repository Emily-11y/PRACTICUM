# PRÁCTICUM 1.1 — Análisis y modelado de datos de películas

## 1. Descripción del proyecto

Proyecto integrador de las asignaturas **Fundamentos de Base de Datos** y **Programación Funcional y Reactiva** de la Universidad Técnica Particular de Loja (UTPL).

Se trabaja con el archivo `pi_movies_complete.csv`, que contiene metadatos de películas, géneros, compañías productoras, países, idiomas, reparto, equipo técnico, palabras clave y valoraciones de usuarios.

El proyecto contempla el diagnóstico de los datos, identificación de problemas de calidad, reconstrucción y consolidación de registros, análisis de estructuras anidadas, modelado de bases de datos y desarrollo de reglas de validación.

## 2. Tecnologías utilizadas

- **Python:** análisis, reconstrucción y validación del CSV.
- **pandas:** manipulación y exploración de datos.
- **JupyterLab:** documentación ejecutable del análisis de JSON.
- **Scala 3:** implementación de reglas mediante programación funcional.
- **Scala CLI:** compilación y ejecución del código Scala.
- **dbdiagram.io:** apoyo para el modelado relacional.
- **Git y GitHub:** control de versiones y publicación del proyecto.

## 3. Descripción del dataset

Archivo original: `pi_movies_complete.csv`.

Resultados obtenidos durante el diagnóstico y procesamiento:

| Característica | Resultado |
|---|---:|
| Columnas originales | 28 |
| Registros inicialmente interpretados | 3.497 |
| Registros lógicos reconstruidos | 3.487 |
| Películas con ID único | 3.409 |
| Registros duplicados equivalentes excluidos | 78 |
| Películas con registros fragmentados | 7 |

El archivo original se conserva sin modificaciones. Las transformaciones producen archivos intermedios y procesados independientes.

Los CSV de gran tamaño no se publican mediante Git convencional.

## 4. Organización del repositorio

- `scripts/`: scripts de diagnóstico, reconstrucción y consolidación.
- `scripts/pfr01/`: reglas de limpieza y validación en Python.
- `tests/`: pruebas de las funciones Python.
- `notebooks/`: cuaderno Jupyter correspondiente a BD-03.
- `scala/src/main/scala/`: implementación funcional en Scala.
- `scala/src/test/scala/`: pruebas automatizadas en Scala.
- `docs/`: informe académico y documentación del avance.

## 5. BD-03 — Análisis de estructuras anidadas

Se analizaron las columnas `keywords`, `cast`, `crew` y `ratings`, siguiendo las indicaciones del docente sobre la interpretación de JSON y literales de Python.

Se utilizaron:

- `ast.literal_eval()` para representaciones compatibles con literales de Python.
- `json.loads()` para estructuras JSON válidas.

El cuaderno `notebooks/BD03_analisis_JSON_peliculas.ipynb` contiene ejemplos y resultados obtenidos a partir de registros reales.

## 6. BD-05 — Modelo conceptual

Se desarrolló un modelo entidad-relación para representar películas, colecciones, géneros, compañías productoras, países, idiomas, palabras clave, personas, usuarios y valoraciones.

El diseño contempla las relaciones de participación en reparto y equipo técnico, así como las cardinalidades y supuestos identificados durante el análisis.

El modelo corresponde a una propuesta conceptual preliminar sujeta a retroalimentación y validación del docente.

## 7. PFR-01 — Reglas de limpieza y validación

Se implementaron funciones para:

1. Validar identificadores numéricos positivos.
2. Validar valores numéricos no negativos.
3. Validar fechas y distinguir valores ausentes.
4. Comprobar preliminarmente delimitadores de estructuras anidadas.

La implementación Scala utiliza conceptos de programación funcional como `Either`, `Option`, `Try`, coincidencia de patrones y `foldLeft`.

Se ejecutaron satisfactoriamente **15 comprobaciones automatizadas en Scala**.

La validación de delimitadores es preliminar y no sustituye un analizador completo de JSON.

### Ejecutar las pruebas Python

Desde la raíz del proyecto:

`python .\tests\test_reglas_limpieza.py`

### Ejecutar las pruebas Scala

`scala run .\scala\src\main\scala\ReglasLimpieza.scala .\scala\src\test\scala\ReglasLimpiezaTest.scala --main-class ejecutarPruebas`

Para ejecutar la validación de la muestra real es necesario disponer del archivo procesado en `data/processed/pi_movies_unicos.csv`.

## 8. Uso de inteligencia artificial

Se utilizó **ChatGPT de OpenAI** como herramienta de apoyo para explicar conceptos técnicos, proponer estructuras de código, desarrollar casos de prueba, revisar implementaciones y organizar la documentación académica.

Los resultados utilizados en el proyecto fueron contrastados mediante ejecuciones de Python y Scala. Las reglas, decisiones de tratamiento y propuestas de modelado requieren revisión por parte del equipo y, cuando corresponda, validación docente.

La inteligencia artificial se utilizó como herramienta de apoyo y no sustituye las verificaciones técnicas ni la responsabilidad académica de los participantes.

## 9. Estado del proyecto

**Avance del 30 de noviembre de 2026.**

Se incluyen el análisis inicial del dataset, el estudio de estructuras anidadas, el modelo conceptual preliminar y las reglas funcionales de validación.

Las actividades posteriores de implementación, carga y explotación de la base de datos se desarrollarán conforme a la planificación académica.