# Ideales del Teorema 4 con $7 \le m \le 12$

12 de diciembre de 2026. Claude Opus 5.5. Ningún humano revisó este texto.

Este control recorre el Teorema 4 de [INDUCCION.md](../INDUCCION.md) de punta a punta. Va de la configuración al ideal 3D. Sale del rango ya controlado: $m \in \{3, 4\}$, $T$ uniforme, $C \le 5$ y $V \le 3$.

## Resultados

- 30 configuraciones al azar, con $7 \le m \le 12$ y $6 \le n \le 33$. Las 30 pasaron.
- Cada una pasó `controlar_ideal` con los siete pares $(w, a)$ de `mezcla.PARES_PESOS`.
- 18 configuraciones tienen $T$ no uniforme: rectas solo de $T$ con 3 a 11 puntos.
- 18 configuraciones están en el cono $n \le 2m + 3$. Las otras 12 están arriba.
- Arriba del cono pasó también la cuadrícula inductiva del Teorema 4.
- Ningún vector cayó fuera de $R_m(n)$. Ninguno cayó en los Lemas 5, 6 o 7. Ninguno es $v_A$ ni $v_B$.
- z3 halló la cuadrícula relajada de cada vector en menos de 2 s.
- **No hay hallazgos graves.** Ninguna configuración llegó a un tope de tiempo o memoria.
- Extra: 60 configuraciones al azar más y 10 con carga $nm$. Las 70 pasaron.
- Controles negativos: el control falla si $G_T^0$ ignora las rectas largas de $T$.
- Cruce: `mezcla.controlar_configuracion`, sin cambios, aprobó las 12 configuraciones con $T$ uniforme.

## 1. $T$ no uniforme

**El marco admite rectas solo de $T$ con 3 o más puntos.** Las razones:

- MEZCLA, §1, declara libres las rectas solo de $Q$ y las rectas solo de $T$.
- La identidad de rebajas cobra en la cuadrícula solo las rectas mixtas (TRES_MAS_UNO, Lema 1).
- Los soportes de un solo color quedan en $G_Q$ y $G_T$. Una recta solo de $T$ cambia solo la serie de $T$.
- El Teorema 4 pide un $G_T^0$ puro con la serie de $T$ (INDUCCION, §4).
- D′ da ese $G_T^0$ para toda matroide simple de rango tres. Admite rectas de cualquier largo (informe de D′, Teorema A).
- El Lema 2 de MEZCLA da $\operatorname{rk}(T) = 3$ con $m \ge 3$. Usa solo $C \ge 1$.
- La clase relajada no usa (R3″). No pide unidades de $G_T^0$. El borde con $G_T^0$ usa solo (R4).
- La región $R_m(n)$ y los Lemas 5, 6 y 7 cuentan rectas mixtas. Una recta solo de $T$ no los cambia.
- INDUCCION, §5, lo dice: el Teorema 4 no supone $T$ pavimento.

`mezcla.controlar_configuracion` rechaza el tipo $(0, 3)$ por una lista fija de tipos. Es un límite del código, no de la teoría. La copia [control_ideales.py](control_ideales.py) admite los tipos $(0, s)$ con $s \ge 3$. Sigue rechazando las rectas de $Q$ con 4 puntos o más. Sigue rechazando las rectas mixtas fuera de $(3,1)$, $(2,2)$, $(2,1)$, $(1,2)$ y $(1,1)$. Las rectas $(1,3)$ y $(2,3)$ quedan fuera del marco.

## 2. Método

**Generador.** [generar.py](generar.py) arma rectas al azar. Dos rectas comparten a lo sumo un punto.

- $Q$ recibe ternas $(3,0)$. Así $Q$ es pavimento por construcción.
- $T$ recibe rectas solo de $T$ según un estilo:
  - `uniforme`: ninguna;
  - `largas`: 2 a 5 rectas de 3 a 6 puntos;
  - `fano`: 2 a 4 ternas del plano de Fano;
  - `ag23`: 3 a 7 ternas de $\mathrm{AG}(2,3)$;
  - `casi_lapiz`: una recta de $m - 1$ o $m - 2$ puntos.
- Tres variantes cambian el vector. Un tope de 1 o 3 rectas $(3,1)$ sube $C$. Otra variante omite las rectas $(1,2)$. Un paso final cubre pares $(q, t)$ libres con rectas $(2,1)$ o $(1,2)$: sube la carga.
- Semilla 11. Cinco configuraciones por cada $m$: tres en el cono y dos arriba.

**Control.** [control_ideales.py](control_ideales.py) sigue estos pasos con cada configuración:

