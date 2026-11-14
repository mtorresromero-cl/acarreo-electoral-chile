# Comunas por región: score de consistencia y pares no cumplidos

Generado por `scripts/09_tablas_por_region.py`. En cada región, las comunas se ordenan por score (de 7/7 hacia abajo) y, dentro de cada score, por amplitud de mayor a menor. Un par no se cumple cuando el padrón no se movió en la dirección que predice la hipótesis de acarreo (sube hacia la municipal y baja hacia la presidencial). Se marca como leve un par no cumplido con variación de 1,5% o menos. M = municipal; P = primera vuelta presidencial.

## Dónde no se cumple la hipótesis, par por par

| Par | Años | Se espera | Comunas que cumplen | Contexto |
| --- | --- | --- | --- | --- |
| 1 | 2012M → 2013P | baja | 37,0% (128 de 346) | Primer ciclo tras la inscripción automática (Ley 20.568, 2012). El padrón siguió creciendo en la mayoría de las comunas entre la municipal de 2012 y la presidencial de 2013. |
| 2 | 2013P → 2016M | sube | 97,4% (337 de 346) | Par de subida con crecimiento vegetativo a favor. Casi todas las comunas cumplen; las que no cumplen tienen un padrón que bajó en tres años. |
| 3 | 2016M → 2017P | baja | 17,9% (62 de 346) | El par más exigente. El padrón creció en el 82,1% de las comunas entre 2016 y 2017, también en regiones sin antecedentes de acarreo, lo que indica una expansión general del padrón en ese ciclo. |
| 4 | 2017P → 2021M | sube | 91,3% (316 de 346) | Par de subida de cuatro años, con crecimiento vegetativo a favor. Lo cumplen nueve de cada diez comunas. |
| 5 | 2021M → 2021P | baja | 37,9% (131 de 346) | Solo seis meses entre ambas elecciones (mayo y noviembre de 2021). El padrón nacional subió 0,40% y creció en el 61,3% de las comunas. |
| 6 | 2021P → 2024M | sube | 73,4% (254 de 346) | Subida esperada entre 2021 y 2024. Entremedio hubo tres elecciones (plebiscito de 2022, consejeros constitucionales y plebiscito de 2023). En una de cada cuatro comunas el padrón bajó en el período. |
| 7 | 2024M → 2025P | baja | 30,9% (107 de 346) | Ambas elecciones con voto obligatorio. El padrón creció en el 69,1% de las comunas entre la municipal de 2024 y la presidencial de 2025. |

Los pares de bajada (1, 3, 5 y 7) concentran los incumplimientos, porque el padrón tiende a crecer en todas las comunas. Por eso el poder del indicador está en esos pares. Una comuna que cumple los siete muestra un padrón que baja hacia la presidencial en los cuatro ciclos, contra la tendencia general.

## Resumen por región

| Región | Comunas | 7/7 | 6/7 | 5/7 | 4/7 | 3/7 | 2/7 | Par que más se incumple |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Arica y Parinacota | 4 | 0 | 0 | 3 | 0 | 1 | 0 | Par 4 (2017P → 2021M), 3 comunas |
| Tarapacá | 7 | 1 | 3 | 1 | 0 | 2 | 0 | Par 3 (2016M → 2017P), 3 comunas |
| Antofagasta | 9 | 0 | 0 | 2 | 4 | 3 | 0 | Par 1 (2012M → 2013P), 6 comunas |
| Atacama | 9 | 0 | 1 | 2 | 1 | 5 | 0 | Par 1 (2012M → 2013P), 6 comunas |
| Coquimbo | 15 | 1 | 1 | 2 | 3 | 7 | 1 | Par 3 (2016M → 2017P), 14 comunas |
| Valparaíso | 38 | 0 | 1 | 2 | 9 | 26 | 0 | Par 3 (2016M → 2017P), 37 comunas |
| Metropolitana | 52 | 0 | 0 | 8 | 10 | 31 | 3 | Par 1 (2012M → 2013P), 42 comunas |
| O’Higgins | 33 | 0 | 3 | 3 | 7 | 20 | 0 | Par 3 (2016M → 2017P), 30 comunas |
| Maule | 30 | 2 | 2 | 3 | 4 | 19 | 0 | Par 5 (2021M → 2021P), 26 comunas |
| Ñuble | 21 | 1 | 4 | 3 | 7 | 6 | 0 | Par 3 (2016M → 2017P), 16 comunas |
| Biobío | 33 | 1 | 1 | 3 | 10 | 16 | 2 | Par 3 (2016M → 2017P), 30 comunas |
| La Araucanía | 32 | 0 | 2 | 11 | 6 | 12 | 1 | Par 3 (2016M → 2017P), 31 comunas |
| Los Ríos | 12 | 0 | 1 | 2 | 2 | 6 | 1 | Par 3 (2016M → 2017P), 11 comunas |
| Los Lagos | 30 | 1 | 4 | 9 | 3 | 12 | 1 | Par 3 (2016M → 2017P), 25 comunas |
| Aysén | 10 | 3 | 1 | 1 | 2 | 3 | 0 | Par 3 (2016M → 2017P), 6 comunas |
| Magallanes | 11 | 0 | 3 | 3 | 2 | 2 | 1 | Par 4 (2017P → 2021M), 8 comunas |

## Arica y Parinacota

| Comuna | Estrato | Score | Categoría | Amplitud (%) | Pares no cumplidos |
| --- | --- | --- | --- | --- | --- |
| Camarones | E2 | 5/7 | Consistencia moderada | 16,87 | Par 4 (2017P → 2021M) bajó 15,68% en vez de subir; Par 6 (2021P → 2024M) bajó 14,08% en vez de subir |
| General Lagos | E1 | 5/7 | Consistencia moderada | 11,96 | Par 4 (2017P → 2021M) bajó 17,14% en vez de subir; Par 6 (2021P → 2024M) bajó 21,66% en vez de subir |
| Putre | E2 | 5/7 | Consistencia moderada | 9,79 | Par 4 (2017P → 2021M) bajó 2,99% en vez de subir; Par 6 (2021P → 2024M) bajó 15,95% en vez de subir |
| Arica | E6 | 3/7 | Consistencia baja | 2,79 | Par 1 (2012M → 2013P) subió 3,80% en vez de bajar; Par 3 (2016M → 2017P) subió 2,35% en vez de bajar; Par 5 (2021M → 2021P) subió 0,38% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,85% en vez de bajar |

## Tarapacá

| Comuna | Estrato | Score | Categoría | Amplitud (%) | Pares no cumplidos |
| --- | --- | --- | --- | --- | --- |
| Pica | E3 | 7/7 | Consistencia perfecta, oscilación ≥ 1,5% | 6,67 | — |
| Colchane | E2 | 6/7 | Consistencia alta | 16,25 | Par 6 (2021P → 2024M) bajó 14,70% en vez de subir |
| Huara | E2 | 6/7 | Consistencia alta | 11,97 | Par 6 (2021P → 2024M) bajó 54,23% en vez de subir |
| Camiña | E2 | 6/7 | Consistencia alta | 8,51 | Par 4 (2017P → 2021M) bajó 0,64% en vez de subir (leve) |
| Pozo Almonte | E3 | 5/7 | Consistencia moderada | 3,28 | Par 3 (2016M → 2017P) subió 0,23% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 2,00% en vez de bajar |
| Alto Hospicio | E5 | 3/7 | Consistencia baja | 9,28 | Par 1 (2012M → 2013P) subió 6,91% en vez de bajar; Par 3 (2016M → 2017P) subió 5,70% en vez de bajar; Par 5 (2021M → 2021P) subió 2,83% en vez de bajar; Par 7 (2024M → 2025P) subió 5,05% en vez de bajar |
| Iquique | E6 | 3/7 | Consistencia baja | 2,22 | Par 1 (2012M → 2013P) subió 2,62% en vez de bajar; Par 3 (2016M → 2017P) subió 1,62% en vez de bajar; Par 6 (2021P → 2024M) bajó 1,22% en vez de subir (leve); Par 7 (2024M → 2025P) subió 0,93% en vez de bajar (leve) |

## Antofagasta

| Comuna | Estrato | Score | Categoría | Amplitud (%) | Pares no cumplidos |
| --- | --- | --- | --- | --- | --- |
| Sierra Gorda | E1 | 5/7 | Consistencia moderada | 20,12 | Par 4 (2017P → 2021M) bajó 6,24% en vez de subir; Par 6 (2021P → 2024M) bajó 30,95% en vez de subir |
| Ollagüe | E1 | 5/7 | Consistencia moderada | 14,50 | Par 4 (2017P → 2021M) bajó 16,43% en vez de subir; Par 6 (2021P → 2024M) bajó 14,61% en vez de subir |
| María Elena | E3 | 4/7 | Consistencia baja | 4,89 | Par 2 (2013P → 2016M) bajó 5,09% en vez de subir; Par 4 (2017P → 2021M) bajó 3,59% en vez de subir; Par 6 (2021P → 2024M) bajó 17,16% en vez de subir |
| Calama | E5 | 4/7 | Consistencia baja | 2,18 | Par 1 (2012M → 2013P) subió 1,40% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,80% en vez de bajar; Par 7 (2024M → 2025P) subió 1,22% en vez de bajar (leve) |
| Taltal | E3 | 4/7 | Consistencia baja | 1,56 | Par 1 (2012M → 2013P) subió 0,01% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,36% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 1,80% en vez de subir |
| Tocopilla | E4 | 4/7 | Consistencia baja | 1,20 | Par 1 (2012M → 2013P) subió 0,37% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,78% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 3,20% en vez de subir |
| San Pedro de Atacama | E3 | 3/7 | Consistencia baja | 7,50 | Par 1 (2012M → 2013P) subió 0,78% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 3,93% en vez de bajar; Par 5 (2021M → 2021P) subió 1,18% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 2,72% en vez de bajar |
| Mejillones | E3 | 3/7 | Consistencia baja | 3,82 | Par 1 (2012M → 2013P) subió 0,27% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,61% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,37% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 2,50% en vez de bajar |
| Antofagasta | E6 | 3/7 | Consistencia baja | 3,65 | Par 1 (2012M → 2013P) subió 2,31% en vez de bajar; Par 3 (2016M → 2017P) subió 1,62% en vez de bajar; Par 5 (2021M → 2021P) subió 0,74% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,34% en vez de bajar (leve) |

## Atacama

