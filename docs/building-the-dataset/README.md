# Construcción del conjunto de datos

El proyecto parte de una tabla, `data/idealista18_listings.parquet`: contiene todos los anuncios de venta de 2018 de Madrid, Barcelona y Valencia incluidos en idealista18, uno por fila. [`build_dataset.py`](../../build_dataset.py) la construye desde la fuente pública con un único comando, mediante una canalización **ETL** (extracción, transformación y carga). Es una tarea de ingeniería de datos, no de aprendizaje automático, y un paso del que depende cualquier proyecto de aprendizaje automático. Estos dos notebooks recorren la misma canalización paso a paso y explican y comprueban cada fase. No hace falta abrirlos para utilizar la tabla. El repositorio no almacena la tabla: el script o los notebooks la vuelven a generar.

| Notebook | Contenido |
| --- | --- |
| [idealista18 y el formato .rda](source_and_rda_format.ipynb) | El origen, la licencia y la anonimización de los datos; qué contiene un archivo `.rda`, byte a byte; cómo leer objetos de R desde Python, incluidos los objetos espaciales (`sf`) y las codificaciones de texto |
| [Una canalización ETL para idealista18](etl_pipeline.ipynb) | Extracción de las tres ciudades; comprobación de la fuente frente a su documentación; nombres descriptivos y tipos explícitos; descodificación de columnas con códigos; asignación del barrio de cada anuncio (unión punto en polígono); recálculo de las distancias de origen; informe de calidad de datos; carga en Parquet |

## Dónde termina ETL y empieza el modelado

La canalización ETL termina en una regla: un paso pertenece a ETL solo si no aprende nada de los datos y no depende de cómo se dividirán para entrenar un modelo. Cualquier valor que se ajuste a los datos —una mediana, una lista de categorías o un clúster— se calcula después, solo con los datos de entrenamiento y dentro de la canalización del modelo. La tabla es la misma para todos los usuarios; cada modelo construye lo que necesita. El mismo criterio aplicado a otros pasos habituales de preparación se explica en [Dónde termina la preparación de datos y empieza el modelado](https://github.com/avidaldo/ai/blob/main/saa/data-preparation/where_preparation_ends.ipynb).

Así se clasifican los pasos de este proyecto:

| Paso | Dónde corresponde | En este proyecto |
| --- | --- | --- |
| Extracción, nombres descriptivos, tipos, columnas descodificadas y una tabla para las tres ciudades | ETL: la canalización | `.rda` → DataFrame; se elimina la columna redundante `geometry`; se usan enteros que admiten valores ausentes |
| Reglas de calidad de datos | ETL las informa y conserva todas las filas; el modelado decide qué hacer con ellas | precios redondeados a 1.000 €; años de construcción posteriores a 2018. El informe acompaña a la tabla; decidir si un año de construcción de 2291 se convierte en valor ausente corresponde al modelado |
| Enriquecimiento con datos de referencia fijos | ETL: la canalización | barrio de cada anuncio; distancias al centro y al metro, recalculadas y comparadas con las de la fuente |
| Imputación, escalado y codificación | modelado, ajustado con los datos de entrenamiento | completar un año de construcción ausente; codificación one-hot del barrio |
| Variables calculadas a partir de los datos | modelado, ajustado con los datos de entrenamiento | clústeres de coordenadas; precio medio de un barrio |
| Variables calculadas a partir de los precios de *otros anuncios* | modelado, con especial cuidado: tienen el mayor riesgo de fuga de información y el orden temporal también importa | precio medio por m² de los anuncios cercanos |
| Transformación del objetivo | modelado | logaritmo del precio |

**Las distancias a lugares de referencia muestran hasta dónde llega la armonización.** Calcular la distancia de un anuncio a la calle principal de su ciudad es un enriquecimiento y, por tanto, pertenece a ETL. Las tres ciudades miden la distancia a calles diferentes, así que la tabla conserva tres columnas: `dist_castellana_km`, `dist_diagonal_km` y `dist_blasco_km`. Cada una queda vacía fuera de su ciudad. Unirlas en una sola columna de «distancia al lugar de referencia» parecería armonizar los datos, pero ocultaría que las distancias representan cosas distintas. Decidir si un modelo entrenado en una ciudad puede usar la calle de referencia de otra es una cuestión de modelado, no de ETL.

## Construir la tabla

Con las dependencias de [`requirements.txt`](../../requirements.txt) instaladas, ejecuta desde la raíz del repositorio:

```bash
python build_dataset.py
```

La primera ejecución descarga los archivos de origen, unos 14 MB, y puede tardar unos minutos. Las siguientes reutilizan esos archivos y tardan menos de un minuto. El script informa de cada paso de la canalización. Con [uv](https://docs.astral.sh/uv/), `uv run --with-requirements requirements.txt python build_dataset.py` ejecuta el script en un entorno temporal con esas dependencias, sin instalarlas antes.

Todo se guarda en `data/`, que no se versiona: los conjuntos de datos se regeneran, no se suben al repositorio.

| Archivo | Contenido |
| --- | --- |
| `data/raw_rda/*.rda` | archivos de origen, descargados una vez y conservados para la siguiente ejecución |
| `data/idealista18_listings.parquet` | la tabla con los anuncios de las tres ciudades |
| `data/idealista18_quality_report.csv` | número de filas que incumple cada regla de calidad |

Los notebooks recorren la misma canalización y generan los mismos archivos y la misma tabla. Para seguirla paso a paso, ábrelos en orden y ejecuta todas sus celdas: el segundo utiliza los archivos que descarga el primero.

## Licencia

idealista18 se publica con la [Open Database License (ODbL) v1.0](https://opendatacommons.org/licenses/odbl/1-0/). El uso es libre, con **atribución** (la cita anterior) y **compartir igual**: toda base de datos derivada que se utilice públicamente debe ofrecerse con la misma licencia. Cada tabla que se genere a partir de esta fuente en el repositorio debe conservar la cita y la licencia.
