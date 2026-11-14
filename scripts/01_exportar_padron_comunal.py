from pathlib import Path
import unicodedata

import pandas as pd


ROOT = Path(__file__).resolve().parent.parent
DATOS_CRUDOS = ROOT / "datos" / "crudos"
DATOS_PROC = ROOT / "datos" / "procesados"
INPUT_XLSX = DATOS_CRUDOS / "ESTADISTICAS-PADRON-ELECTORAL-HISTORICO-NACIONAL.xlsx"
INPUT_POBLACION = DATOS_CRUDOS / "poblacion_2012_2025.csv"
INPUT_PARTICIPACION = DATOS_CRUDOS / "participacion_2012_2025.csv"
OUTPUT_LONG = DATOS_PROC / "padron_comuna_eleccion_2012_2025.csv"
OUTPUT_PIVOT = DATOS_PROC / "padron_comuna_eleccion_pivot_2012_2025.csv"


TIPO_ELECCION = {
    "2012-10": "Municipal",
    "2013-11": "Presidencial",
    "2016-10": "Municipal",
    "2017-11": "Presidencial",
    "2020-10": "Plebiscito",
    "2021-05": "Municipal",
    "2021-11": "Presidencial",
    "2022-09": "Plebiscito",
    "2023-05": "C. Constitucional",
    "2023-12": "Plebiscito",
    "2024-10": "Municipal",
    "2025-11": "Presidencial",
}

NOMBRE_ELECCION_LABELS = {
    "2012-10": "Municipales",
    "2013-11": "Presidenciales, parlamentarias y consejeros regionales",
    "2016-10": "Municipales",
    "2017-11": "Presidenciales, parlamentarias y consejeros regionales",
    "2020-10": "Plebiscito nacional",
    "2021-05": "Convencionales constituyentes, municipales y gobernadores regionales",
    "2021-11": "Presidenciales, parlamentarias y consejeros regionales",
    "2022-09": "Plebiscito constitucional",
    "2023-05": "Consejo constitucional",
    "2023-12": "Plebiscito constitucional",
    "2024-10": "Municipales y gobernadores",
    "2025-11": "Presidente/a de la República, senadores/as y diputados/as",
}

COMUNA_ALIASES = {
    "LLAILLAY": "LLAY-LLAY",
    "PAIGUANO": "PAIHUANO",
    "CABO DE HORNOS(EX-NAVARINO)": "CABO DE HORNOS",
    "TREGUACO": "TREHUACO",
    "MARCHIHUE": "MARCHIGUE",
}

REGION_LABELS = {
    "DE ANTOFAGASTA": "De Antofagasta",
    "DE ARICA Y PARINACOTA": "De Arica y Parinacota",
    "DE ATACAMA": "De Atacama",
    "DE AYSEN DEL GENERAL CARLOS IBANEZ DEL CAMPO": "De Aysén del General Carlos Ibáñez del Campo",
    "DE COQUIMBO": "De Coquimbo",
    "DE LA ARAUCANIA": "De la Araucanía",
    "DE LOS LAGOS": "De los Lagos",
    "DE LOS RIOS": "De los Ríos",
    "DE MAGALLANES Y DE LA ANTARTICA CHILENA": "De Magallanes y de la Antártica Chilena",
    "DE NUBLE": "De Ñuble",
    "DE TARAPACA": "De Tarapacá",
    "DE VALPARAISO": "De Valparaíso",
    "DEL BIOBIO": "Del Biobío",
    "DEL LIBERTADOR GENERAL BERNARDO O'HIGGINS": "Del Libertador General Bernardo O'Higgins",
    "DEL MAULE": "Del Maule",
    "METROPOLITANA DE SANTIAGO": "Metropolitana de Santiago",
}


def normalize_text(value: object) -> str:
    text = str(value).strip().upper()
    return "".join(
        char for char in unicodedata.normalize("NFKD", text) if not unicodedata.combining(char)
    )


def canonical_comuna(value: object) -> str:
    comuna = normalize_text(value)
    alias_map = {normalize_text(k): normalize_text(v) for k, v in COMUNA_ALIASES.items()}
    return alias_map.get(comuna, comuna)


def build_codigo_comuna_map() -> pd.DataFrame:
    frames = []
    for path in [INPUT_POBLACION, INPUT_PARTICIPACION]:
        df = pd.read_csv(path, usecols=["Comuna", "Código comuna"])
        df["comuna_key"] = df["Comuna"].map(canonical_comuna)
        frames.append(df[["comuna_key", "Código comuna"]].drop_duplicates())

    codigo_map = pd.concat(frames, ignore_index=True).drop_duplicates()
    ambiguous = codigo_map.groupby("comuna_key")["Código comuna"].nunique()
    ambiguous = ambiguous[ambiguous > 1]
    if not ambiguous.empty:
        raise ValueError(
            "Hay comunas con mas de un codigo posible: "
            + ", ".join(ambiguous.index.tolist())
        )

    codigo_map = (
        codigo_map.groupby("comuna_key", as_index=False)["Código comuna"]
        .first()
        .rename(columns={"Código comuna": "codigo_comuna"})
    )
    codigo_map["codigo_comuna"] = codigo_map["codigo_comuna"].astype("Int64")
    return codigo_map


