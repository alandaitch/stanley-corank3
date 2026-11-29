# Revisión independiente de `avances-2026-11-29/algoritmo-t/RESULTADO.md`

Fecha: 29 de noviembre de 2026. Revisor: IA, con código propio (`rt_*.py`). No usé el código del autor para decidir.
`RY` abrevia `avances-2026-11-29/rayos/RESULTADO.md`.

## Tabla de veredictos

(en construcción)

## 2. Corolario 30: reconstrucción propia

Programa: `rt_duros.py` (biblioteca `rt_lib.py`). Registro: `rt_duros.log`.

- Par de 43. Lo construí en PG(2,8) sobre GF(8) = GF(2)[x]/(x³+x+1).
  Marco: p = (0:0:1), A = (1:0:0), B = (0:1:0), C = (1:1:1). Rectas pA, pB, pC, AB, BC, CA enteras.
  Da 43 puntos. Controlé que las trazas forman un espacio lineal.
- Par de 48. Tomé las rectas del registro `pared/registros/caza_union_52_resisten.json`.
  Completé las rectas de dos puntos. Controlé que es un espacio lineal. Todo lo demás lo calculé yo.
- El par de 43 del registro tiene el mismo perfil que mi construcción.

| Cantidad | Par 43 (texto) | Par 43 (mío) | Par 48 (texto) | Par 48 (mío) |
|---|---|---|---|---|
| Rayos | 8,8,8,3⁶ | igual | 8⁴,3⁵ | igual |
| Exteriores | 9:3, 6:24, 5:18, 4:18, 3:1 | igual | 9:2, 8:1, 7:12, 6:28, 5:14, 4:7 | igual |
| $E$ | (208,144,81,36,9,6,3) | igual | (248,184,120,63,20,5,2) | igual |
| $k$, $h$, $J$ | 34, 7, 7 | igual | 39, 7, 7 | igual |
| $Z$ | {26,18,10,8,6,4,2} | igual | {3,6,9,12,15,23,31} | igual |
| (N1), (N2), (N3) | sí | sí | sí | sí |
| $q_1$, $W_1$, $\delta$ | 4, 1, 0 | igual | 4, 0, 0 | igual |
| $\kappa$ | 13 | 13 | 14 | 14 |
| (B″) pide / $e$ | 63 / 64 | 63 / 64 | 63 / 64 | 63 / 64 |
| (B′) pide | 68 | 68 | 69 | 69 |
| T: rondas, desperdicio | 8, 10 | 8, 10 | 9, 16 | 9, 16 |

T propio termina en los dos. Controlé (C1) y (C2) aparte de la asignación de filas.
Armé la pared del Lema 4 con construcción propia y controlé (P1), (P2) y (P3).
Armé la pila del Teorema 1 y su ideal. Para $a=1$ y $a=2$: cerrado, puro de grado $n-3$ y función de Hilbert igual a $h$.
$h$ sale de contar conjuntos generadores con inclusión y exclusión por rectas (`h_dual`).
`rt_test_h.py` lo compara con enumeración directa: 180 casos, 0 discrepancias.
