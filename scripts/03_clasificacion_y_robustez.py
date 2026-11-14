"""
03_clasificacion_y_robustez.py

Reproduce los análisis del paper que se hicieron fuera de la carpeta y
contrasta cada cifra con el texto del manuscrito (versión 22-09-2026).

  1. Estratos por umbral fijo sobre el padrón 2025 (Tabla 2)
  2. Clasificación en 7 categorías (Tabla 3) y tabla suplementaria
  3. Distribución del score y simulación con probabilidades empíricas por par (Tabla 4, §3.3)
  4. Participación diferencial por categoría y Kruskal-Wallis (Tablas 6–7, §4.3–4.4, §5.4)
  5. Robustez: score sin el par 3 (anexo A1), ajuste vegetativo (A2), comunas 5/7 (A3)

Requiere haber corrido antes 01_exportar_padron_comunal.py y 02_analisis_principal.ipynb.
Lee datos/procesados/ y resultados/tablas/; escribe resultados/tablas/paper_*.csv,
resultados/tablas/anexo_A*.csv y resultados/verificacion_paper.md.
"""
from math import comb
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import kruskal

ROOT = Path(__file__).resolve().parent.parent
DATOS_PROC = ROOT / "datos" / "procesados"
DATOS_CRUDOS = ROOT / "datos" / "crudos"
TABLAS = ROOT / "resultados" / "tablas"
SIN_SCRIPT = ROOT / "resultados" / "sin_script" / "tablas"
REPORTE = ROOT / "resultados" / "verificacion_paper.md"

SEMILLA = 20261020
N_SIM = 100_000

# Secuencia de 8 elecciones y dirección esperada en cada par (§3.2, Tabla 1)
SECUENCIA = ["2012-10", "2013-11", "2016-10", "2017-11", "2021-05", "2021-11", "2024-10", "2025-11"]
ESPERADO = [-1, +1, -1, +1, -1, +1, -1]  # -1 = baja, +1 = sube

# Estratos por padrón 2025 (§3.4, Tabla 2)
CORTES_ESTRATO = [0, 2_000, 5_000, 15_000, 50_000, 150_000, np.inf]
ETIQUETAS_ESTRATO = ["E1", "E2", "E3", "E4", "E5", "E6"]

UMBRAL_AMPLITUD = 1.5  # % de oscilación mínima para "sólida" (§3.5)
UMBRAL_DELTA_FALLO = 1.5  # |Δ%| máximo del par fallado para "relevante" (regla del notebook §8.1)

# Etiquetas del paper (Tabla 3) y de la tabla suplementaria, en orden de presentación
CATEGORIAS = [
    ("solida", "Evidencia estadística sólida", "Evidencia estadística sólida"),
    ("solida_osc", "Evidencia estadística sólida, oscilación moderada", "Evidencia sólida, oscilación moderada"),
    ("relevante", "Evidencia estadística relevante", "Evidencia estadística relevante"),
    ("interrupcion", "Evidencia estadística relevante con interrupción externa", "Evidencia relevante con interrupción externa"),
    ("demografico", "Evidencia estadística relevante, fallo demográfico específico", "Evidencia relevante, fallo demográfico específico"),
    ("moderada", "Evidencia estadística moderada", "Evidencia estadística moderada"),
    ("sin", "Sin evidencia estadística", "Sin evidencia estadística"),
]
NOMBRE_PAPER = {k: p for k, p, _ in CATEGORIAS}
NOMBRE_SUPL = {k: s for k, _, s in CATEGORIAS}
ORDEN_CAT = {k: i for i, (k, _, _) in enumerate(CATEGORIAS)}

# Equivalencia con las categorías del notebook (§8.1)
CAT_NOTEBOOK = {
    "solida": "Patrón confirmado",
    "solida_osc": "Amplitud insuficiente",
    "relevante": "Patrón probable",
    "interrupcion": "Patrón con disrupción",
    "demografico": "Sospecha moderada",
    "moderada": "Sospecha moderada",
    "sin": "Sin patrón",
}