def build_comuna_display_map() -> pd.DataFrame:
    frames = []
    for priority, path in enumerate([INPUT_PARTICIPACION, INPUT_POBLACION]):
        df = pd.read_csv(path, usecols=["Comuna"])
        df["comuna_key"] = df["Comuna"].map(canonical_comuna)
        df["comuna_display"] = df["Comuna"].astype(str).str.strip()
        df["priority"] = priority
        frames.append(df[["comuna_key", "comuna_display", "priority"]])

    comuna_map = pd.concat(frames, ignore_index=True)
    comuna_map = (
        comuna_map.groupby(["comuna_key", "comuna_display", "priority"], as_index=False)
        .size()
        .sort_values(["priority", "size", "comuna_display"], ascending=[True, False, True], kind="stable")
        .drop_duplicates(subset=["comuna_key"], keep="first")
        .drop(columns=["priority", "size"])
    )
    return comuna_map


def prettify_region(value: object) -> str:
    key = normalize_text(value)
    if key not in REGION_LABELS:
        raise ValueError(f"No hay etiqueta bonita para la region: {value}")
    return REGION_LABELS[key]


def main() -> None:
    df = pd.read_excel(INPUT_XLSX)

    expected_cols = {
        "ELECCION",
        "NOMBRE ELECCION",
        "REGION",
        "COMUNA",
        "NACIONALIDAD",
        "SEXO",
        "RANGO",
        "ELECTORES",
    }
    missing = expected_cols.difference(df.columns)
    if missing:
        missing_str = ", ".join(sorted(missing))
        raise ValueError(f"Faltan columnas esperadas en el Excel: {missing_str}")

    granular_keys = ["REGION", "COMUNA", "ELECCION", "NACIONALIDAD", "SEXO", "RANGO"]
    dup_count = int(df.duplicated(granular_keys).sum())
    if dup_count:
        raise ValueError(
            f"Se encontraron {dup_count} filas duplicadas en el nivel granular. "
            "Revisar el Excel antes de agregar el padron."
        )

    df["COMUNA_SERIE"] = df["COMUNA"].replace(COMUNA_ALIASES)
    df["comuna_key"] = df["COMUNA"].map(canonical_comuna)

    padron = (
        df.groupby(["COMUNA_SERIE", "comuna_key", "ELECCION", "NOMBRE ELECCION"], as_index=False)
        .agg(
            region_historica=("REGION", "first"),
            padron=("ELECTORES", "sum"),
        )
        .sort_values(["COMUNA_SERIE", "ELECCION"])
        .reset_index(drop=True)
    )

    region_actual = (
        padron.sort_values("ELECCION")
        .groupby("COMUNA_SERIE")
        .tail(1)[["COMUNA_SERIE", "region_historica"]]
        .rename(columns={"region_historica": "region_actual"})
    )

    padron = padron.merge(region_actual, on="COMUNA_SERIE", how="left")
    padron = padron.merge(build_codigo_comuna_map(), on="comuna_key", how="left")
    padron = padron.merge(build_comuna_display_map(), on="comuna_key", how="left")
    missing_codes = sorted(padron.loc[padron["codigo_comuna"].isna(), "COMUNA_SERIE"].unique().tolist())
    if missing_codes:
        raise ValueError(
            "No se encontro codigo de comuna para: " + ", ".join(missing_codes)
        )
    missing_display = sorted(
        padron.loc[padron["comuna_display"].isna(), "COMUNA_SERIE"].unique().tolist()
    )
    if missing_display:
        raise ValueError(
            "No se encontro nombre bonito de comuna para: " + ", ".join(missing_display)
        )

    padron["anio"] = padron["ELECCION"].str[:4].astype(int)
    padron["tipo_eleccion"] = padron["ELECCION"].map(TIPO_ELECCION)
    padron["NOMBRE ELECCION"] = padron["ELECCION"].map(NOMBRE_ELECCION_LABELS)
    padron["codigo_comuna"] = padron["codigo_comuna"].astype("Int64")
    padron["region_actual"] = padron["region_actual"].map(prettify_region)
    padron["region_historica"] = padron["region_historica"].map(prettify_region)

    padron = padron[
        [
            "anio",
            "ELECCION",
            "tipo_eleccion",
            "NOMBRE ELECCION",
            "codigo_comuna",
            "region_actual",
            "region_historica",
            "comuna_display",
            "padron",
        ]
    ].rename(
        columns={
            "ELECCION": "eleccion",
            "NOMBRE ELECCION": "nombre_eleccion",
            "comuna_display": "comuna",
        }
    )
    padron = padron.sort_values(
        ["anio", "eleccion", "comuna", "codigo_comuna"], kind="stable"
    ).reset_index(drop=True)

    pivot = (
        padron.pivot(
            index=["codigo_comuna", "region_actual", "comuna"],
            columns="eleccion",
            values="padron",
        )
        .sort_index(axis=1)
        .sort_values(["codigo_comuna"])
        .reset_index()
    )
    pivot.columns.name = None

    padron.to_csv(OUTPUT_LONG, index=False)
    pivot.to_csv(OUTPUT_PIVOT, index=False)

    elecciones_por_anio = (
        padron[["anio", "eleccion"]].drop_duplicates().groupby("anio").size().to_dict()
    )

    print(f"Excel: {INPUT_XLSX.name}")
    print(f"Filas exportadas (long): {len(padron)}")
    print(f"Filas exportadas (pivot): {len(pivot)}")
    print(f"CSV long: {OUTPUT_LONG.name}")
    print(f"CSV pivot: {OUTPUT_PIVOT.name}")
    print("Alias de comuna aplicados:")
    for origen, destino in COMUNA_ALIASES.items():
        print(f"  {origen} -> {destino}")
    print("Elecciones por anio:")
    for anio, cantidad in sorted(elecciones_por_anio.items()):
        print(f"  {anio}: {cantidad}")


if __name__ == "__main__":
    main()
