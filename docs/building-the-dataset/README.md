# Construir el conjunto de datos

El proyecto parte de una tabla, `data/idealista18_listings.parquet`: todos los anuncios de venta de 2018 de Madrid, Barcelona y Valencia en idealista18, uno por fila. [`build_dataset.py`](../../build_dataset.py) la construye a partir de su fuente pública con un solo comando, como un pipeline **ETL** (*extract, transform, load*: extraer, transformar, cargar): una tarea de ingeniería de datos más que de aprendizaje automático, y el paso del que depende todo proyecto de aprendizaje automático. Estos dos notebooks ejecutan el mismo pipeline paso a paso, y explican y comprueban cada uno; usar la tabla no los requiere. La tabla no se guarda en el repositorio: ejecutar el script, o los notebooks, la reconstruye.

| Notebook | Qué cubre |
| --- | --- |
| [idealista18 y el formato .rda](source_and_rda_format.ipynb) | De dónde vienen los datos, su licencia y su anonimización; qué es un archivo `.rda`, byte a byte; leer objetos de R desde Python, incluidos los objetos espaciales (`sf`) y las codificaciones de texto |
| [Un pipeline ETL para idealista18](etl_pipeline.ipynb) | Extraer las tres ciudades; comprobar la fuente con su documentación; nombres descriptivos y tipos explícitos; descodificar columnas codificadas; enriquecimiento con el barrio de cada anuncio (una unión de punto en polígono); recalcular las distancias de la propia fuente; un informe de calidad de los datos; cargar en Parquet |

## Dónde termina el ETL y empieza el modelado

El ETL se detiene en una línea: un paso le pertenece solo si no aprende nada de los datos y no depende de cómo se dividirán para un modelo. Todo lo que se ajusta a los datos (una mediana, una lista de categorías, un clúster) se ajusta después, solo con los datos de entrenamiento, dentro del pipeline del modelo; la tabla es la misma para todos los usuarios, y cada modelo construye lo que necesita a partir de ella. El mismo criterio, aplicado a cada paso habitual de preparación: [Dónde termina la preparación de datos y empieza el modelado](https://github.com/avidaldo/ai/blob/main/saa/data-preparation/where_preparation_ends.ipynb).

Aquí es donde caen los pasos de este proyecto:

| Paso | A dónde pertenece | En este proyecto |
| --- | --- | --- |
| Extracción, nombres descriptivos, tipos, columnas descodificadas, una tabla para tres ciudades | ETL: el pipeline | `.rda` → DataFrame; se elimina la columna redundante `geometry`; enteros que admiten nulos |
| Reglas de calidad de los datos | El ETL *informa* de ellas y conserva todas las filas; el modelado decide qué hacer | precios redondeados a 1.000 €; años de construcción posteriores a 2018. El informe viaja con la tabla; si un año de construcción 2291 se convierte en un valor ausente es una decisión de modelado |
| Enriquecimiento con datos de referencia fijos | ETL: el pipeline | el barrio de cada anuncio; las distancias al centro y al metro, recalculadas y comparadas con las de la fuente |
| Imputación, escalado, codificación | modelado, ajustado con los datos de entrenamiento | rellenar un año de construcción ausente; codificar el barrio en *one-hot* |
| Características ajustadas a los datos | modelado, ajustado con los datos de entrenamiento | clústeres de coordenadas; el precio medio de un barrio |
| Características construidas con *los precios de otros anuncios* | modelado, con el máximo cuidado: el mayor riesgo de fuga de datos (*data leakage*), y el orden temporal también importa | el precio medio por m² de los anuncios cercanos |
| Transformar el objetivo | modelado | el logaritmo del precio |

**Las distancias a lugares de referencia muestran dónde se detiene la armonización.** Calcular la distancia de un anuncio a la calle principal de su ciudad es enriquecimiento, así que es ETL. Las tres ciudades la miden a tres calles distintas, por lo que la tabla conserva tres columnas, `dist_castellana_km`, `dist_diagonal_km` y `dist_blasco_km`, cada una vacía fuera de su ciudad. Fusionarlas en una columna «distancia al lugar de referencia» parecería armonizar, pero ocultaría una diferencia de significado. Si un modelo entrenado en una ciudad puede usar el lugar de referencia de otra es una pregunta de modelado, no del ETL.

## Construir la tabla

Con las dependencias de [`requirements.txt`](../../requirements.txt) instaladas, desde la raíz del repositorio:

```bash
python build_dataset.py
```

La primera ejecución descarga los archivos de origen, unos 14 MB, lo que puede tardar unos minutos; las siguientes los reutilizan y tardan menos de un minuto. El script va mostrando qué hace cada paso del pipeline. Con [uv](https://docs.astral.sh/uv/), `uv run --with-requirements requirements.txt python build_dataset.py` lo ejecuta sin instalar nada antes, en un entorno temporal con esos paquetes.

Todo se escribe en `data/`, que no se versiona: los conjuntos de datos se reconstruyen, nunca se incluyen en un commit.

| Archivo | Qué contiene |
| --- | --- |
| `data/raw_rda/*.rda` | los archivos de origen, descargados una vez y conservados para la siguiente ejecución |
| `data/idealista18_listings.parquet` | la tabla: todos los anuncios de las tres ciudades |
| `data/idealista18_quality_report.csv` | cuántas filas incumplen cada regla de calidad |

Los notebooks ejecutan el mismo pipeline y escriben los mismos archivos, con la misma tabla. Para seguirlo paso a paso, ábrelos en orden y ejecuta todas sus celdas: el segundo usa lo que descargó el primero.

## Licencia

idealista18 se publica con la [Open Database License (ODbL) v1.0](https://opendatacommons.org/licenses/odbl/1-0/). Cualquier tabla derivada de él y usada en público debe ofrecerse con la misma licencia, con esta cita: Rey-Blanco, D., Arbués, P., López, F. & Páez, A. (2024). A geo-referenced micro-data set of real estate listings for Spain's three largest cities. *Environment and Planning B: Urban Analytics and City Science*. https://doi.org/10.1177/23998083241242844.
