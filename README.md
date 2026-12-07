# idealista18-avm

Un modelo automatizado de valoración (AVM, *automated valuation model*) estima el valor de mercado de una vivienda. Los bancos, los portales inmobiliarios y los tasadores los usan a diario. Para que una estimación sea útil, hay que entender hasta qué punto podemos confiar en ella. Este proyecto construye un AVM con anuncios reales de viviendas en venta publicados en 2018 en Madrid, Barcelona y Valencia.

## Primeros pasos

1. Crea un fork de este repositorio y clona tu copia.
2. Instala las dependencias de `requirements.txt` (por ejemplo, con `pip install -r requirements.txt`, `uv` o `conda`) y añade las que necesite tu propio código.
3. Genera la tabla de partida del proyecto, `data/idealista18_listings.parquet`, desde la raíz del repositorio:

   ```bash
   python build_dataset.py
   ```

   La primera ejecución descarga los datos de origen, unos 14 MB, y puede tardar unos minutos. Las siguientes tardan menos de un minuto. El script explica cada paso. La carpeta `data/` no se incluye en Git: cada copia del repositorio genera sus propios datos.
4. Lee [`00a_exploring_the_listings.ipynb`](00a_exploring_the_listings.ipynb): explora la tabla y las decisiones que guían el primer modelo, incluidos los anuncios y las columnas que se utilizarán y los motivos.
5. Lee [`00b_a_first_model.ipynb`](00b_a_first_model.ipynb): aplica esas decisiones y ajusta dos primeros modelos, una regresión lineal y un árbol de decisión. Sus errores sirven de referencia para los modelos posteriores.
6. Continúa con las etapas del [plan de trabajo](WORK_PLAN.md), que indica qué pide cada etapa y cuándo se abre.

> [!NOTE]
> **Lectura opcional: cómo se construye la tabla.** La guía [Construcción del conjunto de datos](docs/building-the-dataset/README.md) explica en dos notebooks qué hace `build_dataset.py` y por qué: lee archivos de datos de R, descodifica columnas, asigna a cada anuncio su barrio y comprueba la calidad de los datos. Es ingeniería de datos, no aprendizaje automático. El proyecto parte de la tabla que genera el script, así que no hace falta leer esa guía para trabajar con el modelo.

La documentación del proyecto está en [`docs/`](docs/README.md).

## Datos y licencia

La fuente es [idealista18](https://github.com/paezha/idealista18) (Rey-Blanco, Arbués, López y Páez, 2024, *Environment and Planning B*, [doi:10.1177/23998083241242844](https://doi.org/10.1177/23998083241242844)): anuncios de venta del portal idealista en Madrid, Barcelona y Valencia durante 2018, recopilados una vez por trimestre. Contiene 189.923 anuncios: 94.815 de Madrid, 61.486 de Barcelona y 33.622 de Valencia. Cada registro incluye el precio solicitado, la superficie, las habitaciones y los baños, los servicios de la vivienda, el año de construcción, datos del catastro español, las coordenadas, las distancias al centro de la ciudad, a la estación de metro más cercana y a una calle principal, el barrio y el trimestre.

La tabla de trabajo, `data/idealista18_listings.parquet`, se construye a partir de la fuente con `build_dataset.py`. El script también genera un informe de las comprobaciones de calidad de los datos. La guía [Construcción del conjunto de datos](docs/building-the-dataset/README.md) explica cada paso. La tabla no se ha depurado para entrenar modelos: qué filas y columnas puede usar cada modelo es una decisión que el proyecto debe justificar.

Qué representan estos datos:

- **Precios solicitados, no precios de venta.** Un modelo entrenado con estos datos estima lo que pide el vendedor.
- **Anonimización deliberada.** Antes de publicar los datos, sus autores multiplicaron cada precio por un factor aleatorio entre 0,975 y 1,025 y lo redondearon a 1.000 €. También desplazaron cada ubicación entre 30 y 60 metros en una dirección aleatoria. Ningún modelo puede recuperar ese ruido, que establece un límite mínimo al error de cualquier estimación.
- **Licencia [ODbL v1.0](https://opendatacommons.org/licenses/odbl/1-0/).** Se permite usar, compartir y adaptar los datos citando la fuente. Si se publica una base de datos derivada, debe conservar la misma licencia.

Este repositorio no almacena los datos: `build_dataset.py` descarga la fuente y genera la tabla en tu equipo. El proyecto no está afiliado a idealista ni cuenta con su respaldo.