| Comuna | Estrato | Score | Categoría | Amplitud (%) | Pares no cumplidos |
| --- | --- | --- | --- | --- | --- |
| Alto del Carmen | E2 | 6/7 | Consistencia alta | 3,17 | Par 6 (2021P → 2024M) bajó 3,69% en vez de subir |
| Tierra Amarilla | E3 | 5/7 | Consistencia moderada | 3,16 | Par 1 (2012M → 2013P) subió 0,12% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 0,74% en vez de subir (leve) |
| Chañaral | E3 | 5/7 | Consistencia moderada | 1,40 | Par 3 (2016M → 2017P) subió 0,78% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 4,49% en vez de subir |
| Diego de Almagro | E3 | 4/7 | Consistencia baja | 3,54 | Par 2 (2013P → 2016M) bajó 1,34% en vez de subir (leve); Par 4 (2017P → 2021M) bajó 3,93% en vez de subir; Par 6 (2021P → 2024M) bajó 11,70% en vez de subir |
| Caldera | E4 | 3/7 | Consistencia baja | 3,97 | Par 1 (2012M → 2013P) subió 1,42% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,85% en vez de bajar; Par 5 (2021M → 2021P) subió 1,61% en vez de bajar; Par 7 (2024M → 2025P) subió 1,64% en vez de bajar |
| Freirina | E3 | 3/7 | Consistencia baja | 2,67 | Par 1 (2012M → 2013P) subió 0,83% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,63% en vez de bajar; Par 5 (2021M → 2021P) subió 0,53% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 2,45% en vez de bajar |
| Copiapó | E5 | 3/7 | Consistencia baja | 2,59 | Par 1 (2012M → 2013P) subió 2,14% en vez de bajar; Par 3 (2016M → 2017P) subió 1,50% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,38% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,68% en vez de bajar |
| Huasco | E3 | 3/7 | Consistencia baja | 2,18 | Par 1 (2012M → 2013P) subió 0,53% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 2,10% en vez de bajar; Par 5 (2021M → 2021P) subió 0,54% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,91% en vez de bajar (leve) |
| Vallenar | E4 | 3/7 | Consistencia baja | 1,28 | Par 1 (2012M → 2013P) subió 1,26% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,40% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,35% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,84% en vez de bajar (leve) |

## Coquimbo

| Comuna | Estrato | Score | Categoría | Amplitud (%) | Pares no cumplidos |
| --- | --- | --- | --- | --- | --- |
| La Higuera | E2 | 7/7 | Consistencia perfecta, oscilación ≥ 1,5% | 4,75 | — |
| Andacollo | E3 | 6/7 | Consistencia alta | 0,59 | Par 3 (2016M → 2017P) subió 0,25% en vez de bajar (leve) |
| Paihuano | E3 | 5/7 | Consistencia moderada | 3,19 | Par 3 (2016M → 2017P) subió 0,89% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 0,02% en vez de subir (leve) |
| Río Hurtado | E2 | 5/7 | Consistencia moderada | 1,76 | Par 3 (2016M → 2017P) subió 0,89% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 2,92% en vez de subir |
| Punitaqui | E3 | 4/7 | Consistencia baja | 2,19 | Par 3 (2016M → 2017P) subió 1,87% en vez de bajar; Par 5 (2021M → 2021P) subió 0,18% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,37% en vez de bajar (leve) |
| Canela | E3 | 4/7 | Consistencia baja | 1,74 | Par 3 (2016M → 2017P) subió 2,18% en vez de bajar; Par 5 (2021M → 2021P) subió 1,72% en vez de bajar; Par 7 (2024M → 2025P) subió 0,03% en vez de bajar (leve) |
| Combarbalá | E3 | 4/7 | Consistencia baja | 0,84 | Par 1 (2012M → 2013P) subió 0,50% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,47% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 1,41% en vez de subir (leve) |
| La Serena | E6 | 3/7 | Consistencia baja | 5,03 | Par 1 (2012M → 2013P) subió 2,88% en vez de bajar; Par 3 (2016M → 2017P) subió 2,81% en vez de bajar; Par 5 (2021M → 2021P) subió 2,56% en vez de bajar; Par 7 (2024M → 2025P) subió 2,09% en vez de bajar |
| Coquimbo | E6 | 3/7 | Consistencia baja | 4,92 | Par 1 (2012M → 2013P) subió 2,62% en vez de bajar; Par 3 (2016M → 2017P) subió 2,48% en vez de bajar; Par 5 (2021M → 2021P) subió 2,00% en vez de bajar; Par 7 (2024M → 2025P) subió 2,33% en vez de bajar |
| Vicuña | E4 | 3/7 | Consistencia baja | 3,04 | Par 1 (2012M → 2013P) subió 1,61% en vez de bajar; Par 3 (2016M → 2017P) subió 1,82% en vez de bajar; Par 5 (2021M → 2021P) subió 0,54% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,65% en vez de bajar (leve) |
| Los Vilos | E4 | 3/7 | Consistencia baja | 2,66 | Par 1 (2012M → 2013P) subió 1,41% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,84% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 2,05% en vez de bajar; Par 7 (2024M → 2025P) subió 0,27% en vez de bajar (leve) |
| Salamanca | E4 | 3/7 | Consistencia baja | 2,52 | Par 1 (2012M → 2013P) subió 1,28% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 2,06% en vez de bajar; Par 5 (2021M → 2021P) subió 0,86% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,83% en vez de bajar (leve) |
| Ovalle | E5 | 3/7 | Consistencia baja | 2,32 | Par 1 (2012M → 2013P) subió 1,98% en vez de bajar; Par 3 (2016M → 2017P) subió 1,59% en vez de bajar; Par 5 (2021M → 2021P) subió 0,54% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,87% en vez de bajar (leve) |
| Illapel | E4 | 3/7 | Consistencia baja | 1,34 | Par 1 (2012M → 2013P) subió 0,95% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,05% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,25% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,53% en vez de bajar (leve) |
| Monte Patria | E4 | 2/7 | Consistencia baja | 1,32 | Par 1 (2012M → 2013P) subió 0,34% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,94% en vez de bajar; Par 5 (2021M → 2021P) subió 0,43% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 0,43% en vez de subir (leve); Par 7 (2024M → 2025P) subió 0,04% en vez de bajar (leve) |

## Valparaíso

| Comuna | Estrato | Score | Categoría | Amplitud (%) | Pares no cumplidos |
| --- | --- | --- | --- | --- | --- |
| Petorca | E3 | 6/7 | Consistencia alta | 1,02 | Par 3 (2016M → 2017P) subió 0,55% en vez de bajar (leve) |
| Juan Fernández | E1 | 5/7 | Consistencia moderada | 5,46 | Par 6 (2021P → 2024M) bajó 3,01% en vez de subir; Par 7 (2024M → 2025P) subió 0,89% en vez de bajar (leve) |
| Panquehue | E3 | 5/7 | Consistencia moderada | 2,60 | Par 3 (2016M → 2017P) subió 0,98% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,68% en vez de bajar (leve) |
| El Tabo | E4 | 4/7 | Consistencia baja | 11,00 | Par 3 (2016M → 2017P) subió 2,33% en vez de bajar; Par 5 (2021M → 2021P) subió 7,55% en vez de bajar; Par 7 (2024M → 2025P) subió 1,31% en vez de bajar (leve) |
| Zapallar | E3 | 4/7 | Consistencia baja | 6,35 | Par 3 (2016M → 2017P) subió 1,55% en vez de bajar; Par 5 (2021M → 2021P) subió 5,12% en vez de bajar; Par 7 (2024M → 2025P) subió 0,87% en vez de bajar (leve) |
| Papudo | E3 | 4/7 | Consistencia baja | 6,30 | Par 3 (2016M → 2017P) subió 2,33% en vez de bajar; Par 5 (2021M → 2021P) subió 3,39% en vez de bajar; Par 7 (2024M → 2025P) subió 2,25% en vez de bajar |
| Cartagena | E4 | 4/7 | Consistencia baja | 4,62 | Par 3 (2016M → 2017P) subió 1,96% en vez de bajar; Par 5 (2021M → 2021P) subió 2,76% en vez de bajar; Par 7 (2024M → 2025P) subió 1,02% en vez de bajar (leve) |
| Santo Domingo | E3 | 4/7 | Consistencia baja | 4,52 | Par 3 (2016M → 2017P) subió 0,82% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 2,90% en vez de bajar; Par 7 (2024M → 2025P) subió 1,45% en vez de bajar (leve) |
| Catemu | E3 | 4/7 | Consistencia baja | 1,54 | Par 1 (2012M → 2013P) subió 0,19% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,30% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,13% en vez de bajar (leve) |
| Los Andes | E5 | 4/7 | Consistencia baja | 1,39 | Par 1 (2012M → 2013P) subió 1,83% en vez de bajar; Par 3 (2016M → 2017P) subió 0,95% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,57% en vez de bajar (leve) |
| Calera | E4 | 4/7 | Consistencia baja | 1,08 | Par 1 (2012M → 2013P) subió 1,28% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,20% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,70% en vez de bajar (leve) |
| Valparaíso | E6 | 4/7 | Consistencia baja | 0,87 | Par 1 (2012M → 2013P) subió 0,44% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,39% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 1,96% en vez de subir |
| El Quisco | E4 | 3/7 | Consistencia baja | 8,49 | Par 1 (2012M → 2013P) subió 1,88% en vez de bajar; Par 3 (2016M → 2017P) subió 4,52% en vez de bajar; Par 5 (2021M → 2021P) subió 6,49% en vez de bajar; Par 7 (2024M → 2025P) subió 2,16% en vez de bajar |
| Algarrobo | E4 | 3/7 | Consistencia baja | 7,63 | Par 1 (2012M → 2013P) subió 0,16% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 2,16% en vez de bajar; Par 5 (2021M → 2021P) subió 7,45% en vez de bajar; Par 7 (2024M → 2025P) subió 1,48% en vez de bajar (leve) |
| Puchuncaví | E4 | 3/7 | Consistencia baja | 7,52 | Par 1 (2012M → 2013P) subió 1,43% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,57% en vez de bajar; Par 5 (2021M → 2021P) subió 4,54% en vez de bajar; Par 7 (2024M → 2025P) subió 2,99% en vez de bajar |
| La Cruz | E4 | 3/7 | Consistencia baja | 6,71 | Par 1 (2012M → 2013P) subió 2,85% en vez de bajar; Par 3 (2016M → 2017P) subió 2,69% en vez de bajar; Par 5 (2021M → 2021P) subió 2,76% en vez de bajar; Par 7 (2024M → 2025P) subió 1,60% en vez de bajar |
| Concón | E4 | 3/7 | Consistencia baja | 6,62 | Par 1 (2012M → 2013P) subió 3,22% en vez de bajar; Par 3 (2016M → 2017P) subió 3,90% en vez de bajar; Par 5 (2021M → 2021P) subió 3,52% en vez de bajar; Par 7 (2024M → 2025P) subió 2,58% en vez de bajar |
| Isla de Pascua | E3 | 3/7 | Consistencia baja | 6,10 | Par 1 (2012M → 2013P) subió 3,02% en vez de bajar; Par 3 (2016M → 2017P) subió 2,99% en vez de bajar; Par 5 (2021M → 2021P) subió 3,08% en vez de bajar; Par 7 (2024M → 2025P) subió 2,73% en vez de bajar |
| Quintero | E4 | 3/7 | Consistencia baja | 4,79 | Par 1 (2012M → 2013P) subió 1,27% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 2,58% en vez de bajar; Par 5 (2021M → 2021P) subió 1,77% en vez de bajar; Par 7 (2024M → 2025P) subió 1,05% en vez de bajar (leve) |
| Rinconada | E3 | 3/7 | Consistencia baja | 4,34 | Par 1 (2012M → 2013P) subió 0,53% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 2,07% en vez de bajar; Par 5 (2021M → 2021P) subió 1,43% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,47% en vez de bajar (leve) |
| Villa Alemana | E5 | 3/7 | Consistencia baja | 4,31 | Par 1 (2012M → 2013P) subió 1,58% en vez de bajar; Par 3 (2016M → 2017P) subió 2,04% en vez de bajar; Par 5 (2021M → 2021P) subió 1,97% en vez de bajar; Par 7 (2024M → 2025P) subió 1,32% en vez de bajar (leve) |
| Olmué | E4 | 3/7 | Consistencia baja | 3,74 | Par 1 (2012M → 2013P) subió 1,39% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 2,46% en vez de bajar; Par 5 (2021M → 2021P) subió 1,71% en vez de bajar; Par 7 (2024M → 2025P) subió 0,95% en vez de bajar (leve) |
| Limache | E4 | 3/7 | Consistencia baja | 3,61 | Par 1 (2012M → 2013P) subió 1,14% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,89% en vez de bajar; Par 5 (2021M → 2021P) subió 1,61% en vez de bajar; Par 7 (2024M → 2025P) subió 1,62% en vez de bajar |
| Casablanca | E4 | 3/7 | Consistencia baja | 3,55 | Par 1 (2012M → 2013P) subió 1,08% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,92% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 1,44% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,71% en vez de bajar |
| San Esteban | E4 | 3/7 | Consistencia baja | 3,22 | Par 1 (2012M → 2013P) subió 0,91% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,49% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 1,41% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,38% en vez de bajar (leve) |
| Calle Larga | E3 | 3/7 | Consistencia baja | 3,18 | Par 1 (2012M → 2013P) subió 0,58% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,80% en vez de bajar; Par 5 (2021M → 2021P) subió 1,37% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,18% en vez de bajar (leve) |
| Quilpué | E5 | 3/7 | Consistencia baja | 2,80 | Par 1 (2012M → 2013P) subió 2,26% en vez de bajar; Par 3 (2016M → 2017P) subió 1,68% en vez de bajar; Par 5 (2021M → 2021P) subió 0,89% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,81% en vez de bajar (leve) |
| La Ligua | E4 | 3/7 | Consistencia baja | 2,54 | Par 1 (2012M → 2013P) subió 1,59% en vez de bajar; Par 3 (2016M → 2017P) subió 1,56% en vez de bajar; Par 5 (2021M → 2021P) subió 1,04% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,50% en vez de bajar (leve) |
| Hijuelas | E4 | 3/7 | Consistencia baja | 2,36 | Par 1 (2012M → 2013P) subió 0,51% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,18% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,76% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,29% en vez de bajar (leve) |
| Quillota | E5 | 3/7 | Consistencia baja | 2,29 | Par 1 (2012M → 2013P) subió 1,86% en vez de bajar; Par 3 (2016M → 2017P) subió 1,17% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,52% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,23% en vez de bajar (leve) |
| Santa María | E3 | 3/7 | Consistencia baja | 2,15 | Par 1 (2012M → 2013P) subió 0,82% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,80% en vez de bajar; Par 5 (2021M → 2021P) subió 0,38% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,90% en vez de bajar (leve) |
| Putaendo | E3 | 3/7 | Consistencia baja | 1,98 | Par 1 (2012M → 2013P) subió 0,54% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,63% en vez de bajar; Par 5 (2021M → 2021P) subió 0,85% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,12% en vez de bajar (leve) |
| San Felipe | E5 | 3/7 | Consistencia baja | 1,68 | Par 1 (2012M → 2013P) subió 2,16% en vez de bajar; Par 3 (2016M → 2017P) subió 0,86% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,06% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,86% en vez de bajar (leve) |
| Llay-Llay | E4 | 3/7 | Consistencia baja | 1,59 | Par 1 (2012M → 2013P) subió 0,53% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,67% en vez de bajar; Par 5 (2021M → 2021P) subió 0,61% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,50% en vez de bajar (leve) |
| San Antonio | E5 | 3/7 | Consistencia baja | 1,31 | Par 1 (2012M → 2013P) subió 1,19% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,56% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,26% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,77% en vez de bajar (leve) |
| Nogales | E4 | 3/7 | Consistencia baja | 1,25 | Par 1 (2012M → 2013P) subió 0,28% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,58% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,08% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,44% en vez de bajar (leve) |
| Viña del Mar | E6 | 3/7 | Consistencia baja | 1,17 | Par 1 (2012M → 2013P) subió 1,17% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,32% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,21% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,64% en vez de bajar (leve) |
| Cabildo | E4 | 3/7 | Consistencia baja | 0,78 | Par 1 (2012M → 2013P) subió 0,43% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,71% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 0,12% en vez de subir (leve); Par 7 (2024M → 2025P) subió 0,43% en vez de bajar (leve) |

