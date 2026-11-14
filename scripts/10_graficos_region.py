"""
10_graficos_region.py

Gráficos del movimiento del padrón elección por elección para las comunas de una región, con sus tablas.

  - Un gráfico por comuna: padrón en las ocho elecciones de la secuencia (municipal en azul, presidencial en
    naranja). Cada tramo lleva su variación; los pares que no siguen la dirección esperada van en rojo
    discontinuo y marcados con ✗.
  - Un gráfico general: mapa de calor comuna × par con la variación del padrón (azul sube, rojo baja).

Lee resultados/tablas/tablas_por_region.csv (script 09) y el padrón de datos/procesados/.

Uso:   python scripts/10_graficos_region.py --region Coquimbo
       python scripts/10_graficos_region.py --todas
Salidas:
  resultados/figuras/region_<nombre>/00_general.png y NN_<comuna>.png
  resultados/graficos_region_<nombre>.md y .docx (gráficos y tablas; el .docx con pandoc)
  resultados/graficos_region_<nombre>.xlsx (tablas)
"""
import argparse
import subprocess
import unicodedata
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TABLA = ROOT / "resultados" / "tablas" / "tablas_por_region.csv"
PIVOT = ROOT / "datos" / "procesados" / "padron_comuna_eleccion_pivot_2012_2025.csv"

SECUENCIA = ["2012-10", "2013-11", "2016-10", "2017-11", "2021-05", "2021-11", "2024-10", "2025-11"]
TIPOS = ["M", "P", "M", "P", "M", "P", "M", "P"]
ETIQUETAS = ["M 2012", "P 2013", "M 2016", "P 2017", "M may 2021", "P nov 2021", "M 2024", "P 2025"]
NOMBRE_TIPO = {"M": "Municipal", "P": "Presidencial"}
PARES = ["2012M → 2013P", "2013P → 2016M", "2016M → 2017P", "2017P → 2021M",
         "2021M → 2021P", "2021P → 2024M", "2024M → 2025P"]
ESPERADO = ["baja", "sube", "baja", "sube", "baja", "sube", "baja"]

# Paleta (validada con el validador de la guía de visualización): categórica M/P, estado y divergente
SUPERFICIE, TINTA, TINTA_2, GRILLA = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e3df"
AZUL_M, NARANJA_P, LINEA, CRITICO = "#2a78d6", "#eb6834", "#8a8986", "#d03b3b"
DIVERGENTE = LinearSegmentedColormap.from_list(
    "baja_sube", ["#b8302f", "#e34948", "#f2b8b5", "#f0efec", "#9ec5f4", "#3987e5", "#1c5cab"])

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": GRILLA,
                     "axes.labelcolor": TINTA_2, "xtick.color": TINTA_2, "ytick.color": TINTA_2,
                     "figure.facecolor": SUPERFICIE, "axes.facecolor": SUPERFICIE, "savefig.facecolor": SUPERFICIE})


def num(x, d=2, signo=False):
    s = f"{abs(x):.{d}f}".replace(".", ",")
    if x < 0 and float(f"{abs(x):.{d}f}") != 0:
        return "–" + s
    return ("+" if signo and x > 0 else "") + s


def miles(x):
    return f"{int(round(x)):,}".replace(",", ".")


def slug(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().replace(" ", "_").replace("’", "")


def nombre_region(corta):
    return "Región Metropolitana" if corta == "Metropolitana" else f"Región de {corta}"


def grafico_comuna(r, padron, ruta):
    fig, ax = plt.subplots(figsize=(10, 5.2))
    x = np.arange(8)
    for i in range(7):  # tramos: gris si se cumple, rojo discontinuo si no
        cumple = r[f"cumple_p{i + 1}"] == 1
        ax.plot(x[i:i + 2], padron[i:i + 2], color=LINEA if cumple else CRITICO, lw=2,
                ls="-" if cumple else (0, (4, 3)), zorder=1, solid_capstyle="round")
        d = r[f"delta_pct_p{i + 1}"]
        texto = f"{num(d, signo=True)}%" if cumple else f"✗ {num(d, signo=True)}%"
        ym = max(padron[i], padron[i + 1])  # sobre el punto más alto del tramo, para no tapar la línea
        ax.annotate(texto, (i + 0.5, ym), xytext=(0, 10), textcoords="offset points", ha="center",
                    fontsize=9, color=TINTA if not cumple else TINTA_2, fontweight="bold" if not cumple else "normal")
    for i in range(8):
        m = TIPOS[i] == "M"
        ax.scatter(x[i], padron[i], s=70, marker="o" if m else "s", color=AZUL_M if m else NARANJA_P,
                   edgecolors=SUPERFICIE, linewidths=2, zorder=3)
    ax.set_xticks(x, ETIQUETAS)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: miles(v)))
    rango = padron.max() - padron.min()
    margen = max(rango * 0.15, padron.max() * 0.01)
    ax.set_ylim(padron.min() - margen, padron.max() + margen * 1.8)
    ax.set_ylabel("Electores en el padrón")
    ax.grid(axis="y", color=GRILLA, lw=0.8)
    ax.set_axisbelow(True)
    for lado in ("top", "right", "left"):
        ax.spines[lado].set_visible(False)
    ax.tick_params(length=0)
    fig.text(0.015, 0.965, f"{r['comuna']} · score {r['score']}/7 · {r['categoria']}", ha="left", va="top",
             fontsize=13, fontweight="bold", color=TINTA)
    fig.text(0.015, 0.905, "Padrón por elección. Se espera que suba hacia cada municipal y baje hacia cada "
             "presidencial.", ha="left", va="top", fontsize=9.5, color=TINTA_2)
    leyenda = [Line2D([], [], marker="o", ls="", color=AZUL_M, markersize=8, label="Municipal"),
               Line2D([], [], marker="s", ls="", color=NARANJA_P, markersize=8, label="Presidencial"),
               Line2D([], [], color=CRITICO, lw=2, ls=(0, (4, 3)), label="✗ Par no cumplido")]
    ax.legend(handles=leyenda, loc="upper left", bbox_to_anchor=(0, -0.09), ncol=3, frameon=False,
              fontsize=9, labelcolor=TINTA_2)
    fig.text(0.015, 0.01, "Fuente: SERVEL. Elaboración propia.", fontsize=8, color=TINTA_2)
    fig.tight_layout(rect=(0, 0.03, 1, 0.86))
    fig.savefig(ruta, dpi=200)
    plt.close(fig)


