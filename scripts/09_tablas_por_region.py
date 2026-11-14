"""
09_tablas_por_region.py

Tablas por región con las comunas ordenadas por score (de 7/7 hacia abajo) y, dentro de cada score, por
amplitud de mayor a menor. Para cada comuna se indican los pares en que no se cumple la hipótesis
(el padrón no se movió en la dirección esperada), con los años y la variación del padrón.

Usa la misma regla que scripts/03 (un par sin variación cuenta como no cumplido) y verifica que el
score reproducido coincida con resultados/tablas/paper_clasificacion_comunas.csv.

Salidas
  resultados/tablas/tablas_por_region.csv   una fila por comuna, con acierto y variación de cada par
  resultados/tablas_por_region.xlsx         una hoja por región, más «Pares» y «Resumen»
  resultados/tablas_por_region.md           tablas por región y explicación de los pares no cumplidos

Con --region NOMBRE (p. ej. --region Coquimbo) escribe además resultados/tabla_region_<nombre>.md y .xlsx,
con todas las comunas de esa región y el detalle de cada par.
"""
import argparse
import unicodedata
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
PIVOT = ROOT / "datos" / "procesados" / "padron_comuna_eleccion_pivot_2012_2025.csv"
CLAS = ROOT / "resultados" / "tablas" / "paper_clasificacion_comunas.csv"
OUT_CSV = ROOT / "resultados" / "tablas" / "tablas_por_region.csv"
OUT_XLSX = ROOT / "resultados" / "tablas_por_region.xlsx"
OUT_MD = ROOT / "resultados" / "tablas_por_region.md"

SECUENCIA = ["2012-10", "2013-11", "2016-10", "2017-11", "2021-05", "2021-11", "2024-10", "2025-11"]
ESPERADO = [-1, +1, -1, +1, -1, +1, -1]
UMBRAL_AMPLITUD = 1.5
PARES = ["2012M → 2013P", "2013P → 2016M", "2016M → 2017P", "2017P → 2021M",
         "2021M → 2021P", "2021P → 2024M", "2024M → 2025P"]
REGIONES = [("De Arica y Parinacota", "Arica y Parinacota"), ("De Tarapacá", "Tarapacá"),
            ("De Antofagasta", "Antofagasta"), ("De Atacama", "Atacama"), ("De Coquimbo", "Coquimbo"),
            ("De Valparaíso", "Valparaíso"), ("Metropolitana de Santiago", "Metropolitana"),
            ("Del Libertador General Bernardo O'Higgins", "O’Higgins"), ("Del Maule", "Maule"),
            ("De Ñuble", "Ñuble"), ("Del Biobío", "Biobío"), ("De la Araucanía", "La Araucanía"),
            ("De los Ríos", "Los Ríos"), ("De los Lagos", "Los Lagos"),
            ("De Aysén del General Carlos Ibáñez del Campo", "Aysén"),
            ("De Magallanes y de la Antártica Chilena", "Magallanes")]
# Contexto descriptivo de cada par (sin atribución causal)
CONTEXTO = {
    1: "Primer ciclo tras la inscripción automática (Ley 20.568, 2012). El padrón siguió creciendo en la mayoría "
       "de las comunas entre la municipal de 2012 y la presidencial de 2013.",
    2: "Par de subida con crecimiento vegetativo a favor. Casi todas las comunas cumplen; las que no cumplen "
       "tienen un padrón que bajó en tres años.",
    3: "El par más exigente. El padrón creció en el 82,1% de las comunas entre 2016 y 2017, también en regiones sin "
       "antecedentes de acarreo, lo que indica una expansión general del padrón en ese ciclo.",
    4: "Par de subida de cuatro años, con crecimiento vegetativo a favor. Lo cumplen nueve de cada diez comunas.",
    5: "Solo seis meses entre ambas elecciones (mayo y noviembre de 2021). El padrón nacional subió 0,40% y creció "
       "en el 61,3% de las comunas.",
    6: "Subida esperada entre 2021 y 2024. Entremedio hubo tres elecciones (plebiscito de 2022, consejeros "
       "constitucionales y plebiscito de 2023). En una de cada cuatro comunas el padrón bajó en el período.",
    7: "Ambas elecciones con voto obligatorio. El padrón creció en el 69,1% de las comunas entre la municipal de 2024 "
       "y la presidencial de 2025.",
}