## Metropolitana

| Comuna | Estrato | Score | Categoría | Amplitud (%) | Pares no cumplidos |
| --- | --- | --- | --- | --- | --- |
| Alhué | E3 | 5/7 | Consistencia moderada | 4,37 | Par 2 (2013P → 2016M) bajó 7,47% en vez de subir; Par 7 (2024M → 2025P) subió 0,65% en vez de bajar (leve) |
| Recoleta | E5 | 5/7 | Consistencia moderada | 2,93 | Par 3 (2016M → 2017P) subió 0,71% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 3,02% en vez de subir |
| Lo Espejo | E5 | 5/7 | Consistencia moderada | 2,07 | Par 4 (2017P → 2021M) bajó 2,60% en vez de subir; Par 6 (2021P → 2024M) bajó 6,70% en vez de subir |
| Pedro Aguirre Cerda | E5 | 5/7 | Consistencia moderada | 1,62 | Par 4 (2017P → 2021M) bajó 2,57% en vez de subir; Par 6 (2021P → 2024M) bajó 4,93% en vez de subir |
| Conchalí | E5 | 5/7 | Consistencia moderada | 1,57 | Par 4 (2017P → 2021M) bajó 1,85% en vez de subir; Par 6 (2021P → 2024M) bajó 4,10% en vez de subir |
| Estación Central | E5 | 5/7 | Consistencia moderada | 1,24 | Par 2 (2013P → 2016M) bajó 0,79% en vez de subir (leve); Par 7 (2024M → 2025P) subió 1,40% en vez de bajar (leve) |
| La Reina | E5 | 5/7 | Consistencia moderada | 1,21 | Par 1 (2012M → 2013P) subió 0,33% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 1,75% en vez de subir |
| Macul | E5 | 5/7 | Consistencia moderada | 0,99 | Par 3 (2016M → 2017P) subió 0,20% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,31% en vez de bajar (leve) |
| Santiago | E6 | 4/7 | Consistencia baja | 5,62 | Par 1 (2012M → 2013P) subió 6,25% en vez de bajar; Par 3 (2016M → 2017P) subió 3,38% en vez de bajar; Par 7 (2024M → 2025P) subió 2,28% en vez de bajar |
| San Pedro | E3 | 4/7 | Consistencia baja | 3,77 | Par 3 (2016M → 2017P) subió 2,13% en vez de bajar; Par 5 (2021M → 2021P) subió 1,07% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,91% en vez de bajar (leve) |
| Calera de Tango | E4 | 4/7 | Consistencia baja | 3,03 | Par 1 (2012M → 2013P) subió 2,00% en vez de bajar; Par 3 (2016M → 2017P) subió 1,88% en vez de bajar; Par 5 (2021M → 2021P) subió 0,98% en vez de bajar (leve) |
| Lo Prado | E5 | 4/7 | Consistencia baja | 1,72 | Par 1 (2012M → 2013P) subió 0,26% en vez de bajar (leve); Par 4 (2017P → 2021M) bajó 1,72% en vez de subir; Par 6 (2021P → 2024M) bajó 4,90% en vez de subir |
| San Ramón | E5 | 4/7 | Consistencia baja | 1,71 | Par 1 (2012M → 2013P) subió 0,50% en vez de bajar (leve); Par 4 (2017P → 2021M) bajó 1,41% en vez de subir (leve); Par 6 (2021P → 2024M) bajó 6,27% en vez de subir |
| La Granja | E5 | 4/7 | Consistencia baja | 1,52 | Par 1 (2012M → 2013P) subió 0,10% en vez de bajar (leve); Par 4 (2017P → 2021M) bajó 1,33% en vez de subir (leve); Par 6 (2021P → 2024M) bajó 4,28% en vez de subir |
| Cerro Navia | E5 | 4/7 | Consistencia baja | 1,09 | Par 1 (2012M → 2013P) subió 0,27% en vez de bajar (leve); Par 4 (2017P → 2021M) bajó 0,74% en vez de subir (leve); Par 6 (2021P → 2024M) bajó 4,33% en vez de subir |
| Quinta Normal | E5 | 4/7 | Consistencia baja | 1,06 | Par 1 (2012M → 2013P) subió 1,27% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,20% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,79% en vez de bajar (leve) |
| San Joaquín | E5 | 4/7 | Consistencia baja | 1,05 | Par 4 (2017P → 2021M) bajó 1,44% en vez de subir (leve); Par 6 (2021P → 2024M) bajó 1,33% en vez de subir (leve); Par 7 (2024M → 2025P) subió 0,59% en vez de bajar (leve) |
| La Cisterna | E5 | 4/7 | Consistencia baja | 0,94 | Par 4 (2017P → 2021M) bajó 0,52% en vez de subir (leve); Par 6 (2021P → 2024M) bajó 0,55% en vez de subir (leve); Par 7 (2024M → 2025P) subió 1,45% en vez de bajar (leve) |
| Lampa | E5 | 3/7 | Consistencia baja | 10,21 | Par 1 (2012M → 2013P) subió 2,99% en vez de bajar; Par 3 (2016M → 2017P) subió 5,69% en vez de bajar; Par 5 (2021M → 2021P) subió 5,38% en vez de bajar; Par 7 (2024M → 2025P) subió 5,09% en vez de bajar |
| Padre Hurtado | E5 | 3/7 | Consistencia baja | 8,13 | Par 1 (2012M → 2013P) subió 3,37% en vez de bajar; Par 3 (2016M → 2017P) subió 4,00% en vez de bajar; Par 5 (2021M → 2021P) subió 4,41% en vez de bajar; Par 7 (2024M → 2025P) subió 3,38% en vez de bajar |
| Colina | E5 | 3/7 | Consistencia baja | 7,73 | Par 1 (2012M → 2013P) subió 3,34% en vez de bajar; Par 3 (2016M → 2017P) subió 5,65% en vez de bajar; Par 5 (2021M → 2021P) subió 3,99% en vez de bajar; Par 7 (2024M → 2025P) subió 3,95% en vez de bajar |
| Buin | E5 | 3/7 | Consistencia baja | 6,05 | Par 1 (2012M → 2013P) subió 2,81% en vez de bajar; Par 3 (2016M → 2017P) subió 3,55% en vez de bajar; Par 5 (2021M → 2021P) subió 3,55% en vez de bajar; Par 7 (2024M → 2025P) subió 2,34% en vez de bajar |
| Lo Barnechea | E5 | 3/7 | Consistencia baja | 5,96 | Par 1 (2012M → 2013P) subió 3,99% en vez de bajar; Par 3 (2016M → 2017P) subió 3,64% en vez de bajar; Par 5 (2021M → 2021P) subió 1,92% en vez de bajar; Par 7 (2024M → 2025P) subió 1,67% en vez de bajar |
| Quilicura | E6 | 3/7 | Consistencia baja | 5,09 | Par 1 (2012M → 2013P) subió 2,59% en vez de bajar; Par 3 (2016M → 2017P) subió 2,54% en vez de bajar; Par 5 (2021M → 2021P) subió 1,34% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 2,41% en vez de bajar |
| Paine | E5 | 3/7 | Consistencia baja | 5,07 | Par 1 (2012M → 2013P) subió 1,82% en vez de bajar; Par 3 (2016M → 2017P) subió 2,67% en vez de bajar; Par 5 (2021M → 2021P) subió 2,41% en vez de bajar; Par 7 (2024M → 2025P) subió 2,33% en vez de bajar |
| María Pinto | E3 | 3/7 | Consistencia baja | 5,03 | Par 1 (2012M → 2013P) subió 0,38% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,86% en vez de bajar; Par 5 (2021M → 2021P) subió 3,19% en vez de bajar; Par 7 (2024M → 2025P) subió 1,12% en vez de bajar (leve) |
| Curacaví | E4 | 3/7 | Consistencia baja | 4,71 | Par 1 (2012M → 2013P) subió 2,49% en vez de bajar; Par 3 (2016M → 2017P) subió 2,87% en vez de bajar; Par 5 (2021M → 2021P) subió 3,04% en vez de bajar; Par 7 (2024M → 2025P) subió 1,41% en vez de bajar (leve) |
| Isla de Maipo | E4 | 3/7 | Consistencia baja | 4,49 | Par 1 (2012M → 2013P) subió 1,78% en vez de bajar; Par 3 (2016M → 2017P) subió 2,07% en vez de bajar; Par 5 (2021M → 2021P) subió 2,29% en vez de bajar; Par 7 (2024M → 2025P) subió 1,60% en vez de bajar |
| Pirque | E4 | 3/7 | Consistencia baja | 4,32 | Par 1 (2012M → 2013P) subió 1,33% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 2,22% en vez de bajar; Par 5 (2021M → 2021P) subió 3,79% en vez de bajar; Par 7 (2024M → 2025P) subió 0,85% en vez de bajar (leve) |
| Puente Alto | E6 | 3/7 | Consistencia baja | 3,88 | Par 1 (2012M → 2013P) subió 3,82% en vez de bajar; Par 3 (2016M → 2017P) subió 2,19% en vez de bajar; Par 5 (2021M → 2021P) subió 0,85% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,31% en vez de bajar (leve) |
| Huechuraba | E5 | 3/7 | Consistencia baja | 3,86 | Par 1 (2012M → 2013P) subió 1,76% en vez de bajar; Par 3 (2016M → 2017P) subió 2,10% en vez de bajar; Par 5 (2021M → 2021P) subió 1,47% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,58% en vez de bajar |
| San Miguel | E5 | 3/7 | Consistencia baja | 3,46 | Par 1 (2012M → 2013P) subió 1,69% en vez de bajar; Par 3 (2016M → 2017P) subió 2,69% en vez de bajar; Par 5 (2021M → 2021P) subió 0,12% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 3,90% en vez de bajar |
| Independencia | E5 | 3/7 | Consistencia baja | 3,42 | Par 1 (2012M → 2013P) subió 3,84% en vez de bajar; Par 2 (2013P → 2016M) bajó 1,44% en vez de subir (leve); Par 3 (2016M → 2017P) subió 1,08% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,74% en vez de bajar |
| Tiltil | E4 | 3/7 | Consistencia baja | 3,38 | Par 1 (2012M → 2013P) subió 0,56% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,45% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,63% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,14% en vez de bajar (leve) |
| Talagante | E5 | 3/7 | Consistencia baja | 3,26 | Par 1 (2012M → 2013P) subió 3,00% en vez de bajar; Par 3 (2016M → 2017P) subió 1,76% en vez de bajar; Par 5 (2021M → 2021P) subió 1,37% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,19% en vez de bajar (leve) |
| Ñuñoa | E6 | 3/7 | Consistencia baja | 3,22 | Par 1 (2012M → 2013P) subió 2,51% en vez de bajar; Par 3 (2016M → 2017P) subió 1,54% en vez de bajar; Par 5 (2021M → 2021P) subió 0,91% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 3,44% en vez de bajar |
| Melipilla | E5 | 3/7 | Consistencia baja | 3,19 | Par 1 (2012M → 2013P) subió 1,71% en vez de bajar; Par 3 (2016M → 2017P) subió 2,02% en vez de bajar; Par 5 (2021M → 2021P) subió 0,87% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,48% en vez de bajar (leve) |
| El Monte | E4 | 3/7 | Consistencia baja | 3,16 | Par 1 (2012M → 2013P) subió 0,87% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,69% en vez de bajar; Par 5 (2021M → 2021P) subió 1,10% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,08% en vez de bajar (leve) |
| Las Condes | E6 | 3/7 | Consistencia baja | 2,94 | Par 1 (2012M → 2013P) subió 2,38% en vez de bajar; Par 3 (2016M → 2017P) subió 1,91% en vez de bajar; Par 5 (2021M → 2021P) subió 0,69% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,89% en vez de bajar (leve) |
| Peñaflor | E5 | 3/7 | Consistencia baja | 2,87 | Par 1 (2012M → 2013P) subió 1,49% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 2,06% en vez de bajar; Par 5 (2021M → 2021P) subió 1,21% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,81% en vez de bajar (leve) |
| Maipú | E6 | 3/7 | Consistencia baja | 2,58 | Par 1 (2012M → 2013P) subió 2,03% en vez de bajar; Par 3 (2016M → 2017P) subió 1,61% en vez de bajar; Par 5 (2021M → 2021P) subió 0,71% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,88% en vez de bajar (leve) |
| Pudahuel | E6 | 3/7 | Consistencia baja | 2,55 | Par 1 (2012M → 2013P) subió 1,62% en vez de bajar; Par 3 (2016M → 2017P) subió 1,28% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,49% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,91% en vez de bajar (leve) |
| Vitacura | E5 | 3/7 | Consistencia baja | 2,31 | Par 1 (2012M → 2013P) subió 1,76% en vez de bajar; Par 3 (2016M → 2017P) subió 0,77% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 1,99% en vez de subir; Par 7 (2024M → 2025P) subió 0,41% en vez de bajar (leve) |
| San José de Maipo | E4 | 3/7 | Consistencia baja | 1,90 | Par 1 (2012M → 2013P) subió 0,51% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,69% en vez de bajar; Par 5 (2021M → 2021P) subió 0,97% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,42% en vez de bajar (leve) |
| San Bernardo | E6 | 3/7 | Consistencia baja | 1,88 | Par 1 (2012M → 2013P) subió 2,17% en vez de bajar; Par 3 (2016M → 2017P) subió 1,18% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,16% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,89% en vez de bajar (leve) |
| Peñalolén | E6 | 3/7 | Consistencia baja | 1,85 | Par 1 (2012M → 2013P) subió 1,79% en vez de bajar; Par 3 (2016M → 2017P) subió 1,31% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 1,04% en vez de subir (leve); Par 7 (2024M → 2025P) subió 0,37% en vez de bajar (leve) |
| La Pintana | E5 | 3/7 | Consistencia baja | 1,77 | Par 1 (2012M → 2013P) subió 1,06% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,63% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 2,02% en vez de subir; Par 7 (2024M → 2025P) subió 0,35% en vez de bajar (leve) |
| Renca | E5 | 3/7 | Consistencia baja | 1,35 | Par 1 (2012M → 2013P) subió 0,88% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,29% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 1,13% en vez de subir (leve); Par 7 (2024M → 2025P) subió 0,72% en vez de bajar (leve) |
| La Florida | E6 | 3/7 | Consistencia baja | 1,30 | Par 1 (2012M → 2013P) subió 1,54% en vez de bajar; Par 3 (2016M → 2017P) subió 0,67% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,45% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,04% en vez de bajar (leve) |
| Providencia | E6 | 2/7 | Consistencia baja | 1,49 | Par 1 (2012M → 2013P) subió 3,48% en vez de bajar; Par 3 (2016M → 2017P) subió 0,83% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,37% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 1,04% en vez de subir (leve); Par 7 (2024M → 2025P) subió 0,55% en vez de bajar (leve) |
| El Bosque | E5 | 2/7 | Consistencia baja | 1,19 | Par 1 (2012M → 2013P) subió 0,10% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,10% en vez de bajar (leve); Par 4 (2017P → 2021M) bajó 1,19% en vez de subir (leve); Par 6 (2021P → 2024M) bajó 3,08% en vez de subir; Par 7 (2024M → 2025P) subió 0,08% en vez de bajar (leve) |
| Cerrillos | E5 | 2/7 | Consistencia baja | 0,99 | Par 1 (2012M → 2013P) subió 0,38% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,33% en vez de bajar (leve); Par 4 (2017P → 2021M) bajó 0,39% en vez de subir (leve); Par 6 (2021P → 2024M) bajó 1,60% en vez de subir; Par 7 (2024M → 2025P) subió 0,81% en vez de bajar (leve) |

