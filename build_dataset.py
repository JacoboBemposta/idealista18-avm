"""Construye la tabla de la que parte el proyecto, data/idealista18_listings.parquet, a partir de idealista18.

    python build_dataset.py

Ejecuta el pipeline ETL de docs/building-the-dataset/etl_pipeline.ipynb sin las explicaciones, y escribe los
mismos dos archivos: la tabla, una fila por anuncio de venta de Madrid, Barcelona y Valencia, y un informe de
calidad de los datos. Los archivos de origen se descargan una vez, en data/raw_rda/, y los reutilizan las
ejecuciones posteriores y los notebooks.

Fuente: idealista18 (Rey-Blanco, Arbués, López & Páez, 2024, Environment and Planning B,
doi:10.1177/23998083241242844), con licencia ODbL v1.0.
"""

import shutil
import sys
import time
import urllib.error
import urllib.request
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import rdata
import shapely

REPOSITORY = Path(__file__).resolve().parent
DATA_DIR = REPOSITORY / "data"
RAW_DIR = DATA_DIR / "raw_rda"
OUTPUT_PARQUET = DATA_DIR / "idealista18_listings.parquet"
QUALITY_REPORT = DATA_DIR / "idealista18_quality_report.csv"

CITIES = ("Madrid", "Barcelona", "Valencia")
OBJECT_KINDS = ("Sale", "Polygons", "POIS")
SOURCE_URL_TEMPLATE = "https://github.com/paezha/idealista18/raw/master/data/{file_name}"
# Un servidor tiene varias direcciones, que se prueban por turno. Sin un tiempo límite, una dirección que nunca
# responde retiene la descarga unos dos minutos antes de probar la siguiente; con él, diez segundos.
DOWNLOAD_TIMEOUT_SECONDS = 10
DOCUMENTED_ROWS = {"Madrid": 94_815, "Barcelona": 61_486, "Valencia": 33_622}

SHARED_COLUMN_NAMES = {
    "ASSETID": "asset_id",
    "PERIOD": "period",
    "PRICE": "price_eur",
    "UNITPRICE": "unit_price_eur_m2",
    "CONSTRUCTEDAREA": "built_area_m2",
    "ROOMNUMBER": "bedrooms",
    "BATHNUMBER": "bathrooms",
    "HASTERRACE": "has_terrace",
    "HASLIFT": "has_lift",
    "HASAIRCONDITIONING": "has_air_conditioning",
    "HASPARKINGSPACE": "has_parking_space",
    "ISPARKINGSPACEINCLUDEDINPRICE": "parking_included_in_price",
    "PARKINGSPACEPRICE": "parking_space_price_eur",
    "HASNORTHORIENTATION": "faces_north",
    "HASSOUTHORIENTATION": "faces_south",
    "HASEASTORIENTATION": "faces_east",
    "HASWESTORIENTATION": "faces_west",
    "HASBOXROOM": "has_box_room",
    "HASWARDROBE": "has_wardrobe",
    "HASSWIMMINGPOOL": "has_swimming_pool",
    "HASDOORMAN": "has_doorman",
    "HASGARDEN": "has_garden",
    "ISDUPLEX": "is_duplex",
    "ISSTUDIO": "is_studio",
    "ISINTOPFLOOR": "is_top_floor",
    "CONSTRUCTIONYEAR": "construction_year",
    "FLOORCLEAN": "floor",
    "CADCONSTRUCTIONYEAR": "cadastre_construction_year",
    "CADMAXBUILDINGFLOOR": "cadastre_building_floors",
    "CADDWELLINGCOUNT": "cadastre_dwellings_in_building",
    "CADASTRALQUALITYID": "cadastre_quality",
    "DISTANCE_TO_CITY_CENTER": "dist_city_centre_km",
    "DISTANCE_TO_METRO": "dist_metro_km",
    "LATITUDE": "latitude",
    "LONGITUDE": "longitude",
}
LANDMARK_COLUMN_NAMES = {
    "Madrid": ("DISTANCE_TO_CASTELLANA", "dist_castellana_km"),
    "Barcelona": ("DISTANCE_TO_DIAGONAL", "dist_diagonal_km"),
    "Valencia": ("DISTANCE_TO_BLASCO", "dist_blasco_km"),
}

