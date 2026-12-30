# idealista18-avm

Un modelo de valoración automatizada (AVM, *automated valuation model*) estima el valor de mercado de un inmueble. Los bancos, los portales inmobiliarios y los tasadores los usan a diario, y una estimación solo es útil si queda claro hasta dónde se puede confiar en ella. Este proyecto construye un AVM para viviendas en venta con anuncios reales de 2018 (los de un portal inmobiliario, cada uno con su precio pedido) de Madrid, Barcelona y Valencia.

## Primeros pasos

1. Haz un fork de este repositorio y clona tu fork.
2. Instala las dependencias de `requirements.txt` (`pip install -r requirements.txt`, o con uv o conda), y añade las que use tu propio código.
3. Construye la tabla de la que parte el proyecto, `data/idealista18_listings.parquet`, desde la raíz del repositorio:

   ```bash
   python build_dataset.py
   ```

   La primera ejecución descarga los datos de origen, unos 14 MB, lo que puede tardar unos minutos; las siguientes tardan menos de un minuto. El script indica qué está haciendo en cada paso. `data/` no se versiona: cada clon construye la suya.
4. Lee [`00a_exploring_the_listings.ipynb`](00a_exploring_the_listings.ipynb): la exploración de la tabla que respalda las decisiones del primer modelo (qué anuncios, qué columnas y por qué).
5. Lee [`00b_a_first_model.ipynb`](00b_a_first_model.ipynb): aplica esas decisiones y ajusta un primer modelo, una regresión lineal y un árbol de decisión, cuyos errores tiene que superar todo modelo posterior.
6. Lee [`01_other_models.ipynb`](01_other_models.ipynb): una referencia que conoce la superficie y cuatro familias de modelos (árboles de decisión, k vecinos más cercanos, bosques aleatorios y XGBoost), cada una con varios ajustes, medidas en el conjunto de prueba del primer modelo.
7. Lee [`02_choosing_without_the_test_set.ipynb`](02_choosing_without_the_test_set.ipynb): cómo elegir un modelo con un conjunto de validación y con validación cruzada, y hasta dónde fiarse de esa elección, reservando el conjunto de prueba para una única medida final.
8. Continúa con los pasos del [plan de trabajo](WORK_PLAN.md), que dice qué pide cada paso y cuándo se abre.

> [!NOTE]
> **Lectura opcional: cómo se construye la tabla.** [Construir el conjunto de datos](docs/building-the-dataset/README.md) explica, en dos notebooks, qué hace `build_dataset.py` y por qué: leer archivos de datos de R, descodificar columnas, añadir el barrio de cada anuncio y comprobar la calidad de los datos. Es ingeniería de datos más que aprendizaje automático: el proyecto parte de la tabla que construye el script, y trabajar en él no exige leer esto.

La documentación del proyecto está en [`docs/`](docs/README.md).

## Datos y licencia

La fuente es [idealista18](https://github.com/paezha/idealista18) (Rey-Blanco, Arbués, López y Páez, 2024, *Environment and Planning B*, [doi:10.1177/23998083241242844](https://doi.org/10.1177/23998083241242844)): los anuncios de venta del portal idealista en Madrid, Barcelona y Valencia durante 2018, extraídos una vez por trimestre. Contiene 189.923 filas, cada una un anuncio tal como lo encontró una extracción: 94.815 en Madrid, 61.486 en Barcelona y 33.622 en Valencia. Cada una tiene su precio pedido, superficie, habitaciones y baños, equipamientos, año de construcción, datos del catastro español, coordenadas, las distancias al centro de la ciudad, a la estación de metro más cercana y a una calle principal, su barrio y su trimestre.

La tabla de trabajo, `data/idealista18_listings.parquet`, la construye a partir de la fuente `build_dataset.py`, que también escribe un informe de lo que encontraron las comprobaciones de calidad de los datos ([Construir el conjunto de datos](docs/building-the-dataset/README.md) explica cada paso). La tabla no está limpia para modelar: qué columnas y filas puede usar un modelo es una decisión del proyecto, que hay que justificar.

Qué son los datos y qué no son:

- **Precios pedidos, no precios de venta.** Un modelo entrenado con ellos estima lo que pide un vendedor.
- **Anonimizados a propósito.** Antes de publicarlos, los autores de la fuente multiplicaron cada precio por un factor aleatorio entre 0,975 y 1,025 y lo redondearon a 1.000 €, y movieron cada ubicación de 30 a 60 m en una dirección aleatoria. Ningún modelo puede recuperar ese ruido, así que fija un mínimo para el error que puede alcanzar cualquier estimación.
- **Con licencia [ODbL v1.0](https://opendatacommons.org/licenses/odbl/1-0/).** Se pueden usar, compartir y adaptar, citando la fuente anterior; una base de datos derivada de ellos y publicada debe mantener la misma licencia.

Este repositorio no almacena datos: `build_dataset.py` descarga la fuente y construye la tabla en tu equipo. No está afiliado a idealista ni cuenta con su respaldo.