## O’Higgins

| Comuna | Estrato | Score | Categoría | Amplitud (%) | Pares no cumplidos |
| --- | --- | --- | --- | --- | --- |
| La Estrella | E2 | 6/7 | Consistencia alta | 5,73 | Par 5 (2021M → 2021P) subió 1,63% en vez de bajar |
| Pumanque | E2 | 6/7 | Consistencia alta | 4,95 | Par 7 (2024M → 2025P) subió 0,20% en vez de bajar (leve) |
| Paredones | E3 | 6/7 | Consistencia alta | 3,55 | Par 3 (2016M → 2017P) subió 0,09% en vez de bajar (leve) |
| Navidad | E3 | 5/7 | Consistencia moderada | 7,15 | Par 3 (2016M → 2017P) subió 1,94% en vez de bajar; Par 5 (2021M → 2021P) subió 2,94% en vez de bajar |
| Placilla | E3 | 5/7 | Consistencia moderada | 2,65 | Par 5 (2021M → 2021P) subió 0,68% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,03% en vez de bajar (leve) |
| Lolol | E3 | 5/7 | Consistencia moderada | 1,97 | Par 3 (2016M → 2017P) subió 1,11% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,99% en vez de bajar (leve) |
| Litueche | E3 | 4/7 | Consistencia baja | 6,32 | Par 3 (2016M → 2017P) subió 0,22% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 1,74% en vez de bajar; Par 7 (2024M → 2025P) subió 1,03% en vez de bajar (leve) |
| Marchigüe | E3 | 4/7 | Consistencia baja | 3,70 | Par 3 (2016M → 2017P) subió 0,72% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 1,29% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 2,42% en vez de bajar |
| Codegua | E3 | 4/7 | Consistencia baja | 2,80 | Par 1 (2012M → 2013P) subió 0,14% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,81% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,44% en vez de bajar (leve) |
| Coinco | E3 | 4/7 | Consistencia baja | 2,59 | Par 1 (2012M → 2013P) subió 0,59% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,57% en vez de bajar; Par 5 (2021M → 2021P) subió 0,90% en vez de bajar (leve) |
| Olivar | E3 | 4/7 | Consistencia baja | 2,59 | Par 3 (2016M → 2017P) subió 1,51% en vez de bajar; Par 5 (2021M → 2021P) subió 0,57% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,43% en vez de bajar (leve) |
| Quinta de Tilcoco | E3 | 4/7 | Consistencia baja | 1,76 | Par 1 (2012M → 2013P) subió 0,37% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,43% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,50% en vez de bajar (leve) |
| Chépica | E3 | 4/7 | Consistencia baja | 1,39 | Par 3 (2016M → 2017P) subió 0,59% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,56% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,40% en vez de bajar (leve) |
| Pichilemu | E4 | 3/7 | Consistencia baja | 7,43 | Par 1 (2012M → 2013P) subió 1,57% en vez de bajar; Par 3 (2016M → 2017P) subió 2,74% en vez de bajar; Par 5 (2021M → 2021P) subió 5,42% en vez de bajar; Par 7 (2024M → 2025P) subió 1,63% en vez de bajar |
| Machalí | E4 | 3/7 | Consistencia baja | 7,06 | Par 1 (2012M → 2013P) subió 3,00% en vez de bajar; Par 3 (2016M → 2017P) subió 4,18% en vez de bajar; Par 5 (2021M → 2021P) subió 3,18% en vez de bajar; Par 7 (2024M → 2025P) subió 2,64% en vez de bajar |
| Las Cabras | E4 | 3/7 | Consistencia baja | 3,69 | Par 1 (2012M → 2013P) subió 0,12% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,37% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 2,14% en vez de bajar; Par 7 (2024M → 2025P) subió 1,59% en vez de bajar |
| Coltauco | E4 | 3/7 | Consistencia baja | 3,46 | Par 1 (2012M → 2013P) subió 0,80% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,66% en vez de bajar; Par 5 (2021M → 2021P) subió 1,32% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,40% en vez de bajar (leve) |
| Mostazal | E4 | 3/7 | Consistencia baja | 3,27 | Par 1 (2012M → 2013P) subió 0,97% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 2,07% en vez de bajar; Par 5 (2021M → 2021P) subió 1,05% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,29% en vez de bajar (leve) |
| Requínoa | E4 | 3/7 | Consistencia baja | 3,12 | Par 1 (2012M → 2013P) subió 1,28% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,96% en vez de bajar; Par 5 (2021M → 2021P) subió 1,29% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,66% en vez de bajar |
| Rengo | E5 | 3/7 | Consistencia baja | 2,65 | Par 1 (2012M → 2013P) subió 1,89% en vez de bajar; Par 3 (2016M → 2017P) subió 1,66% en vez de bajar; Par 5 (2021M → 2021P) subió 0,94% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,80% en vez de bajar |
| Graneros | E4 | 3/7 | Consistencia baja | 2,54 | Par 1 (2012M → 2013P) subió 1,52% en vez de bajar; Par 3 (2016M → 2017P) subió 1,07% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,69% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,44% en vez de bajar (leve) |
| Santa Cruz | E4 | 3/7 | Consistencia baja | 2,49 | Par 1 (2012M → 2013P) subió 2,17% en vez de bajar; Par 3 (2016M → 2017P) subió 1,68% en vez de bajar; Par 5 (2021M → 2021P) subió 1,27% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,00% en vez de bajar (leve) |
| San Vicente | E4 | 3/7 | Consistencia baja | 2,48 | Par 1 (2012M → 2013P) subió 1,29% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,92% en vez de bajar; Par 5 (2021M → 2021P) subió 0,88% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,08% en vez de bajar (leve) |
| Doñihue | E4 | 3/7 | Consistencia baja | 2,37 | Par 1 (2012M → 2013P) subió 0,66% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,48% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,94% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,86% en vez de bajar (leve) |
| Pichidegua | E4 | 3/7 | Consistencia baja | 2,29 | Par 1 (2012M → 2013P) subió 0,59% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,74% en vez de bajar; Par 5 (2021M → 2021P) subió 0,94% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,79% en vez de bajar (leve) |
| Chimbarongo | E4 | 3/7 | Consistencia baja | 2,22 | Par 1 (2012M → 2013P) subió 0,98% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,53% en vez de bajar; Par 5 (2021M → 2021P) subió 0,60% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,88% en vez de bajar (leve) |
| Peralillo | E3 | 3/7 | Consistencia baja | 2,21 | Par 1 (2012M → 2013P) subió 0,69% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,29% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,75% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,98% en vez de bajar (leve) |
| Palmilla | E3 | 3/7 | Consistencia baja | 1,98 | Par 1 (2012M → 2013P) subió 0,31% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,08% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 1,31% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,38% en vez de bajar (leve) |
| San Fernando | E5 | 3/7 | Consistencia baja | 1,97 | Par 1 (2012M → 2013P) subió 1,94% en vez de bajar; Par 3 (2016M → 2017P) subió 1,41% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,11% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,34% en vez de bajar (leve) |
| Rancagua | E6 | 3/7 | Consistencia baja | 1,95 | Par 1 (2012M → 2013P) subió 2,06% en vez de bajar; Par 3 (2016M → 2017P) subió 1,04% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,30% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,37% en vez de bajar (leve) |
| Nancagua | E4 | 3/7 | Consistencia baja | 1,85 | Par 1 (2012M → 2013P) subió 0,09% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,29% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,43% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,95% en vez de bajar (leve) |
| Malloa | E3 | 3/7 | Consistencia baja | 1,59 | Par 1 (2012M → 2013P) subió 0,02% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,39% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,66% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,35% en vez de bajar (leve) |
| Peumo | E3 | 3/7 | Consistencia baja | 1,37 | Par 1 (2012M → 2013P) subió 1,08% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,28% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,52% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,24% en vez de bajar (leve) |