CONDITION_COLUMNS = {"BUILTTYPEID_1": "new_development", "BUILTTYPEID_2": "to_restore", "BUILTTYPEID_3": "good"}
CONDITION = pd.CategoricalDtype(list(CONDITION_COLUMNS.values()))
FURNISHING = pd.CategoricalDtype(["none", "kitchen", "kitchen_and_furniture"])
OUTLOOK = pd.CategoricalDtype(["exterior", "interior"])

# Los anuncios en los huecos estrechos entre polígonos de barrios, hasta unos 100 m, toman el barrio más cercano
GAP_TOLERANCE_DEGREES = 0.001


def relative(path: Path) -> str:
    return path.relative_to(REPOSITORY).as_posix()


def seconds_since(start: float) -> str:
    return f"{time.perf_counter() - start:.0f} s"


def download_source_files() -> None:
    """Descarga los archivos de origen que aún no están en data/raw_rda/, una línea por archivo."""
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    source_files = [RAW_DIR / f"{city}_{kind}.rda" for city in CITIES for kind in OBJECT_KINDS]
    missing_files = [path for path in source_files if not path.exists()]
    if not missing_files:
        print(f"      los {len(source_files)} archivos ya están ahí, de una ejecución anterior")
        return
    for destination in missing_files:
        print(f"      {destination.name:<22}", end="", flush=True)
        download_start = time.perf_counter()
        partial_file = destination.with_suffix(".part")
        try:
            with (urllib.request.urlopen(SOURCE_URL_TEMPLATE.format(file_name=destination.name),
                                         timeout=DOWNLOAD_TIMEOUT_SECONDS) as response,
                  partial_file.open("wb") as file):
                shutil.copyfileobj(response, file)
        except (urllib.error.URLError, TimeoutError) as error:
            partial_file.unlink(missing_ok=True)
            reason = error.reason if isinstance(error, urllib.error.URLError) else "sin respuesta"
            sys.exit(f"\nNo se pudo descargar {destination.name} ({reason}). Comprueba la conexión a internet "
                     "y vuelve a ejecutar el script: los archivos ya descargados se conservan.")
        partial_file.replace(destination)
        print(f"{destination.stat().st_size / 1e6:4.1f} MB ({seconds_since(download_start)})")


def read_r_object(city: str, kind: str) -> object:
    with warnings.catch_warnings():
        # Las clases espaciales (sf) de R no tienen equivalente en Python: rdata las convierte en datos simples y avisa
        warnings.filterwarnings("ignore", message="Missing constructor for R class")
        converted_objects = rdata.read_rda(RAW_DIR / f"{city}_{kind}.rda", default_encoding="utf8")
    return converted_objects[f"{city}_{kind}"]


def decode_coded_columns(listings: pd.DataFrame) -> pd.DataFrame:
    condition_codes = listings[list(CONDITION_COLUMNS)].to_numpy().argmax(axis=1)
    return pd.DataFrame({
        "condition": pd.Categorical.from_codes(condition_codes, dtype=CONDITION),
        "furnishing": listings["AMENITYID"].map({1: "none", 2: "kitchen", 3: "kitchen_and_furniture"})
                                           .astype(FURNISHING),
        "outlook": listings["FLATLOCATIONID"].map({1: "exterior", 2: "interior"}).astype(OUTLOOK),
    }, index=listings.index)