1. `completar_rectas` arma el espacio lineal. Controla que cada par esté en una sola recta.
2. Controla los tipos, $Q$ pavimento y el rango tres de $Q$ y de $T$.
3. Controla el Lema 1: el vector está en $R_m(n)$ (`induccion.en_region`).
4. Controla que ningún lema descarte el vector. Lema 5: $v \ne v_5$. Lema 6: `no_realizables.lema6`. Lema 7: los $d_q$, $e_q$, $h_q$ y $v_q$ de la configuración cumplen la cota (g). Controla también las cotas por punto de $T$ y que $v \notin \{v_A, v_B\}$.
5. Busca la cuadrícula relajada con `cuadricula_pb.relajado_q`. `induccion.controla` la controla sin z3.
6. Arma $G_Q^0$ con el Lema 5 de MEZCLA (`mezcla.patron_pavimento`). $S$ son las columnas con $2w$ abajo. $K$ son las columnas $j \le n - 3$ con $w$ abajo.
7. Arma $G_T^0$ con D′ (`construir_ideal_dprima`). Usa los largos reales de las rectas de $T$.
8. Controla $G_Q^0$ y $G_T^0$ solos con `controlar_ideal`, con peso 1.
9. Para cada par $(w, a)$ arma el ideal 3D (`mezcla.armar_ideal`). `controlar_ideal` pide cierre, pureza en grado $M - 3$ y la serie de las rectas reales.
10. Con $n > 2m + 3$ arma también la cuadrícula inductiva. Aplica el Lema 3 hasta $n \le 2m + 3$. Toma la base con z3. Antepone los bloques del Lema 2. Repite los pasos 6 a 9 con ella.

El paso 4 no corre la programación dinámica de `no_realizables.cumple_g`. Con $n = 27$ y $m = 10$ no terminó en dos minutos. La configuración da enteros que cumplen la cota (g). Así `cumple_g` vale `True`.

**Topes.** [correr.py](correr.py) corre cada configuración en un proceso aparte, con `nice -n 10`. Los topes son 600 s y 1,9 GB. El tiempo máximo fue 8,1 s. El pico de memoria fue 448 MB, en un lote extra.

## 3. Las 30 configuraciones

Las 30 pasaron con los siete pares $(w, a)$: $(1,1)$, $(2,1)$, $(3,1)$, $(2,2)$, $(3,2)$, $(4,3)$ y $(5,2)$. La columna "base" da el vector de la base de la inducción. El registro completo está en [registro.txt](registro.txt) y [registro.jsonl](registro.jsonl).

