# Mediciones de pingüinos del archipiélago de Palmer

Proyecto individual de Daniel Alejandro Patiño Farías.

El objetivo es comparar las medidas corporales de tres especies por isla y año. El almacén contiene 344 observaciones de campo entre 2007 y 2009. Cada fila de hecho_medicion corresponde a una fila del CSV. Las dimensiones son especie, isla y periodo. La masa está en gramos y las medidas del pico y la aleta en milímetros.

## Abrir o reconstruir

Descarga palmer.sqlite y ábrelo con DB Browser for SQLite. El archivo ya contiene los datos. Para reconstruirlo descarga el repositorio completo y ejecuta `python construir.py` (en Windows también puedes usar `py construir.py`). Solo requiere Python 3. El programa lee el CSV incluido, conserva los valores ausentes como NULL y compara cada observación recuperada con su fila de origen antes de reemplazar la base.

## Procedencia

Los datos fueron recogidos por Kristen Gorman y el programa Palmer Station LTER. Se usa la versión simplificada del paquete palmerpenguins de Allison Horst, Alison Hill y Kristen Gorman. El CSV se conserva tal como se publicó. La columna fila_csv cuenta el encabezado como línea 1 y permite rastrear cada medición.

- [CSV original en la revisión utilizada](https://github.com/allisonhorst/palmerpenguins/blob/8957207b78d6ccd1b4654a9dd9c9041b657478ab/inst/extdata/penguins.csv)
- [Documentación y referencias de los datos](https://allisonhorst.github.io/palmerpenguins/)
- [Artículo de Gorman, Williams y Fraser (2014)](https://doi.org/10.1371/journal.pone.0090081)

Se utilizó IA generativa como apoyo para localizar la fuente y preparar la carga y verificación de los datos.
