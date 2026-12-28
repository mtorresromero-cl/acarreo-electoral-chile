# Acarreo electoral en comunas pequeñas de Chile (2012–2025)

Datos, gráficos y código del artículo «Acarreo electoral en comunas pequeñas de Chile (2012–2025). Un indicador exploratorio desde la consistencia temporal del padrón», de Miguel Torres Romero, publicado en *Revista Enfoques*, 24(45), 1–22 (2026). DOI: [10.60728/a23z6g70](https://doi.org/10.60728/a23z6g70).

## Resumen

El estudio propone un indicador exploratorio de acarreo electoral, es decir, del traslado de domicilio electoral de votantes hacia una comuna para influir en su elección municipal. Si ese traslado ocurre, el padrón de la comuna debería subir antes de cada elección municipal y bajar antes de cada presidencial, cuando el incentivo desaparece.

Para cada una de las 346 comunas del país se cuenta en cuántos de los siete pares de elecciones consecutivas (municipal y presidencial, 2012–2025) el padrón se mueve en esa dirección. Ese puntaje de consistencia se contrasta con varios modelos nulos (binomial, probabilidades empíricas por par, permutación dentro de cada comuna y tendencia propia de cada comuna) y se relaciona con el diferencial de participación entre elecciones municipales y presidenciales del período de voto voluntario (2012–2021).

Las comunas se agrupan en cinco categorías.

| Categoría | Criterio | Comunas |
| --- | --- | --- |
| Consistencia perfecta, oscilación ≥ 1,5% | 7/7 y oscilación del padrón de al menos 1,5% | 9 |
| Consistencia perfecta, oscilación moderada | 7/7 con oscilación menor (Chanco, 1,30%) | 1 |
| Consistencia alta | 6/7 | 27 |
| Consistencia moderada | 5/7 | 58 |
| Consistencia baja | 4/7 o menos | 251 |

El indicador no prueba acarreo en ninguna comuna. Señala patrones del padrón compatibles con él, que pueden tener otras explicaciones y requieren verificación caso a caso.

Los resultados por comuna se pueden explorar en el [mapa interactivo](https://migueltorresromero.com/wp-content/uploads/acarreo/acarreo_interactivo.html).

## Fuentes de datos

| Archivo en `datos/crudos/` | Fuente | Uso |
| --- | --- | --- |
| `ESTADISTICAS-PADRON-ELECTORAL-HISTORICO-NACIONAL.xlsx` | Servicio Electoral de Chile (SERVEL), padrón electoral histórico | Padrón por comuna y elección |
| `participacion_2012_2025.csv` | SERVEL, participación por comuna | Diferencial de participación M–P |
| `resultados_presidenciales/` | SERVEL, primera vuelta presidencial 2013, 2017, 2021 y 2025 | Participación y votos |
| `resultados_alcaldes/` | SERVEL, elección de alcaldes 2012, 2016, 2021 y 2024 | Perfil político |
| `poblacion_2012_2025.csv` | Instituto Nacional de Estadísticas (INE), estimaciones y proyecciones de población 2002–2035 (base Censo 2017) | Población de 18 años o más |
| `ClasificacionComunasPNDR_Censo2024.xlsx` | Política Nacional de Desarrollo Rural, clasificación según el Censo 2024 | Variable de ruralidad |
| `comunas_prov_reg.csv` | Elaboración propia a partir de la división político-administrativa | Comuna, provincia y región |
| `cartografia_comunas/` | Cartografía comunal oficial | Mapas |

Los archivos de SERVEL se usan tal como se descargaron y no se modifican. Cinco de ellos pesan entre 52 y 64 MB.

## Datos generados

| Archivo | Contenido |
| --- | --- |
| `datos/procesados/padron_comuna_eleccion_2012_2025.csv` | Padrón por comuna y elección, en formato largo |
| `datos/procesados/padron_comuna_eleccion_pivot_2012_2025.csv` | El mismo padrón con una columna por elección |
| `resultados/tablas/paper_clasificacion_comunas.csv` | Puntaje, amplitud y categoría de cada comuna |
| `resultados/tablas/tablas_por_region.csv` | Cada comuna con la variación del padrón en los siete pares y los pares en que no se cumple la hipótesis |
| `resultados/tablas_por_region.md` y `.xlsx` | Las mismas tablas ordenadas por región y por puntaje |
| `resultados/tablas/` | Demás tablas del análisis (participación, perfil político, regresiones, modelos nulos) |
| `resultados/sin_script/tablas/` | Tablas de una etapa anterior del análisis que el script 03 usa como insumo |
| `resultados/figuras/region_<región>/` | Un gráfico por comuna de todo el país (346) con el padrón en las ocho elecciones y los pares no cumplidos marcados, más un mapa de calor por región |
| `resultados/graficos_region_<región>.md` y `.xlsx` | Los gráficos de cada región con sus tablas |
| `resultados/figuras/` | Demás figuras del análisis |
| `resultados/sin_script/figuras/` | Figuras de una etapa anterior del análisis, generadas fuera de esta cadena de scripts |

## Código

Los scripts se corren en orden desde la raíz del proyecto. Cada uno lee las salidas del anterior.

| Script | Qué hace |
| --- | --- |
| `01_exportar_padron_comunal.py` | Lee el Excel del SERVEL y arma el padrón por comuna y elección |
| `02_analisis_principal.ipynb` | Puntaje de consistencia, tests, participación, perfil político y regresión |
| `03_clasificacion_y_robustez.py` | Estratos, categorías, simulación y Kruskal-Wallis |
| `09_tablas_por_region.py` | Tablas por región con los pares en que no se cumple la hipótesis |
| `10_graficos_region.py` | Gráficos por comuna y mapa de calor por región (`--todas` o `--region NOMBRE`) |

Se necesita Python 3.14.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m ipykernel install --user --name acarreo

python scripts/01_exportar_padron_comunal.py
jupyter nbconvert --to notebook --execute --inplace \
  --ExecutePreprocessor.kernel_name=acarreo --ExecutePreprocessor.timeout=1800 \
  scripts/02_analisis_principal.ipynb
python scripts/03_clasificacion_y_robustez.py
python scripts/09_tablas_por_region.py
python scripts/10_graficos_region.py --todas
```

## Cómo citar

Torres Romero, M. (2026). Acarreo electoral en comunas pequeñas de Chile (2012-2025): un indicador exploratorio desde la consistencia temporal del padrón. *Revista Enfoques*, *24*(45), 1–22. https://doi.org/10.60728/a23z6g70

## Licencia

© 2026 Miguel Torres Romero. Los datos, los gráficos y el código de este repositorio se publican bajo la licencia [Creative Commons Atribución 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.es). Se pueden copiar, redistribuir y adaptar para cualquier fin, incluso comercial, siempre que se cite al autor y el artículo, se enlace la licencia y se indique si se hicieron cambios. El texto completo está en `LICENSE`.

Los datos originales de `datos/crudos/` pertenecen a sus fuentes (SERVEL, INE y los organismos que se indican arriba) y se rigen por sus propias condiciones de uso.