## Maule

| Comuna | Estrato | Score | Categoría | Amplitud (%) | Pares no cumplidos |
| --- | --- | --- | --- | --- | --- |
| Pencahue | E3 | 7/7 | Consistencia perfecta, oscilación ≥ 1,5% | 2,67 | — |
| Chanco | E3 | 7/7 | Consistencia perfecta, oscilación moderada | 1,30 | — |
| Vichuquén | E2 | 6/7 | Consistencia alta | 4,65 | Par 6 (2021P → 2024M) bajó 4,05% en vez de subir |
| Licantén | E3 | 6/7 | Consistencia alta | 1,45 | Par 5 (2021M → 2021P) subió 0,50% en vez de bajar (leve) |
| Pelluhue | E3 | 5/7 | Consistencia moderada | 4,91 | Par 5 (2021M → 2021P) subió 0,82% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,80% en vez de bajar (leve) |
| Pelarco | E3 | 5/7 | Consistencia moderada | 3,87 | Par 3 (2016M → 2017P) subió 0,71% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 1,58% en vez de bajar |
| Empedrado | E2 | 5/7 | Consistencia moderada | 2,76 | Par 3 (2016M → 2017P) subió 0,30% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 2,19% en vez de subir |
| San Rafael | E3 | 4/7 | Consistencia baja | 4,31 | Par 3 (2016M → 2017P) subió 1,94% en vez de bajar; Par 5 (2021M → 2021P) subió 2,00% en vez de bajar; Par 7 (2024M → 2025P) subió 0,08% en vez de bajar (leve) |
| Río Claro | E3 | 4/7 | Consistencia baja | 3,37 | Par 3 (2016M → 2017P) subió 1,74% en vez de bajar; Par 5 (2021M → 2021P) subió 1,35% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,34% en vez de bajar (leve) |
| Villa Alegre | E4 | 4/7 | Consistencia baja | 2,89 | Par 3 (2016M → 2017P) subió 1,11% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 1,09% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,80% en vez de bajar (leve) |
| Curepto | E3 | 4/7 | Consistencia baja | 0,86 | Par 3 (2016M → 2017P) subió 0,35% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,19% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 1,75% en vez de subir |
| Maule | E4 | 3/7 | Consistencia baja | 9,63 | Par 1 (2012M → 2013P) subió 1,60% en vez de bajar; Par 3 (2016M → 2017P) subió 3,08% en vez de bajar; Par 5 (2021M → 2021P) subió 3,07% en vez de bajar; Par 7 (2024M → 2025P) subió 4,10% en vez de bajar |
| Colbún | E4 | 3/7 | Consistencia baja | 3,74 | Par 1 (2012M → 2013P) subió 0,33% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,83% en vez de bajar; Par 5 (2021M → 2021P) subió 1,47% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,60% en vez de bajar |
| Yerbas Buenas | E4 | 3/7 | Consistencia baja | 3,60 | Par 1 (2012M → 2013P) subió 0,12% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,65% en vez de bajar; Par 5 (2021M → 2021P) subió 1,75% en vez de bajar; Par 7 (2024M → 2025P) subió 0,97% en vez de bajar (leve) |
| Retiro | E4 | 3/7 | Consistencia baja | 3,42 | Par 1 (2012M → 2013P) subió 0,13% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,25% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 1,12% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,88% en vez de bajar |
| Curicó | E5 | 3/7 | Consistencia baja | 3,02 | Par 1 (2012M → 2013P) subió 2,06% en vez de bajar; Par 3 (2016M → 2017P) subió 1,55% en vez de bajar; Par 5 (2021M → 2021P) subió 0,62% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 2,09% en vez de bajar |
| Longaví | E4 | 3/7 | Consistencia baja | 2,84 | Par 1 (2012M → 2013P) subió 0,45% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,57% en vez de bajar; Par 5 (2021M → 2021P) subió 1,23% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,68% en vez de bajar |
| Teno | E4 | 3/7 | Consistencia baja | 2,84 | Par 1 (2012M → 2013P) subió 0,84% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 2,09% en vez de bajar; Par 5 (2021M → 2021P) subió 0,46% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,63% en vez de bajar |
| San Clemente | E4 | 3/7 | Consistencia baja | 2,71 | Par 1 (2012M → 2013P) subió 0,40% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,84% en vez de bajar; Par 5 (2021M → 2021P) subió 1,19% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,27% en vez de bajar (leve) |
| Romeral | E4 | 3/7 | Consistencia baja | 2,70 | Par 1 (2012M → 2013P) subió 0,58% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,20% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 1,55% en vez de bajar; Par 7 (2024M → 2025P) subió 1,24% en vez de bajar (leve) |
| San Javier | E4 | 3/7 | Consistencia baja | 2,62 | Par 1 (2012M → 2013P) subió 1,12% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,80% en vez de bajar; Par 5 (2021M → 2021P) subió 0,64% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,54% en vez de bajar |
| Talca | E6 | 3/7 | Consistencia baja | 2,31 | Par 1 (2012M → 2013P) subió 2,24% en vez de bajar; Par 3 (2016M → 2017P) subió 1,51% en vez de bajar; Par 5 (2021M → 2021P) subió 0,92% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,84% en vez de bajar |
| Molina | E4 | 3/7 | Consistencia baja | 2,25 | Par 1 (2012M → 2013P) subió 1,00% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,42% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,78% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,23% en vez de bajar (leve) |
| Rauco | E3 | 3/7 | Consistencia baja | 2,24 | Par 1 (2012M → 2013P) subió 0,09% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,15% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,58% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,83% en vez de bajar (leve) |
| Sagrada Familia | E4 | 3/7 | Consistencia baja | 2,06 | Par 1 (2012M → 2013P) subió 0,59% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,28% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,82% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,84% en vez de bajar (leve) |
| Linares | E5 | 3/7 | Consistencia baja | 1,96 | Par 1 (2012M → 2013P) subió 1,96% en vez de bajar; Par 3 (2016M → 2017P) subió 1,43% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,62% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,04% en vez de bajar (leve) |
| Hualañé | E3 | 3/7 | Consistencia baja | 1,90 | Par 1 (2012M → 2013P) subió 0,11% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,93% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,04% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,87% en vez de bajar (leve) |
| Parral | E4 | 3/7 | Consistencia baja | 1,62 | Par 1 (2012M → 2013P) subió 1,09% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,40% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,92% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,56% en vez de bajar (leve) |
| Constitución | E4 | 3/7 | Consistencia baja | 1,31 | Par 1 (2012M → 2013P) subió 0,96% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,25% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,37% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,65% en vez de bajar (leve) |
| Cauquenes | E4 | 3/7 | Consistencia baja | 0,76 | Par 1 (2012M → 2013P) subió 0,86% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,97% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,20% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,90% en vez de bajar (leve) |

## Ñuble

