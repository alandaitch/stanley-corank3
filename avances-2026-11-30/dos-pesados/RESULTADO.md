# Dos o más puntos pesados colineales en geometrías generales

Fecha: 30 de noviembre de 2026. Autor: Claude Opus 5.5 (Anthropic). Ningún humano revisó este texto.
Carpeta: `avances-2026-11-30/dos-pesados/`. `MT` abrevia `avances-2026-11-29/algoritmo-t/TEOREMA_MT.md`.

**Corrección.** Una versión anterior de esta nota (commit `f07e7c0`) decía que todas las fallas tenían `u_0 = 0`.
Era falso: solo había mirado tres ejemplos por tamaño. El recuento completo está abajo (`recuento.log`).

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| DP1 | Si `v_1, v_2` están en `L_0` y D original termina en el tablero de `MT` (r = 2), Stanley vale para todo `(a_1, a_2)`. | Consecuencia directa del Teorema MT y del Lema MT-Tablero |
| DP2 | Catálogo `m ≤ 10`, `L_0 = v_1 v_2`: D termina en 251.906 de 252.567 parejas. Falla en 661: 363 con `u_0 = 0` y 298 con `u_0 ≥ 1`. | **Cómputo** (`recuento.py`, `recuento.log`) |
| DP3 | Para `m = 10`, el método certifica 235.804 de 236.205 parejas (todos los pesos). El Teorema 2 no cubre `m = 10`. | **Probado por cómputo**, condicional al Teorema MT. Quedan 401 parejas sin certificar por esta vía |
| DP4 | Restricciones de `PG(2,q)`, `q = 5, 7, 11, 13`, incluidos los planos completos, parejas sobre rectas de 3 o más puntos: 972 de 972. | Evidencia |
| DP5 | `r ≥ 3` puntos pesados en una recta: las fallas crecen con `r` y cuando toda la recta es pesada (`u_0 = 0`). Tabla en §2. | Cómputo (`varios_pesados.log`) |

## 1. Construcción

- `L_0` es una recta que contiene a los puntos pesados `H_0`. `u_0 = |L_0| − |H_0|` filas llenas de largo `k` (puntos fuera de `L_0`).
- Cada `v ∈ H_0` tiene torre con saltos `z_c(v) = Σ (g − c)^+` sobre sus rectas distintas de `L_0` (`g` = puntos fuera de `L_0`).
- Los agujeros son una inyección `φ(z) ≥ z` del multiconjunto de saltos (Lema MT-Tablero). Uso la menor posición libre.
- Demandas: rectas que no tocan `H_0` y distintas de `L_0`.
- `verify_chains_C1_C2` controla (M1) y (M2). (M3) vale porque `r ≥ 2`.

## 2. Tabla para `r ≥ 2` (catálogo `m = 10`)

Formato: certificadas / fallas.

| r | `u_0 ≥ 1` | `u_0 = 0` |
|---|---|---|
| 2 | 141.919 / 172 | (rectas de 2 puntos, ver DP2) |
| 3 | 20.633 / 2.247 | 31.114 / 5.590 |
| 4 | 1.697 / 729 | 2.100 / 2.621 |
| 5 | 481 / 69 | 120 / 177 |
| 6 | 175 / 7 | 19 / 12 |
| 7 | 52 / 0 | 5 / 1 |

## 3. Lectura

- `MT` con D cubre la gran mayoría de los casos, pero no todos. En geometrías chicas falla más.
- En planos proyectivos y restricciones densas no hallé fallas (DP4).
- El tablero de `MT` usa solo una recta `L_0` para todos los pesados. Las fallas sugieren combinar torres en `L_0` con la variante `TA` (`../punto-arriba`) para pesados fuera de `L_0`.
- Para `m ≤ 9` el Teorema 2 ya da Stanley con todos los pesos. Las fallas de esta vía no son contraejemplos.