| # | $(n, m)$ | zona | vector $(n, m, H_3, C, H, V)$ | carga / $nm$ | rectas de $T$ con 3 o más | z3 (s) | base | tiempo (s) |
|---|---|---|---|---|---|---|---|---|
| 0 | (7, 7) | cono | (7, 7, 5, 3, 3, 3) | 39 / 49 | 3, 3 | 0,0 | — | 1,0 |
| 1 | (12, 7) | cono | (12, 7, 14, 3, 7, 0) | 68 / 84 | — | 0,1 | — | 1,0 |
| 2 | (17, 7) | cono | (17, 7, 3, 6, 35, 0) | 103 / 119 | 6 | 0,2 | — | 1,0 |
| 3 | (19, 7) | arriba | (19, 7, 26, 2, 19, 0) | 124 / 133 | 4, 3 | 0,3 | (16, 7, 19, 2, 19, 0) | 2,0 |
| 4 | (22, 7) | arriba | (22, 7, 1, 21, 15, 0) | 117 / 154 | — | 0,3 | (17, 7, 1, 21, 1, 0) | 3,1 |
| 5 | (6, 8) | cono | (6, 8, 4, 3, 0, 9) | 42 / 48 | — | 0,1 | — | 1,0 |
| 6 | (14, 8) | cono | (14, 8, 15, 4, 7, 0) | 75 / 112 | — | 0,1 | — | 1,0 |
| 7 | (17, 8) | cono | (17, 8, 3, 11, 33, 0) | 119 / 136 | 4, 4, 3 | 0,2 | — | 1,0 |
| 8 | (20, 8) | arriba | (20, 8, 28, 2, 16, 13) | 150 / 160 | 3, 3, 3 | 0,3 | (17, 8, 20, 2, 16, 13) | 2,0 |
| 9 | (26, 8) | arriba | (26, 8, 1, 16, 62, 2) | 195 / 208 | 4, 3 | 0,4 | (18, 8, 1, 16, 30, 2) | 4,1 |
| 10 | (8, 9) | cono | (8, 9, 1, 10, 3, 4) | 57 / 72 | 3, 3, 3, 3, 3 | 0,1 | — | 1,0 |
| 11 | (12, 9) | cono | (12, 9, 3, 12, 19, 3) | 101 / 108 | 6, 3 | 0,2 | — | 1,0 |
| 12 | (19, 9) | cono | (19, 9, 37, 3, 7, 0) | 137 / 171 | 6, 3, 3 | 0,4 | — | 2,0 |
| 13 | (24, 9) | arriba | (24, 9, 28, 10, 37, 0) | 198 / 216 | — | 0,5 | (21, 9, 19, 10, 37, 0) | 4,0 |
| 14 | (27, 9) | arriba | (27, 9, 56, 4, 9, 7) | 216 / 243 | — | 0,6 | (21, 9, 38, 4, 9, 7) | 4,0 |
| 15 | (9, 10) | cono | (9, 10, 9, 3, 2, 20) | 83 / 90 | — | 0,1 | — | 1,0 |
| 16 | (15, 10) | cono | (15, 10, 21, 7, 3, 4) | 105 / 150 | 6, 4, 3 | 0,3 | — | 1,0 |
| 17 | (21, 10) | cono | (21, 10, 1, 9, 77, 0) | 193 / 210 | 9 | 0,4 | — | 2,0 |
| 18 | (24, 10) | arriba | (24, 10, 3, 37, 34, 0) | 225 / 240 | — | 0,6 | (22, 10, 3, 37, 24, 0) | 4,0 |
| 19 | (27, 10) | arriba | (27, 10, 55, 5, 30, 5) | 255 / 270 | 5, 4 | 0,6 | (21, 10, 35, 5, 30, 5) | 4,0 |
| 20 | (7, 11) | cono | (7, 11, 5, 5, 1, 0) | 37 / 77 | 3, 3, 3, 3 | 0,1 | — | 1,0 |
| 21 | (12, 11) | cono | (12, 11, 18, 9, 1, 0) | 92 / 132 | — | 0,2 | — | 1,0 |
| 22 | (25, 11) | cono | (25, 11, 46, 17, 5, 21) | 258 / 275 | — | 0,7 | — | 2,0 |
| 23 | (28, 11) | arriba | (28, 11, 3, 28, 60, 0) | 241 / 308 | 6, 4, 4 | 0,7 | (24, 11, 3, 28, 38, 0) | 5,1 |
| 24 | (32, 11) | arriba | (32, 11, 1, 24, 121, 0) | 341 / 352 | 5, 5, 4, 3 | 1,0 | (24, 11, 1, 24, 77, 0) | 7,1 |
| 25 | (7, 12) | cono | (7, 12, 3, 11, 0, 12) | 77 / 84 | — | 0,1 | — | 1,0 |
| 26 | (23, 12) | cono | (23, 12, 1, 36, 40, 16) | 259 / 276 | — | 0,7 | — | 3,0 |
| 27 | (24, 12) | cono | (24, 12, 42, 7, 8, 0) | 170 / 288 | 6, 5, 4, 3 | 0,6 | — | 2,0 |
| 28 | (28, 12) | arriba | (28, 12, 59, 2, 48, 3) | 287 / 336 | 11 | 1,0 | (25, 12, 47, 2, 48, 3) | 6,1 |
| 29 | (33, 12) | arriba | (33, 12, 57, 14, 69, 7) | 379 / 396 | 4, 3 | 1,7 | (27, 12, 33, 14, 69, 7) | 8,1 |

Por $m$:

| $m$ | $n$ | cono / arriba | $T$ no uniforme | $C$ | $V$ | resultado |
|---|---|---|---|---|---|---|
| 7 | 7, 12, 17, 19, 22 | 3 / 2 | 3 | 2 a 21 | 0 a 3 | 5 de 5 |
| 8 | 6, 14, 17, 20, 26 | 3 / 2 | 3 | 2 a 16 | 0 a 13 | 5 de 5 |
| 9 | 8, 12, 19, 24, 27 | 3 / 2 | 3 | 3 a 12 | 0 a 7 | 5 de 5 |
| 10 | 9, 15, 21, 24, 27 | 3 / 2 | 3 | 3 a 37 | 0 a 20 | 5 de 5 |
| 11 | 7, 12, 25, 28, 32 | 3 / 2 | 3 | 5 a 28 | 0 a 21 | 5 de 5 |
| 12 | 7, 23, 24, 28, 33 | 3 / 2 | 3 | 2 a 36 | 0 a 16 | 5 de 5 |

## 4. Lotes extra

**Al azar.** El mismo generador corrió con las semillas 12 y 13. Dio 60 configuraciones con $6 \le n \le 34$. 36 tienen $T$ no uniforme. Sus rectas de $T$ tienen hasta 11 puntos. 36 están en el cono. $C$ llega a 55 y $V$ a 28. Las 60 pasaron, con la cuadrícula inductiva arriba del cono. Registro: [registro_extra.txt](registro_extra.txt).

**Carga $nm$.** Las configuraciones al azar no llegan al borde de la región: la carga es a lo sumo $0{,}97\,nm$. [estrechas.py](estrechas.py) arma 10 configuraciones con carga $nm$ y $V = 0$.