def num(x, d=2, signo=False):
    s = f"{abs(x):.{d}f}".replace(".", ",")
    if x < 0 and float(f"{abs(x):.{d}f}") != 0:
        return "–" + s
    return ("+" if signo and x > 0 else "") + s


def categoria(score, amp):
    if score == 7:
        return "Consistencia perfecta, oscilación ≥ 1,5%" if amp >= UMBRAL_AMPLITUD else \
            "Consistencia perfecta, oscilación moderada"
    return {6: "Consistencia alta", 5: "Consistencia moderada"}.get(score, "Consistencia baja")


def describir_fallo(i, delta):
    """Texto del par i (0–6) no cumplido: años, dirección esperada y variación observada."""
    esperado = "bajar" if ESPERADO[i] < 0 else "subir"
    mov = "sin cambio" if delta == 0 else f"{'subió' if delta > 0 else 'bajó'} {num(abs(delta))}%"
    leve = " (leve)" if abs(delta) <= UMBRAL_AMPLITUD else ""
    return f"Par {i + 1} ({PARES[i]}) {mov} en vez de {esperado}{leve}"


def tabla_region(salida, tasas, corta) -> None:
    """Archivos de una sola región: todas sus comunas, más el cumplimiento de cada par en la región."""
    s = salida[salida["region"] == corta]
    slug = unicodedata.normalize("NFKD", corta).encode("ascii", "ignore").decode().lower().replace(" ", "_")
    md, xlsx = ROOT / "resultados" / f"tabla_region_{slug}.md", ROOT / "resultados" / f"tabla_region_{slug}.xlsx"
    pares = pd.DataFrame({
        "par": range(1, 8), "transicion": PARES, "direccion_esperada": tasas["direccion_esperada"],
        "comunas_que_cumplen": [int(s[f"cumple_p{i + 1}"].sum()) for i in range(7)],
        "pct_region": [round(s[f"cumple_p{i + 1}"].mean() * 100, 1) for i in range(7)],
        "pct_pais": tasas["pct_comunas_cumplen"]})
    out = [f"# Región de {corta}: score de consistencia y pares no cumplidos", "",
           f"{len(s)} comunas, ordenadas por score (de 7/7 hacia abajo) y, dentro de cada score, por amplitud de mayor "
           "a menor. Un par no se cumple cuando el padrón no se movió en la dirección que predice la hipótesis de "
           "acarreo. Se marca como leve un par no cumplido con variación de 1,5% o menos. M = municipal; "
           "P = primera vuelta presidencial. Generado por `scripts/09_tablas_por_region.py --region`.", "",
           "| Comuna | Estrato | Score | Categoría | Amplitud (%) | Pares no cumplidos |",
           "| --- | --- | --- | --- | --- | --- |"]
    out += [f"| {r.comuna} | {r.estrato} | {r.score}/7 | {r.categoria} | {num(r.amplitud_pct)} | "
            f"{r.pares_no_cumplidos} |" for r in s.itertuples()]
    out += ["", "## Cumplimiento de cada par en la región", "",
            "| Par | Años | Se espera | Comunas que cumplen | En la región | En el país |",
            "| --- | --- | --- | --- | --- | --- |"]
    out += [f"| {r.par} | {r.transicion} | {r.direccion_esperada} | {r.comunas_que_cumplen} de {len(s)} | "
            f"{num(r.pct_region, 1)}% | {num(r.pct_pais, 1)}% |" for r in pares.itertuples()]
    md.write_text("\n".join(out) + "\n", encoding="utf-8")
    with pd.ExcelWriter(xlsx, engine="openpyxl") as xw:
        s.drop(columns=["region"]).to_excel(xw, sheet_name=corta[:31], index=False)
        pares.to_excel(xw, sheet_name="Pares", index=False)
        for ws in xw.book.worksheets:
            for col in ws.columns:
                ancho = max(len(str(c.value or "")) for c in col)
                ws.column_dimensions[col[0].column_letter].width = min(max(10, ancho + 2), 90)
            ws.freeze_panes = "B2"
    print(f"✓ {len(s)} comunas de {corta} → {md.relative_to(ROOT)}, {xlsx.relative_to(ROOT)}")