def grafico_general(c, corta, ruta):
    deltas = c[[f"delta_pct_p{i + 1}" for i in range(7)]].to_numpy()
    cumple = c[[f"cumple_p{i + 1}" for i in range(7)]].to_numpy()
    n = len(c)
    fig, ax = plt.subplots(figsize=(11, 0.48 * n + 2.6))
    lim = 6
    norm = TwoSlopeNorm(vmin=-lim, vcenter=0, vmax=lim)
    im = ax.imshow(np.clip(deltas, -lim, lim), cmap=DIVERGENTE, norm=norm, aspect="auto")
    for k in range(n):  # 2px de separación entre celdas
        ax.axhline(k + 0.5, color=SUPERFICIE, lw=2)
    for j in range(7):
        ax.axvline(j + 0.5, color=SUPERFICIE, lw=2)
    for k in range(n):
        for j in range(7):
            v = deltas[k, j]
            oscuro = abs(np.clip(v, -lim, lim)) > lim * 0.55
            dec = 2 if abs(v) < 0.1 else 1  # que –0,02 no aparezca como 0,0
            ax.text(j, k, (f"{num(v, dec, signo=True)}" + ("" if cumple[k, j] else " ✗")), ha="center",
                    va="center", fontsize=9, color="#ffffff" if oscuro else TINTA,
                    fontweight="normal" if cumple[k, j] else "bold")
    ax.set_xticks(range(7), [f"Par {j + 1}\n{PARES[j]}\n{'↓ se espera baja' if ESPERADO[j] == 'baja' else '↑ se espera sube'}" for j in range(7)], fontsize=8.5)
    ax.xaxis.tick_top()
    ax.set_yticks(range(n), [f"{a} ({s}/7)" for a, s in zip(c["comuna"], c["score"])])
    ax.tick_params(length=0)
    for lado in ax.spines.values():
        lado.set_visible(False)
    cb = fig.colorbar(im, ax=ax, fraction=0.025, pad=0.02)
    cb.set_label("Variación del padrón (%)", color=TINTA_2)
    cb.outline.set_visible(False)
    cb.ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(
        lambda v, _: (f"≥ +{lim}" if v >= lim else f"≤ –{lim}" if v <= -lim else num(v, 0, signo=True))))
    fig.suptitle(f"{nombre_region(corta)}: variación del padrón en cada par de elecciones", x=0.02, ha="left",
                 fontsize=13, fontweight="bold", color=TINTA)
    fig.text(0.02, 0.01, "Azul = el padrón sube; rojo = baja. ✗ = el padrón no se movió en la dirección esperada. "
             f"La escala de color se corta en ±{lim}%; el número de cada celda es el valor real. Comunas ordenadas "
             "por score y amplitud. Fuente: SERVEL. Elaboración propia.", fontsize=8, color=TINTA_2, wrap=True)
    fig.tight_layout(rect=(0, 0.04, 1, 0.97))
    fig.savefig(ruta, dpi=200)
    plt.close(fig)


