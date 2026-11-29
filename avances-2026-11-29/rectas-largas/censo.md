## 3. Censo

Catálogo `catalog3_8.pkl`. Geometrías de 5 a 8 puntos con una recta de 4 o más puntos (no hay con 4 puntos).
"Realizada": arreglo hallado y reverificado por `tabla.py` con criterio de celdas y Hilbert universal (pesos uno y 5 vectores al azar en `1..4`).

| puntos | con rectas largas | realizadas | no halladas |
|---|---|---|---|
| 5 | 1 | 1 | — |
| 6 | 3 | 3 | — |
| 7 | 9 | 9 | — |
| 8 | 36 | 29 | 7 |
| total | 49 | 42 | 7 |

No halladas (8 puntos; bloques de 3 o más puntos):
- `8_54`: `{0,5,6,7}`, `{1,2,7}`, `{1,3,6}`, `{1,4,5}`, `{2,3,5}`, `{2,4,6}`, `{3,4,7}`. Contiene a Fano. **No realizable** si vale la Proposición 4.2 (Lema R).
- `8_44`: `{0,4,7}`, `{0,5,6}`, `{1,4,6}`, `{1,5,7}`, `{2,3,6,7}`, `{3,4,5}`. Contiene al no-Fano. PL: 0 asignaciones factibles en 6705.
- `8_59`: `{0,1,7}`, `{0,3,6}`, `{0,4,5}`, `{1,3,5}`, `{1,4,6}`, `{2,3,4}`, `{2,5,6,7}`. Contiene al no-Fano. PL: 0 factibles en 7766.
- `8_36`: `{0,6,7}`, `{1,2,7}`, `{1,5,6}`, `{2,4,6}`, `{3,4,5,7}`. PL: 44 factibles, 851 muestras, ninguna universal.
- `8_45`: `{0,1,7}`, `{0,5,6}`, `{1,4,6}`, `{2,3,6,7}`, `{3,4,5}`. PL: 96 factibles, 1865 muestras.
- `8_53`: `{0,3,7}`, `{0,5,6}`, `{1,3,6}`, `{1,4,5}`, `{2,3,5}`, `{2,4,6,7}`. PL: 4 factibles, 45 muestras.
- `8_61`: `{0,3,6}`, `{0,4,5,7}`, `{1,2,6,7}`, `{1,3,5}`, `{2,3,4}`. PL: 9 factibles, 95 muestras.

Lectura:
- Los 4 últimos casos son **abiertos**. La búsqueda falló antes en casos que después salieron con más tiempo (`7_16`, `8_27`, `8_34`, `8_56`).
- Con el Lema R, una geometría con una restricción no realizable no se realiza. Los 7 casos contienen a `7_16` o a Fano/no-Fano, salvo `8_45` (restricciones `7_6`, `7_7`, `7_13`, `7_15`). `7_16` sí se realiza.
- La búsqueda halló `7_16` sólo con PL: `{0,1,6}`, `{0,4,5}`, `{1,3,5}`, `{2,3,4,6}`. Es un cuadrilátero completo con un cuarto punto sobre una de sus rectas.

Aparte, rectas de 3 puntos que la búsqueda previa no halló:

| geometría | estado | PL (asignaciones factibles / intentos) |
|---|---|---|
| `7_21` Fano | no realizable (Prop. 4.2, no revisada) | no corrida |
| `8_51` contiene Fano | no realizable (Lema R) | — |
| `7_14` no-Fano | no hallada | 0 / 2560 |
| `8_28`, `8_52` contienen no-Fano | no halladas | `8_28`: 0 / 2472 |
| `8_60` Möbius–Kantor | no hallada | 0 / 1558 |

"0 factibles" dice: ninguna asignación de direcciones probada admite estrellas con las desigualdades estrictas. Es evidencia de que no hay realización por estrellas. No cubre todas las asignaciones ni realizaciones sin estrellas.

Medición de la receta (1217 muestras del perceptrón, `censo_*.json` y `reintento_*.json`):

| receta | celdas | universal | muestras |
|---|---|---|---|
| sí | sí | sí | 9 |
| sí | no | no | 3 |
| no | sí | sí | 26 |
| no | no | no | 1179 |

- "Celdas" y "universal" coincidieron en las 1217 muestras y en todas las realizaciones finales.
- La receta falló como condición suficiente 3 veces y como condición necesaria 26 veces.
- "Receta" se midió así: cada recta de fuera de un bloque grande corta a sus rectas en puntos distintos, transversales y fuera de sus ápices.

Realizaciones: `realizaciones.json` (ápices en `(x, y)`; el punto `p` tiene ápice `(x_p, y_p, 0)`).