REGION_CORTA = {
    "De Arica y Parinacota": "Arica y Parinacota",
    "De Tarapacá": "Tarapacá",
    "De Antofagasta": "Antofagasta",
    "De Atacama": "Atacama",
    "De Coquimbo": "Coquimbo",
    "De Valparaíso": "Valparaíso",
    "Metropolitana de Santiago": "Metropolitana de Santiago",
    "Del Libertador General Bernardo O'Higgins": "Libertador Gral. Bernardo O'Higgins",
    "Del Maule": "Maule",
    "De Ñuble": "Ñuble",
    "Del Biobío": "Biobío",
    "De la Araucanía": "La Araucanía",
    "De los Ríos": "Los Ríos",
    "De los Lagos": "Los Lagos",
    "De Aysén del General Carlos Ibáñez del Campo": "Aysén",
    "De Magallanes y de la Antártica Chilena": "Magallanes y Antártica Chilena",
}

# ── Cifras tal como aparecen en el manuscrito ─────────────────────────────────
PAPER = {
    "tabla2": {"E1": 16, "E2": 24, "E3": 107, "E4": 117, "E5": 57, "E6": 25},
    "tabla3": {"solida": 9, "solida_osc": 1, "relevante": 14, "interrupcion": 9,
               "demografico": 4, "moderada": 58, "sin": 251},
    # score: (n, % del total, esperado bajo H0)
    "tabla4": {"7/7": (10, 2.9, 3), "6/7": (27, 7.8, 19), "5/7": (62, 17.9, 55),
               "4/7": (70, 20.2, 82), "3/7": (171, 49.4, None), "<=2/7": (6, 1.7, None)},
    "n_6o7": 37, "esperado_6o7": 22, "ratio_6o7": 1.7,
    "sim_p7": 0.52, "sim_p6o7": 5.95, "sim_exceso_7": 5.6,
    "bin_p7": 0.78, "bin_p6o7": 6.25,
    "tasa_sube": (92, 98), "tasa_baja": (31, 38), "par3_crece": 82.1,
    "tabla5": {  # comuna: (estrato, amplitud)
        "Tortel": ("E1", 10.29), "Lago Verde": ("E1", 9.84), "O'Higgins": ("E1", 8.56),
        "Pica": ("E3", 6.67), "La Higuera": ("E2", 4.75), "Portezuelo": ("E3", 2.78),
        "Pencahue": ("E3", 2.67), "Cochamó": ("E2", 2.50), "Quilaco": ("E2", 2.03),
        "Chanco": ("E3", 0.87),
    },
    "tabla6": {  # categoría: (N, part. M, part. P, dif. M–P, % M>P, consistencia)
        "solida": (9, 62.7, 43.6, 19.0, 100, 1.000),
        "solida_osc": (1, 65.7, 49.3, 16.3, 100, 1.000),
        "relevante": (14, 59.6, 47.3, 12.4, 100, 0.976),
        "interrupcion": (9, 59.6, 37.7, 21.8, 100, 1.000),
        "demografico": (4, 55.2, 30.6, 24.6, 100, 1.000),
        "moderada": (58, 53.2, 42.2, 11.0, 87.1, 0.860),
        "sin": (251, 47.1, 47.6, -0.5, 53.4, 0.507),
    },
    "tabla7": {  # comuna: (part. mayo 2021, part. nov 2021, caída)
        "Tortel": (73.3, 35.9, -37.4), "Lago Verde": (68.0, 35.8, -32.2),
        "Chanco": (60.6, 38.5, -22.1), "O'Higgins": (61.7, 41.1, -20.6),
        "La Higuera": (56.5, 39.7, -16.8), "Pica": (61.0, 44.4, -16.6),
        "Quilaco": (56.1, 42.8, -13.3), "Pencahue": (57.8, 46.4, -11.4),
        "Cochamó": (45.6, 34.2, -11.3), "Portezuelo": (52.8, 46.5, -6.3),
    },
    "caida_prom_2021": 18.8, "caida_nacional_2021": 3.1,
    "part_2024M_solidas": 83.3, "part_2025P_solidas": 78.7,
}

verificaciones = []  # (sección, elemento, valor paper, valor calculado, coincide)