| Comuna | Estrato | Score | Categoría | Amplitud (%) | Pares no cumplidos |
| --- | --- | --- | --- | --- | --- |
| Portezuelo | E3 | 7/7 | Consistencia perfecta, oscilación ≥ 1,5% | 2,78 | — |
| Trehuaco | E3 | 6/7 | Consistencia alta | 4,20 | Par 6 (2021P → 2024M) bajó 4,13% en vez de subir |
| Ninhue | E3 | 6/7 | Consistencia alta | 3,67 | Par 6 (2021P → 2024M) bajó 4,01% en vez de subir |
| Cobquecura | E3 | 6/7 | Consistencia alta | 3,31 | Par 5 (2021M → 2021P) subió 0,34% en vez de bajar (leve) |
| El Carmen | E3 | 6/7 | Consistencia alta | 1,14 | Par 3 (2016M → 2017P) subió 0,77% en vez de bajar (leve) |
| San Fabián | E3 | 5/7 | Consistencia moderada | 3,40 | Par 3 (2016M → 2017P) subió 1,27% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,72% en vez de bajar (leve) |
| Pemuco | E3 | 5/7 | Consistencia moderada | 1,92 | Par 3 (2016M → 2017P) subió 2,04% en vez de bajar; Par 7 (2024M → 2025P) subió 0,01% en vez de bajar (leve) |
| Ránquil | E3 | 5/7 | Consistencia moderada | 1,59 | Par 5 (2021M → 2021P) subió 0,17% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,87% en vez de bajar (leve) |
| San Nicolás | E3 | 4/7 | Consistencia baja | 5,15 | Par 3 (2016M → 2017P) subió 1,61% en vez de bajar; Par 5 (2021M → 2021P) subió 0,68% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 2,37% en vez de bajar |
| Quillón | E4 | 4/7 | Consistencia baja | 3,27 | Par 3 (2016M → 2017P) subió 1,32% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 1,88% en vez de bajar; Par 7 (2024M → 2025P) subió 0,70% en vez de bajar (leve) |
| Coihueco | E4 | 4/7 | Consistencia baja | 3,13 | Par 3 (2016M → 2017P) subió 1,95% en vez de bajar; Par 5 (2021M → 2021P) subió 1,22% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,53% en vez de bajar |
| Pinto | E3 | 4/7 | Consistencia baja | 2,69 | Par 3 (2016M → 2017P) subió 1,30% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 1,71% en vez de bajar; Par 7 (2024M → 2025P) subió 0,93% en vez de bajar (leve) |
| Ñiquén | E3 | 4/7 | Consistencia baja | 2,49 | Par 3 (2016M → 2017P) subió 0,68% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 1,09% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,21% en vez de bajar (leve) |
| San Ignacio | E4 | 4/7 | Consistencia baja | 2,19 | Par 3 (2016M → 2017P) subió 1,87% en vez de bajar; Par 5 (2021M → 2021P) subió 0,78% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,63% en vez de bajar (leve) |
| Coelemu | E4 | 4/7 | Consistencia baja | 1,09 | Par 1 (2012M → 2013P) subió 0,43% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,74% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 1,89% en vez de subir |
| Chillán Viejo | E4 | 3/7 | Consistencia baja | 4,88 | Par 1 (2012M → 2013P) subió 1,70% en vez de bajar; Par 3 (2016M → 2017P) subió 2,34% en vez de bajar; Par 5 (2021M → 2021P) subió 1,11% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 2,05% en vez de bajar |
| Yungay | E4 | 3/7 | Consistencia baja | 2,19 | Par 1 (2012M → 2013P) subió 1,08% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 2,18% en vez de bajar; Par 5 (2021M → 2021P) subió 0,86% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,99% en vez de bajar (leve) |
| Chillán | E6 | 3/7 | Consistencia baja | 2,16 | Par 1 (2012M → 2013P) subió 1,79% en vez de bajar; Par 3 (2016M → 2017P) subió 1,55% en vez de bajar; Par 5 (2021M → 2021P) subió 0,83% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,99% en vez de bajar |
| Bulnes | E4 | 3/7 | Consistencia baja | 1,50 | Par 1 (2012M → 2013P) subió 0,60% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,28% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,53% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,97% en vez de bajar (leve) |
| San Carlos | E4 | 3/7 | Consistencia baja | 1,42 | Par 1 (2012M → 2013P) subió 0,68% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,59% en vez de bajar; Par 5 (2021M → 2021P) subió 0,22% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,90% en vez de bajar (leve) |
| Quirihue | E3 | 3/7 | Consistencia baja | 0,95 | Par 1 (2012M → 2013P) subió 0,73% en vez de bajar (leve); Par 2 (2013P → 2016M) bajó 0,05% en vez de subir (leve); Par 3 (2016M → 2017P) subió 1,38% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 1,50% en vez de subir (leve) |

## Biobío

| Comuna | Estrato | Score | Categoría | Amplitud (%) | Pares no cumplidos |
| --- | --- | --- | --- | --- | --- |
| Quilaco | E2 | 7/7 | Consistencia perfecta, oscilación ≥ 1,5% | 2,03 | — |
| Antuco | E2 | 6/7 | Consistencia alta | 2,16 | Par 3 (2016M → 2017P) subió 1,42% en vez de bajar (leve) |
| Alto Biobío | E3 | 5/7 | Consistencia moderada | 2,82 | Par 1 (2012M → 2013P) subió 0,80% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,47% en vez de bajar (leve) |
| San Rosendo | E2 | 5/7 | Consistencia moderada | 2,55 | Par 4 (2017P → 2021M) bajó 1,93% en vez de subir; Par 6 (2021P → 2024M) bajó 1,05% en vez de subir (leve) |
| Quilleco | E3 | 5/7 | Consistencia moderada | 1,37 | Par 3 (2016M → 2017P) subió 1,17% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 0,17% en vez de subir (leve) |
| Negrete | E3 | 4/7 | Consistencia baja | 2,55 | Par 1 (2012M → 2013P) subió 0,22% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,29% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,40% en vez de bajar (leve) |
| Santa Juana | E3 | 4/7 | Consistencia baja | 2,09 | Par 3 (2016M → 2017P) subió 1,00% en vez de bajar (leve); Par 5 (2021M → 2021P) sin cambio en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,38% en vez de bajar (leve) |
| Florida | E3 | 4/7 | Consistencia baja | 2,01 | Par 3 (2016M → 2017P) subió 0,74% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,95% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,46% en vez de bajar (leve) |
| Tirúa | E3 | 4/7 | Consistencia baja | 1,75 | Par 1 (2012M → 2013P) subió 0,12% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 2,43% en vez de bajar; Par 7 (2024M → 2025P) subió 1,30% en vez de bajar (leve) |
| Contulmo | E3 | 4/7 | Consistencia baja | 1,66 | Par 3 (2016M → 2017P) subió 0,95% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 1,02% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 0,34% en vez de subir (leve) |
| Penco | E4 | 4/7 | Consistencia baja | 1,18 | Par 1 (2012M → 2013P) subió 0,58% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,07% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,45% en vez de bajar (leve) |
| Lota | E4 | 4/7 | Consistencia baja | 1,10 | Par 3 (2016M → 2017P) subió 0,10% en vez de bajar (leve); Par 4 (2017P → 2021M) bajó 0,33% en vez de subir (leve); Par 6 (2021P → 2024M) bajó 4,76% en vez de subir |
| Mulchén | E4 | 4/7 | Consistencia baja | 1,00 | Par 1 (2012M → 2013P) subió 0,19% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,29% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 0,47% en vez de subir (leve) |
| Hualpén | E5 | 4/7 | Consistencia baja | 0,92 | Par 1 (2012M → 2013P) subió 0,70% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,33% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,61% en vez de bajar (leve) |
| Concepción | E6 | 4/7 | Consistencia baja | 0,55 | Par 1 (2012M → 2013P) subió 0,72% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,10% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,75% en vez de bajar (leve) |
| San Pedro de la Paz | E5 | 3/7 | Consistencia baja | 5,83 | Par 1 (2012M → 2013P) subió 2,58% en vez de bajar; Par 3 (2016M → 2017P) subió 2,70% en vez de bajar; Par 5 (2021M → 2021P) subió 2,14% en vez de bajar; Par 7 (2024M → 2025P) subió 2,39% en vez de bajar |
| Los Ángeles | E6 | 3/7 | Consistencia baja | 3,25 | Par 1 (2012M → 2013P) subió 2,16% en vez de bajar; Par 3 (2016M → 2017P) subió 2,02% en vez de bajar; Par 5 (2021M → 2021P) subió 1,15% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,75% en vez de bajar |
| Cabrero | E4 | 3/7 | Consistencia baja | 2,78 | Par 1 (2012M → 2013P) subió 0,62% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,87% en vez de bajar; Par 5 (2021M → 2021P) subió 0,80% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,00% en vez de bajar (leve) |
| Hualqui | E4 | 3/7 | Consistencia baja | 2,78 | Par 1 (2012M → 2013P) subió 0,16% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,96% en vez de bajar; Par 5 (2021M → 2021P) subió 0,88% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,63% en vez de bajar (leve) |
| Los Álamos | E4 | 3/7 | Consistencia baja | 2,57 | Par 1 (2012M → 2013P) sin cambio en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,49% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,94% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,74% en vez de bajar |
| Chiguayante | E5 | 3/7 | Consistencia baja | 2,51 | Par 1 (2012M → 2013P) subió 1,35% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,31% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,92% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,71% en vez de bajar (leve) |
| Tucapel | E3 | 3/7 | Consistencia baja | 2,40 | Par 1 (2012M → 2013P) subió 0,55% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,93% en vez de bajar; Par 5 (2021M → 2021P) subió 0,96% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,34% en vez de bajar (leve) |
| Coronel | E5 | 3/7 | Consistencia baja | 2,36 | Par 1 (2012M → 2013P) subió 0,86% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,63% en vez de bajar; Par 5 (2021M → 2021P) subió 0,65% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,40% en vez de bajar (leve) |
| Arauco | E4 | 3/7 | Consistencia baja | 1,84 | Par 1 (2012M → 2013P) subió 0,89% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,28% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,28% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,02% en vez de bajar (leve) |
| Cañete | E4 | 3/7 | Consistencia baja | 1,67 | Par 1 (2012M → 2013P) subió 1,42% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,34% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,84% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,88% en vez de bajar (leve) |
| Yumbel | E4 | 3/7 | Consistencia baja | 1,57 | Par 1 (2012M → 2013P) subió 0,15% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,11% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,52% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,02% en vez de bajar (leve) |
| Nacimiento | E4 | 3/7 | Consistencia baja | 1,25 | Par 1 (2012M → 2013P) subió 0,66% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,12% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 1,58% en vez de subir; Par 7 (2024M → 2025P) subió 0,51% en vez de bajar (leve) |
| Santa Bárbara | E3 | 3/7 | Consistencia baja | 1,24 | Par 1 (2012M → 2013P) subió 0,51% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 2,00% en vez de bajar; Par 5 (2021M → 2021P) subió 0,24% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,04% en vez de bajar (leve) |
| Curanilahue | E4 | 3/7 | Consistencia baja | 1,22 | Par 1 (2012M → 2013P) subió 0,58% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,93% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 2,92% en vez de subir; Par 7 (2024M → 2025P) subió 0,08% en vez de bajar (leve) |
| Tomé | E5 | 3/7 | Consistencia baja | 1,12 | Par 1 (2012M → 2013P) subió 0,51% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,02% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,33% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,52% en vez de bajar (leve) |
| Lebu | E4 | 3/7 | Consistencia baja | 1,10 | Par 1 (2012M → 2013P) subió 0,80% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,03% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 0,82% en vez de subir (leve); Par 7 (2024M → 2025P) subió 0,57% en vez de bajar (leve) |
| Laja | E4 | 2/7 | Consistencia baja | 0,72 | Par 1 (2012M → 2013P) subió 0,76% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,95% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,10% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 0,01% en vez de subir (leve); Par 7 (2024M → 2025P) subió 0,04% en vez de bajar (leve) |
| Talcahuano | E5 | 2/7 | Consistencia baja | 0,63 | Par 1 (2012M → 2013P) subió 0,61% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,48% en vez de bajar (leve); Par 4 (2017P → 2021M) bajó 0,62% en vez de subir (leve); Par 6 (2021P → 2024M) bajó 1,33% en vez de subir (leve); Par 7 (2024M → 2025P) subió 0,17% en vez de bajar (leve) |