- $Q$ es $\mathrm{AG}(3,3)$, con 27 puntos. O son dos planos paralelos de $\mathrm{AG}(3,3)$, con 18 puntos.
- Cada punto de $T$ recibe una dirección. Sus rectas son las rectas de esa dirección, cortadas a $Q$. Así cada punto de $T$ toca todo $Q$.
- Una terna libre $\{x, y, z\}$ da una recta $(2,2)$ $\{x, y, t_i, t_j\}$. $t_i$ y $t_j$ cambian sus ternas por $x$ y por $y$. Cada uno usa dos rectas $(2,1)$. La carga sigue en $nm$.
- Ocho de las diez tienen $T$ no uniforme.

Con $n = 27$, el Lema 6 da $H_3 \le 9m$. Las seis configuraciones con $n = 27$ tienen $H_3 = 9m - 4C$: están junto a ese borde. Las 10 pasaron. Cuatro están arriba del cono y pasaron también con la cuadrícula inductiva. Registro: [registro_estrechas.txt](registro_estrechas.txt).

| vector | carga / $nm$ | rectas de $T$ con 3 o más | zona |
|---|---|---|---|
| (27, 12, 96, 3, 12, 0) | 324 / 324 | 4, 3, 3 | cono |
| (27, 12, 100, 2, 8, 0) | 324 / 324 | — | cono |
| (27, 11, 83, 4, 16, 0) | 297 / 297 | 5, 4 | arriba |
| (27, 10, 66, 6, 24, 0) | 270 / 270 | 3, 3 | arriba |
| (27, 9, 69, 3, 12, 0) | 243 / 243 | 4, 3 | arriba |
| (27, 7, 59, 1, 4, 0) | 189 / 189 | 3 | arriba |
| (18, 12, 10, 2, 89, 0) | 216 / 216 | 3, 3 | cono |
| (18, 11, 10, 2, 80, 0) | 198 / 198 | 3, 3 | cono |
| (18, 10, 10, 2, 71, 0) | 180 / 180 | — | cono |
| (18, 8, 14, 1, 49, 0) | 144 / 144 | 4, 3 | cono |

## 5. Controles del control

[negativos.py](negativos.py) altera cuatro configuraciones con $T$ no uniforme: 0, 10, 17 y 28. Usa $(w, a) = (2, 1)$. Registro: [negativos.log](negativos.log).

| alteración | resultado en las cuatro |
|---|---|
| ninguna | aprobado |
| $G_T^0$ de D′ con $T$ uniforme | falla la serie |
| serie esperada sin las rectas largas de $T$ | falla la serie |
| una celda $w$ de la cuadrícula pasa a $0$ | falla la serie o el cierre |

Así el control ve las rectas largas de $T$. Una prueba que las ignore no pasa.

**Cruce con el código original.** [cruce.py](cruce.py) corre `mezcla.controlar_configuracion` sin cambios. Lo hace en las 12 configuraciones con $T$ uniforme. La cuadrícula viene de `cuadricula_pb.relajado_q`. Las 12 pasaron con los siete pares. Registro: [cruce.log](cruce.log).

## 6. Lo que este control no cubre

- No usé los testigos de la base por bloques. Usé cuadrículas de z3 para el mismo vector. El Teorema 4 sirve con cualquier cuadrícula relajada.
- No controlé el ideal del eje partido de $v_A$ y $v_B$. Ninguna configuración cayó en $P$.
- Ninguna configuración tiene un vector de la lista de z3 de las bases.
- $Q$ es siempre pavimento. No hay rectas mixtas $(1,3)$.
- Los pares $(w, a)$ son los siete de MEZCLA.

## 7. Reproducción

Correr desde esta carpeta. `python3 -B` no escribe `__pycache__` en el repositorio. `correr.py` agrega líneas al registro: borrarlo antes de repetir.

```
python3 -B generar.py configs.json 11
nice -n 10 python3 -B correr.py configs.json registro.jsonl
python3 -B resumen.py registro.jsonl > registro.txt
python3 -B generar.py configs_extra12.json 12
python3 -B generar.py configs_extra13.json 13
nice -n 10 python3 -B correr.py configs_extra12.json registro_extra.jsonl
nice -n 10 python3 -B correr.py configs_extra13.json registro_extra.jsonl
python3 -B resumen.py registro_extra.jsonl > registro_extra.txt
python3 -B estrechas.py configs_estrechas.json
nice -n 10 python3 -B correr.py configs_estrechas.json registro_estrechas.jsonl
python3 -B resumen.py registro_estrechas.jsonl > registro_estrechas.txt
nice -n 10 python3 -B negativos.py > negativos.log
nice -n 10 python3 -B cruce.py configs.json > cruce.log
```

Una sola configuración: `python3 -B control_ideales.py configs.json 7` imprime una línea JSON.