def main(region: str) -> None:
    t = pd.read_csv(TABLA)
    regiones = {r.lower(): r for r in t["region"].unique()}
    if region.lower() not in regiones:
        raise SystemExit(f"Región no reconocida: {region}. Opciones: {', '.join(regiones.values())}")
    corta = regiones[region.lower()]
    c = t[t["region"] == corta].reset_index(drop=True)  # ya viene ordenada por score y amplitud
    pv = pd.read_csv(PIVOT).set_index("codigo_comuna")
    nombre = slug(corta)
    carpeta = ROOT / "resultados" / "figuras" / f"region_{nombre}"
    carpeta.mkdir(parents=True, exist_ok=True)
    md = ROOT / "resultados" / f"graficos_region_{nombre}.md"
    xlsx = ROOT / "resultados" / f"graficos_region_{nombre}.xlsx"

    # Tabla general (comuna × par)
    general = pd.DataFrame({"comuna": c["comuna"], "score": c["score"].astype(str) + "/7",
                            **{f"Par {j + 1} ({PARES[j]})": [num(v, 2, signo=True) + ("" if k else " ✗")
                                                              for v, k in zip(c[f"delta_pct_p{j + 1}"],
                                                                              c[f"cumple_p{j + 1}"])]
                               for j in range(7)}})
    grafico_general(c, corta, carpeta / "00_general.png")

    out = [f"# {nombre_region(corta)}: movimiento del padrón elección por elección", "",
           "Generado por `scripts/10_graficos_region.py`. Se espera que el padrón suba hacia cada elección municipal "
           "(M) y baje hacia cada presidencial (P). ✗ marca los pares en que el padrón no se movió en esa dirección. "
           "Las comunas se ordenan por score y, dentro de cada score, por amplitud.", "",
           "## Todas las comunas", "", f"![{nombre_region(corta)}](figuras/region_{nombre}/00_general.png)", "",
           "Variación del padrón en cada par (%)", "",
           "| Comuna | Score | " + " | ".join(f"P{j + 1} {PARES[j]}" for j in range(7)) + " |",
           "| --- | --- | " + " | ".join("---" for _ in range(7)) + " |"]
    out += ["| " + " | ".join(str(v) for v in fila) + " |" for fila in general.itertuples(index=False)]

    hojas = {"General": general}
    for k, r in c.iterrows():
        padron = pv.loc[r["codigo_comuna"], SECUENCIA].to_numpy(dtype=float)
        archivo = f"{k + 1:02d}_{slug(r['comuna'])}.png"
        grafico_comuna(r, padron, carpeta / archivo)
        filas = []
        for i in range(8):
            if i == 0:
                filas.append([ETIQUETAS[i], NOMBRE_TIPO[TIPOS[i]], miles(padron[i]), "—", "—", "—", "—"])
                continue
            dif = padron[i] - padron[i - 1]
            cumple = r[f"cumple_p{i}"] == 1
            filas.append([ETIQUETAS[i], NOMBRE_TIPO[TIPOS[i]], miles(padron[i]),
                          ("+" if dif > 0 else "–" if dif < 0 else "") + miles(abs(dif)),
                          num(r[f"delta_pct_p{i}"], 2, signo=True) + "%", ESPERADO[i - 1],
                          "sí" if cumple else "no ✗"])
        tabla = pd.DataFrame(filas, columns=["Elección", "Tipo", "Padrón", "Variación (electores)",
                                             "Variación (%)", "Se esperaba", "¿Cumple?"])
        hojas[r["comuna"][:31]] = tabla
        out += ["", f"## {r['comuna']}", "",
                f"Estrato {r['estrato']} · score {r['score']}/7 · {r['categoria']} · amplitud "
                f"{num(r['amplitud_pct'])}%", "", f"![{r['comuna']}](figuras/region_{nombre}/{archivo})", "",
                "| " + " | ".join(tabla.columns) + " |", "| " + " | ".join("---" for _ in tabla.columns) + " |"]
        out += ["| " + " | ".join(fila) + " |" for fila in tabla.itertuples(index=False)]
        no = r["pares_no_cumplidos"]
        out += ["", f"Pares no cumplidos: {no}." if no != "—" else "Cumple los siete pares."]

    md.write_text("\n".join(out) + "\n", encoding="utf-8")
    with pd.ExcelWriter(xlsx, engine="openpyxl") as xw:
        for nom, df in hojas.items():
            df.to_excel(xw, sheet_name=nom, index=False)
        for ws in xw.book.worksheets:
            for col in ws.columns:
                ws.column_dimensions[col[0].column_letter].width = min(max(10, max(len(str(x.value or ""))
                                                                                  for x in col) + 2), 40)
    docx = md.with_suffix(".docx")
    subprocess.run(["pandoc", md.name, "-o", docx.name, "--resource-path", "."], cwd=md.parent, check=True)
    print(f"✓ {len(c) + 1} gráficos en {carpeta.relative_to(ROOT)}; tablas en {md.relative_to(ROOT)}, "
          f"{docx.relative_to(ROOT)} y {xlsx.relative_to(ROOT)}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--region", help="nombre corto de la región, p. ej. Coquimbo")
    g.add_argument("--todas", action="store_true", help="todas las regiones del país")
    args = ap.parse_args()
    if args.todas:
        for r in pd.read_csv(TABLA)["region"].unique():
            main(r)
    else:
        main(args.region)