## La Araucanía

| Comuna | Estrato | Score | Categoría | Amplitud (%) | Pares no cumplidos |
| --- | --- | --- | --- | --- | --- |
| Renaico | E3 | 6/7 | Consistencia alta | 2,25 | Par 3 (2016M → 2017P) subió 1,28% en vez de bajar (leve) |
| Perquenco | E3 | 6/7 | Consistencia alta | 1,97 | Par 3 (2016M → 2017P) subió 0,50% en vez de bajar (leve) |
| Cholchol | E3 | 5/7 | Consistencia moderada | 4,65 | Par 3 (2016M → 2017P) subió 1,29% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,49% en vez de bajar (leve) |
| Melipeuco | E3 | 5/7 | Consistencia moderada | 2,60 | Par 1 (2012M → 2013P) subió 0,11% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,15% en vez de bajar (leve) |
| Curarrehue | E3 | 5/7 | Consistencia moderada | 2,58 | Par 3 (2016M → 2017P) subió 0,82% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,05% en vez de bajar (leve) |
| Los Sauces | E3 | 5/7 | Consistencia moderada | 1,60 | Par 3 (2016M → 2017P) subió 0,39% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 1,05% en vez de subir (leve) |
| Lumaco | E3 | 5/7 | Consistencia moderada | 1,57 | Par 3 (2016M → 2017P) subió 0,58% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 4,82% en vez de subir |
| Teodoro Schmidt | E3 | 5/7 | Consistencia moderada | 1,32 | Par 1 (2012M → 2013P) subió 0,05% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,11% en vez de bajar (leve) |
| Ercilla | E3 | 5/7 | Consistencia moderada | 1,30 | Par 3 (2016M → 2017P) subió 0,39% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 0,26% en vez de subir (leve) |
| Galvarino | E3 | 5/7 | Consistencia moderada | 1,14 | Par 1 (2012M → 2013P) subió 0,33% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,91% en vez de bajar (leve) |
| Carahue | E4 | 5/7 | Consistencia moderada | 1,03 | Par 3 (2016M → 2017P) subió 1,44% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 2,28% en vez de subir |
| Saavedra | E3 | 5/7 | Consistencia moderada | 0,95 | Par 3 (2016M → 2017P) subió 0,95% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 0,41% en vez de subir (leve) |
| Toltén | E3 | 5/7 | Consistencia moderada | 0,94 | Par 3 (2016M → 2017P) subió 1,19% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 1,21% en vez de subir (leve) |
| Lonquimay | E3 | 4/7 | Consistencia baja | 1,58 | Par 1 (2012M → 2013P) subió 0,24% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,64% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 0,17% en vez de subir (leve) |
| Cunco | E4 | 4/7 | Consistencia baja | 1,34 | Par 3 (2016M → 2017P) subió 0,86% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,52% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,18% en vez de bajar (leve) |
| Angol | E4 | 4/7 | Consistencia baja | 1,14 | Par 1 (2012M → 2013P) subió 1,15% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,87% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,74% en vez de bajar (leve) |
| Traiguén | E4 | 4/7 | Consistencia baja | 1,00 | Par 3 (2016M → 2017P) subió 1,03% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 4,15% en vez de subir; Par 7 (2024M → 2025P) subió 0,20% en vez de bajar (leve) |
| Curacautín | E4 | 4/7 | Consistencia baja | 0,74 | Par 1 (2012M → 2013P) subió 0,04% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,02% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 0,66% en vez de subir (leve) |
| Gorbea | E4 | 4/7 | Consistencia baja | 0,70 | Par 3 (2016M → 2017P) subió 0,57% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 1,32% en vez de subir (leve); Par 7 (2024M → 2025P) subió 0,14% en vez de bajar (leve) |
| Pucón | E4 | 3/7 | Consistencia baja | 6,31 | Par 1 (2012M → 2013P) subió 1,95% en vez de bajar; Par 3 (2016M → 2017P) subió 3,04% en vez de bajar; Par 5 (2021M → 2021P) subió 4,43% en vez de bajar; Par 7 (2024M → 2025P) subió 1,26% en vez de bajar (leve) |
| Villarrica | E5 | 3/7 | Consistencia baja | 4,71 | Par 1 (2012M → 2013P) subió 1,40% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 2,37% en vez de bajar; Par 5 (2021M → 2021P) subió 2,22% en vez de bajar; Par 7 (2024M → 2025P) subió 2,24% en vez de bajar |
| Padre Las Casas | E5 | 3/7 | Consistencia baja | 3,60 | Par 1 (2012M → 2013P) subió 1,55% en vez de bajar; Par 3 (2016M → 2017P) subió 2,08% en vez de bajar; Par 5 (2021M → 2021P) subió 1,12% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,66% en vez de bajar |
| Vilcún | E4 | 3/7 | Consistencia baja | 2,92 | Par 1 (2012M → 2013P) subió 0,68% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,72% en vez de bajar; Par 5 (2021M → 2021P) subió 1,01% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,96% en vez de bajar |
| Lautaro | E4 | 3/7 | Consistencia baja | 2,71 | Par 1 (2012M → 2013P) subió 1,55% en vez de bajar; Par 3 (2016M → 2017P) subió 2,21% en vez de bajar; Par 5 (2021M → 2021P) subió 0,78% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,21% en vez de bajar (leve) |
| Pitrufquén | E4 | 3/7 | Consistencia baja | 2,54 | Par 1 (2012M → 2013P) subió 1,44% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,65% en vez de bajar; Par 5 (2021M → 2021P) subió 0,53% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,86% en vez de bajar (leve) |
| Temuco | E6 | 3/7 | Consistencia baja | 2,18 | Par 1 (2012M → 2013P) subió 1,64% en vez de bajar; Par 3 (2016M → 2017P) subió 1,37% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,47% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,71% en vez de bajar |
| Loncoche | E4 | 3/7 | Consistencia baja | 1,75 | Par 1 (2012M → 2013P) subió 0,71% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,95% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,18% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,02% en vez de bajar (leve) |
| Nueva Imperial | E4 | 3/7 | Consistencia baja | 1,46 | Par 1 (2012M → 2013P) subió 0,85% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,82% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,52% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,64% en vez de bajar (leve) |
| Freire | E4 | 3/7 | Consistencia baja | 1,37 | Par 1 (2012M → 2013P) subió 0,10% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,85% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,21% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,37% en vez de bajar (leve) |
| Purén | E3 | 3/7 | Consistencia baja | 1,15 | Par 1 (2012M → 2013P) subió 0,05% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,88% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,06% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 2,38% en vez de subir |
| Victoria | E4 | 3/7 | Consistencia baja | 0,94 | Par 1 (2012M → 2013P) subió 0,66% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,90% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 1,44% en vez de subir (leve); Par 7 (2024M → 2025P) subió 0,16% en vez de bajar (leve) |
| Collipulli | E4 | 2/7 | Consistencia baja | 1,00 | Par 1 (2012M → 2013P) subió 0,08% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,06% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,05% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 0,21% en vez de subir (leve); Par 7 (2024M → 2025P) subió 0,60% en vez de bajar (leve) |

## Los Ríos

| Comuna | Estrato | Score | Categoría | Amplitud (%) | Pares no cumplidos |
| --- | --- | --- | --- | --- | --- |
| Corral | E3 | 6/7 | Consistencia alta | 1,68 | Par 7 (2024M → 2025P) subió 0,16% en vez de bajar (leve) |
| Máfil | E3 | 5/7 | Consistencia moderada | 2,35 | Par 3 (2016M → 2017P) subió 1,15% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,50% en vez de bajar (leve) |
| La Unión | E4 | 5/7 | Consistencia moderada | 0,78 | Par 3 (2016M → 2017P) subió 0,96% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,63% en vez de bajar (leve) |
| Lago Ranco | E3 | 4/7 | Consistencia baja | 3,27 | Par 3 (2016M → 2017P) subió 1,32% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 1,72% en vez de bajar; Par 7 (2024M → 2025P) subió 1,80% en vez de bajar |
| Futrono | E4 | 4/7 | Consistencia baja | 2,47 | Par 1 (2012M → 2013P) subió 0,24% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,82% en vez de bajar; Par 5 (2021M → 2021P) subió 1,12% en vez de bajar (leve) |
| Mariquina | E4 | 3/7 | Consistencia baja | 3,34 | Par 1 (2012M → 2013P) subió 0,80% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,38% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,68% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,63% en vez de bajar |
| Valdivia | E5 | 3/7 | Consistencia baja | 2,49 | Par 1 (2012M → 2013P) subió 1,96% en vez de bajar; Par 3 (2016M → 2017P) subió 1,29% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,88% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,36% en vez de bajar (leve) |
| Panguipulli | E4 | 3/7 | Consistencia baja | 2,43 | Par 1 (2012M → 2013P) subió 0,28% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,70% en vez de bajar; Par 5 (2021M → 2021P) subió 1,09% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,93% en vez de bajar (leve) |
| Lanco | E4 | 3/7 | Consistencia baja | 2,04 | Par 1 (2012M → 2013P) subió 0,78% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,03% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,62% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,89% en vez de bajar (leve) |
| Los Lagos | E4 | 3/7 | Consistencia baja | 1,65 | Par 1 (2012M → 2013P) subió 0,65% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,93% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,21% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,55% en vez de bajar (leve) |
| Paillaco | E4 | 3/7 | Consistencia baja | 1,37 | Par 1 (2012M → 2013P) subió 0,65% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,23% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,20% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,76% en vez de bajar (leve) |
| Río Bueno | E4 | 2/7 | Consistencia baja | 0,93 | Par 1 (2012M → 2013P) subió 0,21% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,32% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,02% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 0,09% en vez de subir (leve); Par 7 (2024M → 2025P) subió 0,66% en vez de bajar (leve) |

## Los Lagos

