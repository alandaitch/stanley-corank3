## Familias

Coordenadas `(x, y)`. Direcciones desde el centro: este `(1, 0)`, norte `(0, 1)`, suroeste `(−1, −1)`.
Rayos de una recta desde su ápice: oeste, sur y noreste.

### (b) Una recta de `k` puntos más `g` genéricos; (a) es `g = 1`

Construcción (`familias.py`, `star_b`), con `k ≥ 3` y `g ≥ 1`:
- Centro `v = (0, 0)`. `N = (0, 1)`, `SO = (−1, −1)`, `E_i = (i, 0)` para `i = 1, …, k − 2`.
- Genéricos: `G_i = (a_i, b_i) = (k − 2 + i, k − 1 + 2i)` para `i = 1, …, g`.

Argumento (Corolario C):
- (C1) `N`, `SO` y los `E_i` están en tres direcciones desde `v`. Sólo el grupo este tiene más de un ápice.
- (C2) El conjunto con dos o más rectas de la estrella es `{y = 0, x ≤ k − 3} ∖ {v}`.
  Una recta `G_i` toca la recta `y = 0` sólo con su rayo sur, en `x = a_i ≥ k − 1`. No toca ese conjunto.
- (C3) El rayo sur de `G_i` corta a `E_j` en `(a_i, a_i − j)`, a `SO` en `(a_i, a_i)` y a `N` en `(a_i, a_i + 1)`. Son puntos distintos, porque `b_i > a_i + 1`.
- Dos genéricos `i < i'` se cortan en `(a_{i'}, b_i + a_{i'} − a_i)`, sobre el rayo sur de `G_{i'}`.
  Esa altura supera `a_{i'} + 1`. No coincide con los cortes de la estrella.
  Como `b_i − a_i` crece estrictamente, ninguna tercera recta pasa por ese punto.

Cómputo: `k = 3..9`, `g = 1..4` (28 casos). Criterio de celdas y Hilbert universal en todos. **Probado salvo detalles** (condicional al Teorema A).
`g = 0` queda fuera: todas las rectas pasan por `v` y la geometría tiene rango 2.

### (c) Dos rectas largas que se cortan en un punto, más genéricos

Construcción (`star_c`), con `k_1, k_2 ≥ 3`:
- Estrella 1: la de (b) con `k = k_1`. El punto común es `P_0 = SO = (−1, −1)`.
- Estrella 2: `h = k_1 + k_2 + 2`, centro `v_2 = (−1, −1 − h)`.
  Grupo norte: `(−1, −1 − h + s)` para `s = 1, …, k_2 − 3`, y `P_0` como ápice más lejano.
  Este: `(0, −1 − h)`. Suroeste: `(−2, −2 − h)`.
- Genéricos como en (b).

Argumento:
- El eje del grupo norte es `x = −1`, entre `v_2` y el penúltimo ápice, más la semirrecta debajo de `v_2`.
  Ninguna recta de la estrella 1 toca `x = −1` por debajo de `y = −1`, salvo `P_0`: sus rayos oeste están en `y ≥ 0` y sus rayos noreste salen de `x ≥ −1`.
- Los ápices del grupo norte tienen `y ≤ −k_1 − 6`. Sus rayos noreste cruzan `y = 0` en `x > k_1 − 3`, fuera del eje de la estrella 1.
- El este y el suroeste de la estrella 2 cruzan `y = 0` en `x = h + 1` y `x = h`. También quedan fuera.

Cómputo: `k_1, k_2 = 3..6`, `g = 0..2` (48 casos). Todos universales. **Probado salvo detalles** en (C1) y (C2); (C3) **sólo cómputo** en esos 48 casos.

### (d), (e), (f): búsqueda dirigida

Programación lineal sobre las direcciones de las estrellas (`censo_lp.py`) y control por celdas y Hilbert. **Evidencia**, sin construcción general escrita.

| familia | parámetros probados | resultado |
|---|---|---|
| (d) dos rectas disjuntas de `k_1`, `k_2` puntos + `g` | (4,3,0), (4,3,1), (4,4,0), (5,3,0), (5,4,0), (5,5,0) | todas realizadas |
| (e) haz de `t` rectas de `k` puntos + `g` | (2,4,0), (2,4,1), (3,3,0), (2,5,0), (4,3,0) | realizadas |
| (e) | (3,4,0): 459 asignaciones factibles, 10187 muestras; (3,5,0), (4,4,0): búsqueda corta | no halladas |
| (f) grilla `a × b` (filas y columnas) | 2×3, 2×4, 3×3, 2×5 | realizadas |
| (f) | 3×4 | no hallada (1396 asignaciones, 12 factibles) |

Archivos: `familias_explicitas.json`, `familias_busqueda_{d,e,f}.json`, `familias_reintento_41.json`.
`(e)` con `t = 3` y rectas de 4 puntos es el primer caso abierto de familia. Puede ser una obstrucción real o una falla de la búsqueda.