def verificar(seccion, elemento, paper, calculado, decimales=1, tolerancia=None):
    """Coincide si la diferencia no supera medio dígito del último decimal del paper
    (o la tolerancia indicada, p. ej. el error de simulación)."""
    if paper is None:
        ok = None
    elif isinstance(paper, str) or isinstance(calculado, str):
        ok = str(paper) == str(calculado)
    else:
        tol = tolerancia if tolerancia is not None else 0.5 * 10 ** -decimales + 1e-6
        ok = abs(float(calculado) - float(paper)) <= tol
    verificaciones.append((seccion, elemento, paper, calculado, ok))


# ── 1. Score por comuna (misma regla que el notebook §8.1) ────────────────────
def calcular_aciertos(pivot):
    filas = []
    for _, fila in pivot.iterrows():
        aciertos, deltas = [], []
        for i in range(7):
            va, vb = fila[SECUENCIA[i]], fila[SECUENCIA[i + 1]]
            if pd.isna(va) or pd.isna(vb) or va == 0:
                aciertos.append(np.nan)
                deltas.append(np.nan)
                continue
            aciertos.append(int(np.sign(vb - va) == ESPERADO[i]))
            deltas.append((vb - va) / va * 100)
        filas.append([fila["codigo_comuna"], *aciertos, *deltas])
    cols = ["codigo_comuna"] + [f"acierto_p{i + 1}" for i in range(7)] + [f"delta_pct_p{i + 1}" for i in range(7)]
    return pd.DataFrame(filas, columns=cols)


def clasificar(row):
    """Regla operativa del notebook (§8.1) con las etiquetas del paper."""
    a, amp, pf, dp = row["aciertos"], row["amplitud_ciclo_promedio"], row["par_fallado"], row["delta_pct_par_fallado"]
    if a == 7:
        return "solida" if amp >= UMBRAL_AMPLITUD else "solida_osc"
    if a == 6:
        if pf in (3, 5, 7) and abs(dp) <= UMBRAL_DELTA_FALLO:
            return "relevante"
        if pf == 6:
            return "interrupcion"
        return "demografico"
    if a == 5:
        return "moderada"
    return "sin"


def etiqueta_score(a):
    return f"{int(a)}/7" if a >= 3 else "<=2/7"