| Comuna | Estrato | Score | Categoría | Amplitud (%) | Pares no cumplidos |
| --- | --- | --- | --- | --- | --- |
| Cochamó | E2 | 7/7 | Consistencia perfecta, oscilación ≥ 1,5% | 2,50 | — |
| Queilén | E3 | 6/7 | Consistencia alta | 2,86 | Par 6 (2021P → 2024M) bajó 1,81% en vez de subir |
| Quemchi | E3 | 6/7 | Consistencia alta | 1,63 | Par 3 (2016M → 2017P) subió 0,49% en vez de bajar (leve) |
| San Pablo | E3 | 6/7 | Consistencia alta | 1,57 | Par 3 (2016M → 2017P) subió 0,24% en vez de bajar (leve) |
| Fresia | E3 | 6/7 | Consistencia alta | 1,22 | Par 3 (2016M → 2017P) subió 1,42% en vez de bajar (leve) |
| Hualaihué | E3 | 5/7 | Consistencia moderada | 2,88 | Par 3 (2016M → 2017P) subió 2,37% en vez de bajar; Par 5 (2021M → 2021P) subió 0,94% en vez de bajar (leve) |
| Curaco de Vélez | E2 | 5/7 | Consistencia moderada | 2,43 | Par 6 (2021P → 2024M) bajó 1,03% en vez de subir (leve); Par 7 (2024M → 2025P) subió 0,51% en vez de bajar (leve) |
| Palena | E2 | 5/7 | Consistencia moderada | 2,17 | Par 1 (2012M → 2013P) subió 0,41% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 1,85% en vez de subir |
| Chaitén | E2 | 5/7 | Consistencia moderada | 2,15 | Par 2 (2013P → 2016M) bajó 0,67% en vez de subir (leve); Par 6 (2021P → 2024M) bajó 4,36% en vez de subir |
| San Juan de la Costa | E3 | 5/7 | Consistencia moderada | 2,05 | Par 3 (2016M → 2017P) subió 0,37% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,63% en vez de bajar (leve) |
| Quinchao | E3 | 5/7 | Consistencia moderada | 1,92 | Par 3 (2016M → 2017P) subió 0,19% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 6,00% en vez de subir |
| Puqueldón | E2 | 5/7 | Consistencia moderada | 1,54 | Par 3 (2016M → 2017P) subió 0,68% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 1,04% en vez de subir (leve) |
| Puerto Octay | E3 | 5/7 | Consistencia moderada | 1,37 | Par 3 (2016M → 2017P) subió 1,01% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,55% en vez de bajar (leve) |
| Maullín | E4 | 5/7 | Consistencia moderada | 1,00 | Par 3 (2016M → 2017P) subió 0,49% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 1,43% en vez de subir (leve) |
| Puyehue | E3 | 4/7 | Consistencia baja | 2,08 | Par 3 (2016M → 2017P) subió 1,02% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,81% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,02% en vez de bajar (leve) |
| Río Negro | E3 | 4/7 | Consistencia baja | 1,08 | Par 3 (2016M → 2017P) subió 0,56% en vez de bajar (leve); Par 5 (2021M → 2021P) sin cambio en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 1,79% en vez de subir |
| Purranque | E4 | 4/7 | Consistencia baja | 0,73 | Par 3 (2016M → 2017P) subió 0,50% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 1,21% en vez de subir (leve); Par 7 (2024M → 2025P) subió 0,48% en vez de bajar (leve) |
| Frutillar | E4 | 3/7 | Consistencia baja | 5,74 | Par 1 (2012M → 2013P) subió 2,57% en vez de bajar; Par 3 (2016M → 2017P) subió 2,62% en vez de bajar; Par 5 (2021M → 2021P) subió 2,68% en vez de bajar; Par 7 (2024M → 2025P) subió 2,96% en vez de bajar |
| Puerto Varas | E4 | 3/7 | Consistencia baja | 5,64 | Par 1 (2012M → 2013P) subió 2,28% en vez de bajar; Par 3 (2016M → 2017P) subió 3,76% en vez de bajar; Par 5 (2021M → 2021P) subió 3,66% en vez de bajar; Par 7 (2024M → 2025P) subió 1,96% en vez de bajar |
| Puerto Montt | E6 | 3/7 | Consistencia baja | 4,43 | Par 1 (2012M → 2013P) subió 2,78% en vez de bajar; Par 3 (2016M → 2017P) subió 2,21% en vez de bajar; Par 5 (2021M → 2021P) subió 1,69% en vez de bajar; Par 7 (2024M → 2025P) subió 2,74% en vez de bajar |
| Dalcahue | E3 | 3/7 | Consistencia baja | 4,24 | Par 1 (2012M → 2013P) subió 0,83% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 2,51% en vez de bajar; Par 5 (2021M → 2021P) subió 1,38% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,77% en vez de bajar |
| Quellón | E4 | 3/7 | Consistencia baja | 3,24 | Par 1 (2012M → 2013P) subió 0,94% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,92% en vez de bajar; Par 5 (2021M → 2021P) subió 0,84% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,50% en vez de bajar (leve) |
| Chonchi | E3 | 3/7 | Consistencia baja | 2,93 | Par 1 (2012M → 2013P) subió 0,52% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,60% en vez de bajar; Par 5 (2021M → 2021P) subió 1,27% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 2,00% en vez de bajar |
| Castro | E4 | 3/7 | Consistencia baja | 2,77 | Par 1 (2012M → 2013P) subió 2,67% en vez de bajar; Par 3 (2016M → 2017P) subió 2,04% en vez de bajar; Par 5 (2021M → 2021P) subió 1,14% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,79% en vez de bajar |
| Llanquihue | E4 | 3/7 | Consistencia baja | 2,45 | Par 1 (2012M → 2013P) subió 0,52% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,44% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,17% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,97% en vez de bajar (leve) |
| Futaleufú | E2 | 3/7 | Consistencia baja | 2,31 | Par 1 (2012M → 2013P) subió 1,30% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,61% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,75% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,53% en vez de bajar (leve) |
| Calbuco | E4 | 3/7 | Consistencia baja | 2,13 | Par 1 (2012M → 2013P) subió 0,83% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,70% en vez de bajar; Par 5 (2021M → 2021P) subió 0,30% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,87% en vez de bajar (leve) |
| Los Muermos | E4 | 3/7 | Consistencia baja | 1,81 | Par 1 (2012M → 2013P) subió 0,59% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 2,23% en vez de bajar; Par 5 (2021M → 2021P) subió 0,51% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 1,00% en vez de bajar (leve) |
| Osorno | E5 | 3/7 | Consistencia baja | 1,28 | Par 1 (2012M → 2013P) subió 1,06% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,01% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,04% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,95% en vez de bajar (leve) |
| Ancud | E4 | 2/7 | Consistencia baja | 1,21 | Par 1 (2012M → 2013P) subió 0,44% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,27% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,17% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 1,00% en vez de subir (leve); Par 7 (2024M → 2025P) subió 0,44% en vez de bajar (leve) |

## Aysén

| Comuna | Estrato | Score | Categoría | Amplitud (%) | Pares no cumplidos |
| --- | --- | --- | --- | --- | --- |
| Tortel | E1 | 7/7 | Consistencia perfecta, oscilación ≥ 1,5% | 10,29 | — |
| Lago Verde | E1 | 7/7 | Consistencia perfecta, oscilación ≥ 1,5% | 9,84 | — |
| O’Higgins | E1 | 7/7 | Consistencia perfecta, oscilación ≥ 1,5% | 8,56 | — |
| Guaitecas | E1 | 6/7 | Consistencia alta | 6,17 | Par 6 (2021P → 2024M) bajó 8,20% en vez de subir |
| Río Ibáñez | E2 | 5/7 | Consistencia moderada | 3,35 | Par 3 (2016M → 2017P) subió 3,18% en vez de bajar; Par 5 (2021M → 2021P) subió 1,85% en vez de bajar |
| Cisnes | E2 | 4/7 | Consistencia baja | 2,69 | Par 1 (2012M → 2013P) subió 0,59% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 2,11% en vez de bajar; Par 5 (2021M → 2021P) subió 1,60% en vez de bajar |
| Chile Chico | E3 | 4/7 | Consistencia baja | 1,31 | Par 1 (2012M → 2013P) subió 0,40% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,40% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 1,25% en vez de subir (leve) |
| Cochrane | E2 | 3/7 | Consistencia baja | 1,85 | Par 1 (2012M → 2013P) subió 1,25% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 2,35% en vez de bajar; Par 5 (2021M → 2021P) sin cambio en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,76% en vez de bajar (leve) |
| Aysén | E4 | 3/7 | Consistencia baja | 1,52 | Par 1 (2012M → 2013P) subió 0,77% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,46% en vez de bajar (leve); Par 5 (2021M → 2021P) subió 0,26% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 0,65% en vez de bajar (leve) |
| Coyhaique | E5 | 3/7 | Consistencia baja | 1,40 | Par 1 (2012M → 2013P) subió 1,07% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,38% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 0,02% en vez de subir (leve); Par 7 (2024M → 2025P) subió 1,31% en vez de bajar (leve) |

## Magallanes

| Comuna | Estrato | Score | Categoría | Amplitud (%) | Pares no cumplidos |
| --- | --- | --- | --- | --- | --- |
| Timaukel | E1 | 6/7 | Consistencia alta | 20,31 | Par 4 (2017P → 2021M) bajó 18,07% en vez de subir |
| Primavera | E1 | 6/7 | Consistencia alta | 9,95 | Par 4 (2017P → 2021M) bajó 5,30% en vez de subir |
| Río Verde | E1 | 6/7 | Consistencia alta | 7,59 | Par 6 (2021P → 2024M) bajó 4,27% en vez de subir |
| Torres del Paine | E1 | 5/7 | Consistencia moderada | 10,44 | Par 4 (2017P → 2021M) bajó 3,21% en vez de subir; Par 6 (2021P → 2024M) bajó 19,89% en vez de subir |
| Laguna Blanca | E1 | 5/7 | Consistencia moderada | 7,61 | Par 4 (2017P → 2021M) bajó 9,32% en vez de subir; Par 6 (2021P → 2024M) bajó 0,36% en vez de subir (leve) |
| Cabo de Hornos | E1 | 5/7 | Consistencia moderada | 5,15 | Par 4 (2017P → 2021M) bajó 0,21% en vez de subir (leve); Par 6 (2021P → 2024M) bajó 6,98% en vez de subir |
| San Gregorio | E1 | 4/7 | Consistencia baja | 14,26 | Par 4 (2017P → 2021M) bajó 9,42% en vez de subir; Par 6 (2021P → 2024M) bajó 17,90% en vez de subir; Par 7 (2024M → 2025P) subió 5,62% en vez de bajar |
| Natales | E4 | 4/7 | Consistencia baja | 2,43 | Par 1 (2012M → 2013P) subió 1,24% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 1,25% en vez de bajar (leve); Par 7 (2024M → 2025P) subió 2,24% en vez de bajar |
| Porvenir | E3 | 3/7 | Consistencia baja | 1,64 | Par 2 (2013P → 2016M) bajó 2,61% en vez de subir; Par 4 (2017P → 2021M) bajó 0,39% en vez de subir (leve); Par 6 (2021P → 2024M) bajó 4,85% en vez de subir; Par 7 (2024M → 2025P) subió 2,44% en vez de bajar |
| Punta Arenas | E5 | 3/7 | Consistencia baja | 1,09 | Par 1 (2012M → 2013P) subió 1,50% en vez de bajar (leve); Par 3 (2016M → 2017P) subió 0,63% en vez de bajar (leve); Par 6 (2021P → 2024M) bajó 0,20% en vez de subir (leve); Par 7 (2024M → 2025P) subió 1,25% en vez de bajar (leve) |
| Antártica | E1 | 2/7 | Consistencia baja | 13,73 | Par 2 (2013P → 2016M) bajó 12,04% en vez de subir; Par 3 (2016M → 2017P) subió 4,14% en vez de bajar; Par 4 (2017P → 2021M) bajó 25,69% en vez de subir; Par 6 (2021P → 2024M) bajó 29,18% en vez de subir; Par 7 (2024M → 2025P) subió 18,18% en vez de bajar |