def to_clean_schema(listings: pd.DataFrame, city: str) -> pd.DataFrame:
    source_landmark_column, landmark_column = LANDMARK_COLUMN_NAMES[city]
    city_table = listings[list(SHARED_COLUMN_NAMES)].rename(columns=SHARED_COLUMN_NAMES)
    city_table["asset_id"] = city_table["asset_id"].astype("str")
    city_table = pd.concat([city_table, decode_coded_columns(listings)], axis="columns")
    city_table[landmark_column] = listings[source_landmark_column]
    city_table["city"] = city.lower()
    return city_table


def to_shapely_multipolygon(polygons: list[list[np.ndarray]]) -> shapely.MultiPolygon:
    return shapely.MultiPolygon([shapely.Polygon(rings[0], holes=rings[1:]) for rings in polygons])


def with_neighbourhoods(listings: pd.DataFrame, polygons_by_city: dict[str, pd.DataFrame]) -> pd.DataFrame:
    """El barrio de cada anuncio: el polígono que contiene su punto, o el más cercano al otro lado de un hueco."""
    neighbourhoods = pd.concat(
        [polygons_by_city[city].assign(city=city.lower()) for city in CITIES], ignore_index=True)
    neighbourhood_shapes = [to_shapely_multipolygon(polygons) for polygons in neighbourhoods["geometry"]]
    listing_points = shapely.points(listings["longitude"].to_numpy(), listings["latitude"].to_numpy())
    spatial_index = shapely.STRtree(neighbourhood_shapes)
    point_positions, neighbourhood_positions = spatial_index.query(listing_points, predicate="intersects")

    unmatched_positions = np.flatnonzero(np.bincount(point_positions, minlength=len(listings)) == 0)
    gap_positions, gap_neighbourhood_positions = spatial_index.query_nearest(
        listing_points[unmatched_positions], max_distance=GAP_TOLERANCE_DEGREES, all_matches=False)
    matches = pd.DataFrame({
        "listing": np.concatenate([point_positions, unmatched_positions[gap_positions]]),
        "neighbourhood_position": np.concatenate([neighbourhood_positions, gap_neighbourhood_positions]),
    })
    matches["neighbourhood_id"] = neighbourhoods["LOCATIONID"].to_numpy()[matches["neighbourhood_position"]]
    matches["neighbourhood"] = neighbourhoods["LOCATIONNAME"].to_numpy()[matches["neighbourhood_position"]]
    # Un anuncio en una frontera compartida cae en dos barrios: se conserva el de identificador más bajo
    first_match = matches.sort_values("neighbourhood_id").drop_duplicates("listing").set_index("listing")
    return listings.assign(
        neighbourhood_id=first_match["neighbourhood_id"].reindex(listings.index).astype("str"),
        neighbourhood=first_match["neighbourhood"].reindex(listings.index).astype("str"),
    )


def quality_report(listings: pd.DataFrame) -> pd.DataFrame:
    """Cuántas filas incumplen cada regla de calidad. Se informa de las filas, nunca se eliminan."""
    asset_rows = listings.groupby(["city", "asset_id"])["period"]
    quality_rules = {
        "precio no múltiplo de 1.000 €": listings["price_eur"] % 1000 != 0,
        "superficie menor de 20 m² o mayor de 500 m²": ~listings["built_area_m2"].between(20, 500),
        "construcción anterior a 1500 o posterior a 2018": ~listings["construction_year"].between(1500, 2018)
                                                       & listings["construction_year"].notna(),
        "más de 10 dormitorios": listings["bedrooms"] > 10,
        "más de 10 baños": listings["bathrooms"] > 10,
        "sin dormitorios, pero no es un estudio": (listings["bedrooms"] == 0) & (listings["is_studio"] == 0),
        "fuera de todos los barrios": listings["neighbourhood"].isna(),
        "inmueble repetido dentro de su trimestre": listings.duplicated(["city", "asset_id", "period"], keep=False),
        "inmueble en más de un trimestre": asset_rows.transform("nunique") > 1,
        "los indicadores de garaje se contradicen": listings["has_parking_space"] != listings["parking_included_in_price"],
    }
    return pd.DataFrame({
        "filas": {rule: int(broken.sum()) for rule, broken in quality_rules.items()},
        "porcentaje (%)": {rule: round(100 * float(broken.mean()), 2) for rule, broken in quality_rules.items()},
    })