def main() -> None:
    pivot = pd.read_csv(DATOS_PROC / "padron_comuna_eleccion_pivot_2012_2025.csv")
    scoring = pd.read_csv(TABLAS / "scoring_acarreo_comunas.csv")
    dif = pd.read_csv(TABLAS / "diferencial_participacion_comunas.csv").dropna(subset=["codigo_comuna"])
    part = pd.read_csv(TABLAS / "participacion_efectiva_comunas.csv")
    vegetativo = pd.read_csv(TABLAS / "scoring_vegetativo_comparado.csv")
    rural = pd.read_excel(DATOS_CRUDOS / "ClasificacionComunasPNDR_Censo2024.xlsx")

    pares = calcular_aciertos(pivot)
    df = scoring.merge(pares, on="codigo_comuna", how="left")
    calc = df[[f"acierto_p{i + 1}" for i in range(7)]].sum(axis=1)
    assert (calc == df["aciertos"]).all(), "Los aciertos recalculados no coinciden con el notebook"

    # ── 1. Estratos ──────────────────────────────────────────────────────────
    df = df.merge(pivot[["codigo_comuna", "2025-11"]].rename(columns={"2025-11": "padron_2025"}), on="codigo_comuna")
    df["estrato_paper"] = pd.cut(df["padron_2025"], CORTES_ESTRATO, right=False, labels=ETIQUETAS_ESTRATO).astype(str)
    t2 = df["estrato_paper"].value_counts().reindex(ETIQUETAS_ESTRATO)
    for e in ETIQUETAS_ESTRATO:
        verificar("Tabla 2", f"N comunas {e}", PAPER["tabla2"][e], t2[e], 0)
    previo = pd.read_csv(SIN_SCRIPT / "scoring_con_estrato_corregido.csv")[["codigo_comuna", "estrato_correcto"]]
    cmp_e = df.merge(previo, on="codigo_comuna")
    n_dif_estrato = (cmp_e["estrato_paper"] != cmp_e["estrato_correcto"]).sum()

    # ── 2. Categorías ────────────────────────────────────────────────────────
    df["categoria"] = df.apply(clasificar, axis=1)
    assert (df["categoria"].map(CAT_NOTEBOOK) == df["categoria_sospecha"]).all(), \
        "La clasificación no coincide con categoria_sospecha del notebook"
    t3 = df["categoria"].value_counts()
    for k, _, _ in CATEGORIAS:
        verificar("Tabla 3", f"N {NOMBRE_PAPER[k]}", PAPER["tabla3"][k], t3.get(k, 0), 0)
    pares_demog = df.loc[df["categoria"] == "demografico", ["nombre_comuna", "par_fallado", "delta_pct_par_fallado"]]

    # ── 3. Distribución del score, binomial y simulación ─────────────────────
    n = len(df)
    df["score_txt"] = df["aciertos"].apply(etiqueta_score)
    filas_t4 = []
    for s in ["7/7", "6/7", "5/7", "4/7", "3/7", "<=2/7"]:
        k = [int(s[0])] if s != "<=2/7" else [0, 1, 2]
        obs = (df["score_txt"] == s).sum()
        esp = n * sum(comb(7, j) for j in k) / 2 ** 7
        filas_t4.append({"score": s, "n_comunas": obs, "pct_total": round(obs / n * 100, 1), "esperado_H0_binomial": round(esp, 1)})
        p_n, p_pct, p_esp = PAPER["tabla4"][s]
        verificar("Tabla 4", f"N {s}", p_n, obs, 0)
        verificar("Tabla 4", f"% {s}", p_pct, obs / n * 100, 1)
        if p_esp is not None:
            verificar("Tabla 4", f"Esperado H0 {s}", p_esp, esp, 0)
    t4 = pd.DataFrame(filas_t4)

    n6o7 = (df["aciertos"] >= 6).sum()
    esp6o7 = n * 8 / 128
    verificar("§4.1", "Comunas con score ≥ 6/7", PAPER["n_6o7"], n6o7, 0)
    verificar("§4.1", "Esperadas ≥ 6/7 bajo H0", PAPER["esperado_6o7"], esp6o7, 0)
    verificar("§4.1", "Razón observadas/esperadas ≥ 6/7", PAPER["ratio_6o7"], n6o7 / esp6o7, 1)
    verificar("§3.3", "Binomial p(7/7) %", PAPER["bin_p7"], 100 / 128, 2)
    verificar("§3.3", "Binomial p(≥6/7) %", PAPER["bin_p6o7"], 800 / 128, 2)

    # Tasa de acierto por par: probabilidades empíricas para la simulación
    p_par = np.array([df[f"acierto_p{i + 1}"].mean() for i in range(7)])
    crece = [((pivot[SECUENCIA[i + 1]] - pivot[SECUENCIA[i]]) > 0).mean() * 100 for i in range(7)]
    t_pares = pd.DataFrame({
        "par": range(1, 8),
        "transicion": [f"{SECUENCIA[i]} -> {SECUENCIA[i + 1]}" for i in range(7)],
        "direccion_esperada": ["sube" if e > 0 else "baja" for e in ESPERADO],
        "pct_comunas_aciertan": (p_par * 100).round(1),
        "pct_comunas_padron_crece": np.round(crece, 1),
    })
    verificar("§3.3", "Par 3: % comunas con padrón creciente", PAPER["par3_crece"], crece[2], 1)
    sube = t_pares.loc[t_pares["direccion_esperada"] == "sube", "pct_comunas_aciertan"]
    baja = t_pares.loc[t_pares["direccion_esperada"] == "baja", "pct_comunas_aciertan"]
    verificar("§3.3", "Rango acierto pares de subida (%)", f"{PAPER['tasa_sube'][0]}–{PAPER['tasa_sube'][1]}",
              f"{sube.min():.0f}–{sube.max():.0f}")
    verificar("§3.3", "Rango acierto pares de bajada (%)", f"{PAPER['tasa_baja'][0]}–{PAPER['tasa_baja'][1]}",
              f"{baja.min():.0f}–{baja.max():.0f}")

    # Distribución exacta (Poisson-binomial) y simulación Monte Carlo
    dist = np.array([1.0])
    for p in p_par:
        dist = np.convolve(dist, [1 - p, p])
    exacto_p7, exacto_p6o7 = dist[7], dist[6] + dist[7]
    rng = np.random.default_rng(SEMILLA)
    sim = (rng.random((N_SIM, 7)) < p_par).sum(axis=1)
    sim_p7, sim_p6o7 = (sim == 7).mean(), (sim >= 6).mean()
    obs7 = (df["aciertos"] == 7).sum()
    # El paper reporta una simulación sin semilla conocida: se acepta ±3 errores estándar de Monte Carlo
    ee = lambda p: 3 * np.sqrt(p * (1 - p) / N_SIM) * 100  # noqa: E731
    verificar("§3.3", "Simulación p(7/7) % (±3 EE Monte Carlo)", PAPER["sim_p7"], exacto_p7 * 100, 2, ee(exacto_p7))
    verificar("§3.3", "Simulación p(≥6/7) % (±3 EE Monte Carlo)", PAPER["sim_p6o7"], exacto_p6o7 * 100, 2, ee(exacto_p6o7))
    verificar("§3.3", "Exceso de comunas 7/7 sobre lo esperado (×), con p del paper",
              PAPER["sim_exceso_7"], obs7 / (n * PAPER["sim_p7"] / 100), 1)
    verificar("§3.3", "Exceso de comunas 7/7 sobre lo esperado (×), con p exacto",
              PAPER["sim_exceso_7"], obs7 / (n * exacto_p7), 1)
    t_sim = pd.DataFrame({
        "aciertos": range(8),
        "prob_exacta": dist.round(6),
        f"prob_simulada_{N_SIM}": [(sim == k).mean() for k in range(8)],
        "esperado_346": (dist * n).round(2),
        "observado": [(df["aciertos"] == k).sum() for k in range(8)],
    })

    # ── 4. Participación diferencial por categoría ───────────────────────────
    d = df.merge(dif, on="codigo_comuna", how="left")
    filas_t6 = []
    for k, _, _ in CATEGORIAS:
        g = d[d["categoria"] == k]
        vals = (len(g), g["part_vol_M"].mean(), g["part_vol_P"].mean(), g["diferencial_M_P"].mean(),
                (g["diferencial_M_P"] > 0).mean() * 100, g["consistencia_diferencial"].mean())
        filas_t6.append({"categoria": NOMBRE_PAPER[k], "N": vals[0], "part_M": round(vals[1], 1),
                         "part_P": round(vals[2], 1), "dif_MP": round(vals[3], 1),
                         "pct_M_mayor_P": round(vals[4], 1), "consistencia": round(vals[5], 3)})
        for nombre, pv, cv, dec in zip(["N", "Part. M", "Part. P", "Dif. M–P", "% M>P", "Consistencia"],
                                       PAPER["tabla6"][k], vals, [0, 1, 1, 1, 1, 3]):
            verificar("Tabla 6", f"{NOMBRE_PAPER[k]}: {nombre}", pv, cv, dec)
    t6 = pd.DataFrame(filas_t6)

    grupos = [d.loc[(d["categoria"] == k) & d["diferencial_M_P"].notna(), "diferencial_M_P"] for k, _, _ in CATEGORIAS]
    kw = kruskal(*grupos)
    verificar("§4.3", "Kruskal-Wallis dif. M–P entre categorías: p < 0,001", "sí", "sí" if kw.pvalue < 0.001 else "no")

    # Tabla 7: caída de participación mayo → noviembre 2021
    def tasa(cod, anio, tipo):
        s = part[(part["codigo_comuna"] == cod) & (part["año"] == anio) & (part["tipo_eleccion"] == tipo)]["tasa_participacion"]
        return s.mean() if len(s) else np.nan

    def tasa_nacional(anio, tipo):
        s = part[(part["año"] == anio) & (part["tipo_eleccion"] == tipo)]
        return s["votos_emitidos"].sum() / s["padron"].sum() * 100

    filas_t7 = []
    for comuna, (pm, pp, pc) in PAPER["tabla7"].items():
        cod = df.loc[df["nombre_comuna"] == comuna, "codigo_comuna"].iloc[0]
        m21, p21 = tasa(cod, 2021, "M"), tasa(cod, 2021, "P")
        filas_t7.append({"comuna": comuna, "part_may_2021": m21, "part_nov_2021": p21, "caida_pp": round(p21 - m21, 1)})
        verificar("Tabla 7", f"{comuna}: part. mayo 2021", pm, m21, 1)
        verificar("Tabla 7", f"{comuna}: part. nov. 2021", pp, p21, 1)
        verificar("Tabla 7", f"{comuna}: caída", pc, p21 - m21, 1)
    t7 = pd.DataFrame(filas_t7)
    solidas = df.loc[df["categoria"] == "solida", "nombre_comuna"]
    caida_9 = -t7[t7["comuna"].isin(solidas)]["caida_pp"].mean()
    caida_10 = -t7["caida_pp"].mean()
    verificar("§4.4", "Caída promedio 2021, 9 sólidas (como dice el texto)", PAPER["caida_prom_2021"], caida_9, 1)
    verificar("§4.4", "Caída promedio 2021, 10 comunas (incluye Chanco)", PAPER["caida_prom_2021"], caida_10, 1)
    s21 = part[part["año"] == 2021]
    caida_media_comunal = (s21[s21["tipo_eleccion"] == "M"]["tasa_participacion"].mean()
                           - s21[s21["tipo_eleccion"] == "P"]["tasa_participacion"].mean())
    var_agregada = tasa_nacional(2021, "P") - tasa_nacional(2021, "M")
    verificar("§4.4", "Caída nacional 2021 (promedio de tasas comunales)", PAPER["caida_nacional_2021"], caida_media_comunal, 1)
    verificar("§4.4", "Variación nacional 2021 (votos/padrón agregado; + = sube)", -PAPER["caida_nacional_2021"], var_agregada, 1)
    cods_sol = df.loc[df["categoria"] == "solida", "codigo_comuna"]
    p24 = np.mean([tasa(c, 2024, "M") for c in cods_sol])
    p25 = np.mean([tasa(c, 2025, "P") for c in cods_sol])
    verificar("§5.4", "Participación 2024M sólidas", PAPER["part_2024M_solidas"], p24, 1)
    verificar("§5.4", "Participación 2025P sólidas", PAPER["part_2025P_solidas"], p25, 1)

    # Tabla 5
    df = df.merge(rural[["CUT", "TIPO_COM", "CLASIFICACION"]], left_on="codigo_comuna", right_on="CUT", how="left")
    t5 = (df[df["aciertos"] == 7][["nombre_comuna", "region", "estrato_paper", "CLASIFICACION", "TIPO_COM",
                                   "amplitud_ciclo_promedio", "p_valor_binomial"]]
          .assign(region=lambda x: x["region"].map(REGION_CORTA))
          .sort_values("amplitud_ciclo_promedio", ascending=False))
    for comuna, (est, amp) in PAPER["tabla5"].items():
        fila = t5[t5["nombre_comuna"] == comuna].iloc[0]
        verificar("Tabla 5", f"{comuna}: estrato", est, fila["estrato_paper"])
        verificar("Tabla 5", f"{comuna}: amplitud %", amp, fila["amplitud_ciclo_promedio"], 2)
        verificar("Tabla 5", f"{comuna}: rural (TIPO_COM 3)", "Rural", fila["CLASIFICACION"])

    # ── 5. Robustez ──────────────────────────────────────────────────────────
    df["aciertos_sin_p3"] = df[[f"acierto_p{i}" for i in (1, 2, 4, 5, 6, 7)]].sum(axis=1)
    df["score_6pares"] = (df["aciertos_sin_p3"] / 6).round(4)

    def cat_6p(r):
        a = r["aciertos_sin_p3"]
        if a == 6:
            return "Confirmado (6p)" if r["amplitud_ciclo_promedio"] >= UMBRAL_AMPLITUD else "Amplitud insuf."
        return {5: "Probable (6p)", 4: "Sospecha moderada"}.get(a, "Sin patrón")

    df["categoria_6pares"] = df.apply(cat_6p, axis=1)
    sol_sin_p3 = df.loc[df["categoria"] == "solida", "aciertos_sin_p3"]
    verificar("§3.3", "Las 9 sólidas mantienen consistencia perfecta sin par 3", "sí",
              "sí" if (sol_sin_p3 == 6).all() else "no")
    for comuna in ["Paihuano", "Río Hurtado"]:
        cat = df.loc[df["nombre_comuna"] == comuna, "categoria_6pares"].iloc[0]
        verificar("§5.1", f"{comuna} sube a 'relevante' sin par 3", "Probable (6p)", cat)

    # Anexo A1: score sin par 3 ≥ 5/6, más las 4/6 que suben desde 4/7 (criterio deducido del archivo original)
    a1 = df[(df["aciertos_sin_p3"] >= 5) | ((df["aciertos_sin_p3"] == 4) & (df["aciertos"] == 4))]
    a1 = a1.sort_values(["score_6pares", "score_acarreo"], ascending=False)[
        ["nombre_comuna", "region", "score_acarreo", "score_6pares", "categoria_sospecha", "categoria_6pares", "amplitud_ciclo_promedio"]]
    a2 = vegetativo[vegetativo["score_acarreo"] >= round(6 / 7, 4)][
        ["nombre_comuna", "region", "score_acarreo", "categoria_sospecha", "score_vegetativo", "categoria_veg", "amplitud_ciclo_promedio"]]
    a3 = scoring[scoring["aciertos"] >= 5][["nombre_comuna", "region", "estrato", "score_acarreo", "categoria_sospecha", "amplitud_ciclo_promedio"]]

    # Tabla suplementaria (346 comunas)
    supl = pd.DataFrame({
        "Región": d["region"].map(REGION_CORTA),
        "Comuna": d["nombre_comuna"],
        "Estrato": df["estrato_paper"].values,
        "Score": d["aciertos"].astype(int).astype(str) + "/7",
        "Categoría": d["categoria"].map(NOMBRE_SUPL),
        "Amplitud promedio (%)": d["amplitud_ciclo_promedio"],
        "Diferencial M–P (pp)": d["diferencial_M_P"].round(2),
        "_orden": d["categoria"].map(ORDEN_CAT),
    }).sort_values(["_orden", "Diferencial M–P (pp)"], ascending=[True, False]).drop(columns="_orden")

    # ── Comparación con las tablas guardadas sin script ──────────────────────
    def igual(nuevo, archivo, claves):
        viejo = pd.read_csv(SIN_SCRIPT / archivo)
        if "score_6pares" in viejo:  # el archivo original traía Antártica sin score_6pares (artefacto)
            viejo = viejo.dropna(subset=["score_6pares"])
        cols = [c for c in viejo.columns if c in nuevo.columns]
        a = nuevo[cols].sort_values(claves).reset_index(drop=True)
        b = viejo[cols].sort_values(claves).reset_index(drop=True)
        try:
            pd.testing.assert_frame_equal(a, b, check_dtype=False, rtol=1e-3)
            return "idéntica"
        except AssertionError as e:
            return "DISTINTA: " + str(e).splitlines()[0]

    comparaciones = {
        "tabla_suplementaria_ordenada.csv": igual(supl, "tabla_suplementaria_ordenada.csv", ["Región", "Comuna"]),
        "anexo_A1_cambios_6pares.csv": igual(a1, "anexo_A1_cambios_6pares.csv", ["region", "nombre_comuna"]),
        "anexo_A2_ajuste_vegetativo_6_7.csv": igual(a2, "anexo_A2_ajuste_vegetativo_6_7.csv", ["region", "nombre_comuna"]),
        "anexo_A3_comunas_5_7.csv": igual(a3, "anexo_A3_comunas_5_7.csv", ["region", "nombre_comuna"]),
        "scoring_con_estrato_corregido.csv (estrato_correcto)": "idéntica" if n_dif_estrato == 0 else f"DISTINTA en {n_dif_estrato} comunas",
    }

    # ── Exportar ─────────────────────────────────────────────────────────────
    TABLAS.mkdir(parents=True, exist_ok=True)
    df.assign(categoria_paper=df["categoria"].map(NOMBRE_PAPER))[
        ["codigo_comuna", "nombre_comuna", "region", "padron_2025", "estrato_paper", "aciertos", "score_acarreo",
         "p_valor_binomial", "amplitud_ciclo_promedio", "par_fallado", "delta_pct_par_fallado",
         "categoria_sospecha", "categoria_paper", "aciertos_sin_p3", "categoria_6pares", "CLASIFICACION"]
    ].to_csv(TABLAS / "paper_clasificacion_comunas.csv", index=False)
    t4.to_csv(TABLAS / "paper_tabla4_distribucion_score.csv", index=False)
    t5.to_csv(TABLAS / "paper_tabla5_solidas.csv", index=False)
    t6.to_csv(TABLAS / "paper_tabla6_diferencial_categoria.csv", index=False)
    t7.to_csv(TABLAS / "paper_tabla7_caida_2021.csv", index=False)
    t_pares.to_csv(TABLAS / "paper_tasas_acierto_por_par.csv", index=False)
    t_sim.to_csv(TABLAS / "paper_simulacion_score.csv", index=False)
    supl.to_csv(TABLAS / "tabla_suplementaria.csv", index=False, encoding="utf-8-sig")
    a1.to_csv(TABLAS / "anexo_A1_cambios_6pares.csv", index=False)
    a2.to_csv(TABLAS / "anexo_A2_ajuste_vegetativo_6_7.csv", index=False)
    a3.to_csv(TABLAS / "anexo_A3_comunas_5_7.csv", index=False)
    ver = pd.DataFrame(verificaciones, columns=["seccion", "elemento", "valor_paper", "valor_calculado", "coincide"])
    ver.to_csv(TABLAS / "paper_verificacion.csv", index=False)

    # ── Reporte ──────────────────────────────────────────────────────────────
    def fmt(v):
        return f"{v:.4g}" if isinstance(v, (float, np.floating)) else str(v)

    no = ver[ver["coincide"] == False]  # noqa: E712
    lineas = [
        "# Verificación de cifras del paper",
        "",
        "Generado por `scripts/03_clasificacion_y_robustez.py`. Compara el manuscrito del 22-09-2026 con los datos.",
        "",
        f"- Cifras verificadas: **{len(ver)}**; coinciden **{(ver['coincide'] == True).sum()}**; **no coinciden {len(no)}**.",  # noqa: E712
        f"- Kruskal-Wallis entre categorías: H = {kw.statistic:.1f}, p = {kw.pvalue:.2e}.",
        f"- Distribución nula con probabilidades empíricas por par: p(7/7) = {exacto_p7 * 100:.3f} % exacto "
        f"({sim_p7 * 100:.3f} % simulado, {N_SIM:,} iteraciones, semilla {SEMILLA}); "
        f"p(≥6/7) = {exacto_p6o7 * 100:.2f} % exacto ({sim_p6o7 * 100:.2f} % simulado).",
        f"- Participación nacional 2021: votos/padrón agregado {tasa_nacional(2021, 'M'):.1f} % (mayo) → "
        f"{tasa_nacional(2021, 'P'):.1f} % (noviembre); promedio de tasas comunales cae {caida_media_comunal:.1f} pp.",
        f"- Comunas 6/7 asignadas a 'fallo demográfico' (no se ajustan a la regla 'relevante' ni a 'interrupción'): "
        + "; ".join(f"{r.nombre_comuna} (par {int(r.par_fallado)}, Δ {r.delta_pct_par_fallado:+.2f} %)" for r in pares_demog.itertuples()),
        "",
        "## Tablas que antes no tenían script",
        "",
        *[f"- `{k}`: {v}" for k, v in comparaciones.items()],
        "",
        "## Cifras que NO coinciden con el manuscrito",
        "",
        "| Sección | Elemento | Paper | Datos |",
        "|---|---|---|---|",
        *[f"| {r.seccion} | {r.elemento} | {fmt(r.valor_paper)} | {fmt(r.valor_calculado)} |" for r in no.itertuples()],
        "",
        "## Tasas de acierto por par",
        "",
        t_pares.to_markdown(index=False),
        "",
        "Detalle completo: `resultados/tablas/paper_verificacion.csv`.",
    ]
    REPORTE.write_text("\n".join(lineas), encoding="utf-8")

    print("\n".join(lineas))


if __name__ == "__main__":
    main()