def main(region=None) -> None:
    pv = pd.read_csv(PIVOT)
    clas = pd.read_csv(CLAS)[["codigo_comuna", "nombre_comuna", "region", "estrato_paper", "aciertos",
                              "amplitud_ciclo_promedio"]]
    for i in range(7):
        a, b = pv[SECUENCIA[i]], pv[SECUENCIA[i + 1]]
        pv[f"cumple_p{i + 1}"] = (np.sign(b - a) == ESPERADO[i]).astype(int)
        pv[f"delta_pct_p{i + 1}"] = ((b - a) / a * 100).round(2)
    cols = [f"cumple_p{i + 1}" for i in range(7)] + [f"delta_pct_p{i + 1}" for i in range(7)]
    df = clas.merge(pv[["codigo_comuna"] + cols], on="codigo_comuna", how="left", validate="1:1")
    df["score"] = df[[f"cumple_p{i + 1}" for i in range(7)]].sum(axis=1).astype(int)
    assert len(df) == 346 and (df["score"] == df["aciertos"]).all(), "El score no reproduce el del script 03"
    df["categoria"] = [categoria(s, a) for s, a in zip(df["score"], df["amplitud_ciclo_promedio"])]
    df["region_corta"] = df["region"].map(dict(REGIONES))
    df["nombre_comuna"] = df["nombre_comuna"].str.replace("'", "’")
    df["pares_no_cumplidos"] = df.apply(
        lambda r: "; ".join(describir_fallo(i, r[f"delta_pct_p{i + 1}"]) for i in range(7)
                            if r[f"cumple_p{i + 1}"] == 0) or "—", axis=1)
    df["orden_region"] = df["region"].map({r: k for k, (r, _) in enumerate(REGIONES)})
    df = df.sort_values(["orden_region", "score", "amplitud_ciclo_promedio", "nombre_comuna"],
                        ascending=[True, False, False, True])

    # ── CSV ──
    salida = df[["region_corta", "nombre_comuna", "codigo_comuna", "estrato_paper", "score", "categoria",
                 "amplitud_ciclo_promedio"] + cols + ["pares_no_cumplidos"]].rename(
        columns={"region_corta": "region", "nombre_comuna": "comuna", "estrato_paper": "estrato",
                 "amplitud_ciclo_promedio": "amplitud_pct"})
    salida.to_csv(OUT_CSV, index=False)

    # ── Tasas por par (nacional y por región) ──
    tasas = pd.DataFrame({
        "par": range(1, 8), "transicion": PARES,
        "direccion_esperada": ["baja" if e < 0 else "sube" for e in ESPERADO],
        "pct_comunas_cumplen": [round(df[f"cumple_p{i + 1}"].mean() * 100, 1) for i in range(7)],
        "comunas_no_cumplen": [int((df[f"cumple_p{i + 1}"] == 0).sum()) for i in range(7)],
        "contexto": [CONTEXTO[i + 1] for i in range(7)]})
    resumen = []
    for r, corta in REGIONES:
        d = df[df["region"] == r]
        fallos = {i + 1: int((d[f"cumple_p{i + 1}"] == 0).sum()) for i in range(7)}
        peor = max(fallos, key=fallos.get)
        resumen.append({"region": corta, "comunas": len(d),
                        **{f"score_{s}": int((d["score"] == s).sum()) for s in range(7, 1, -1)},
                        "par_mas_incumplido": f"Par {peor} ({PARES[peor - 1]})",
                        "comunas_que_no_cumplen_ese_par": fallos[peor]})
    resumen = pd.DataFrame(resumen)

    # ── Excel: una hoja por región ──
    with pd.ExcelWriter(OUT_XLSX, engine="openpyxl") as xw:
        resumen.to_excel(xw, sheet_name="Resumen", index=False)
        tasas.to_excel(xw, sheet_name="Pares", index=False)
        for _, corta in REGIONES:
            s = salida[salida["region"] == corta].drop(columns=["region"])
            s.to_excel(xw, sheet_name=corta[:31], index=False)
        for ws in xw.book.worksheets:
            for col in ws.columns:
                ancho = max(len(str(c.value or "")) for c in col)
                ws.column_dimensions[col[0].column_letter].width = min(max(10, ancho + 2), 90)
            ws.freeze_panes = "B2"

    # ── Markdown ──
    out = ["# Comunas por región: score de consistencia y pares no cumplidos", "",
           "Generado por `scripts/09_tablas_por_region.py`. En cada región, las comunas se ordenan por score (de 7/7 "
           "hacia abajo) y, dentro de cada score, por amplitud de mayor a menor. Un par no se cumple cuando el padrón "
           "no se movió en la dirección que predice la hipótesis de acarreo (sube hacia la municipal y baja hacia la "
           "presidencial). Se marca como leve un par no cumplido con variación de 1,5% o menos. M = municipal; "
           "P = primera vuelta presidencial.", "",
           "## Dónde no se cumple la hipótesis, par por par", "",
           "| Par | Años | Se espera | Comunas que cumplen | Contexto |", "| --- | --- | --- | --- | --- |"]
    out += [f"| {t.par} | {t.transicion} | {t.direccion_esperada} | {num(t.pct_comunas_cumplen, 1)}% "
            f"({346 - t.comunas_no_cumplen} de 346) | {t.contexto} |" for t in tasas.itertuples()]
    out += ["", "Los pares de bajada (1, 3, 5 y 7) concentran los incumplimientos, porque el padrón tiende a crecer "
            "en todas las comunas. Por eso el poder del indicador está en esos pares. Una comuna que cumple los "
            "siete muestra un padrón que baja hacia la presidencial en los cuatro ciclos, contra la tendencia general.",
            "", "## Resumen por región", "",
            "| Región | Comunas | 7/7 | 6/7 | 5/7 | 4/7 | 3/7 | 2/7 | Par que más se incumple |",
            "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    out += [f"| {r.region} | {r.comunas} | {r.score_7} | {r.score_6} | {r.score_5} | {r.score_4} | {r.score_3} | "
            f"{r.score_2} | {r.par_mas_incumplido}, {r.comunas_que_no_cumplen_ese_par} comunas |"
            for r in resumen.itertuples()]
    for _, corta in REGIONES:
        s = salida[salida["region"] == corta]
        out += ["", f"## {corta}", "", "| Comuna | Estrato | Score | Categoría | Amplitud (%) | Pares no cumplidos |",
                "| --- | --- | --- | --- | --- | --- |"]
        out += [f"| {r.comuna} | {r.estrato} | {r.score}/7 | {r.categoria} | {num(r.amplitud_pct)} | "
                f"{r.pares_no_cumplidos} |" for r in s.itertuples()]
    OUT_MD.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"✓ {len(salida)} comunas → {OUT_CSV.relative_to(ROOT)}, {OUT_XLSX.relative_to(ROOT)}, "
          f"{OUT_MD.relative_to(ROOT)}")
    if region:
        cortas = {c.lower(): c for _, c in REGIONES}
        if region.lower() not in cortas:
            raise SystemExit(f"Región no reconocida: {region}. Opciones: {', '.join(cortas.values())}")
        tabla_region(salida, tasas, cortas[region.lower()])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--region", help="nombre corto de la región, p. ej. Coquimbo")
    main(ap.parse_args().region)