def main() -> None:
    if int(pd.__version__.split(".")[0]) < 3:
        sys.exit(f"Este script necesita pandas 3 o posterior, y este entorno tiene pandas {pd.__version__}. "
                 "Instala los paquetes de requirements.txt y vuelve a ejecutarlo.")
    start = time.perf_counter()
    print("Construyendo la tabla del proyecto a partir de idealista18 (Rey-Blanco et al., 2024; licencia ODbL v1.0).")
    print("La primera ejecución descarga los datos de origen, unos 14 MB, lo que puede tardar unos minutos;")
    print("las siguientes los reutilizan y tardan menos de un minuto.\n")

    print(f"[1/5] Extraer: los archivos de origen, en {relative(RAW_DIR)}/: los anuncios de cada ciudad, "
          "los polígonos de los barrios y los puntos de interés")
    download_source_files()

    phase_start = time.perf_counter()
    print("[2/5] Extraer: leyendo los archivos de datos de R (.rda): los anuncios de cada ciudad y sus barrios")
    listings_by_city = {city: read_r_object(city, "Sale") for city in CITIES}
    polygons_by_city = {city: read_r_object(city, "Polygons") for city in CITIES}
    row_counts = {city: len(listings) for city, listings in listings_by_city.items()}
    if row_counts != DOCUMENTED_ROWS:
        sys.exit(f"La fuente tiene {row_counts} anuncios, no los documentados {DOCUMENTED_ROWS}: puede haber cambiado "
                 "en origen, y la tabla sería distinta de la que describe el proyecto.")
    print("      " + ", ".join(f"{city} {count:,}" for city, count in row_counts.items())
          + f" anuncios, como está documentado ({seconds_since(phase_start)})")

    phase_start = time.perf_counter()
    print("[3/5] Transformar: nombres de columna descriptivos, tipos explícitos y categorías descodificadas, "
          "en una tabla para las tres ciudades")
    listings = pd.concat([to_clean_schema(listings_by_city[city], city) for city in CITIES], ignore_index=True)
    listings = listings[["city", *listings.columns.drop("city")]]
    print(f"      {len(listings):,} filas, {listings.shape[1]} columnas ({seconds_since(phase_start)})")

    phase_start = time.perf_counter()
    print("[4/5] Transformar: el barrio de cada anuncio, el polígono que contiene sus coordenadas")
    listings = with_neighbourhoods(listings, polygons_by_city)
    placed = int(listings["neighbourhood"].notna().sum())
    print(f"      {placed:,} anuncios situados en un barrio, {len(listings) - placed} fuera de todos "
          f"({seconds_since(phase_start)})")

    phase_start = time.perf_counter()
    print("[5/5] Cargar: un informe de calidad de los datos, y la tabla como archivo Parquet")
    report = quality_report(listings)
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    report.to_csv(QUALITY_REPORT)
    listings.to_parquet(OUTPUT_PARQUET, index=False)
    print(f"      {len(report)} reglas de calidad comprobadas: se conservan todas las filas, y {relative(QUALITY_REPORT)} "
          "cuenta las filas que incumplen cada regla")
    print(f"      {relative(OUTPUT_PARQUET)}: {len(listings):,} filas, {listings.shape[1]} columnas, "
          f"{OUTPUT_PARQUET.stat().st_size / 1e6:.1f} MB ({seconds_since(phase_start)})")

    print(f"\nTerminado en {seconds_since(start)}. Cómo funciona cada paso, y por qué: docs/building-the-dataset/README.md")


if __name__ == "__main__":
    main()
