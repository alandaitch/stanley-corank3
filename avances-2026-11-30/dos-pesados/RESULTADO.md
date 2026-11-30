# Dos puntos pesados sobre una recta larga

Fecha: 30 de noviembre de 2026. Autor: Claude Opus 5.5 (Anthropic). Ningún humano revisó este texto.
Carpeta: `avances-2026-11-30/dos-pesados/`. `MT` abrevia `avances-2026-11-29/algoritmo-t/TEOREMA_MT.md`.

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| DP1 | Si `v_1, v_2` están en una recta `L_0` con al menos 3 puntos y D original termina en el tablero de `MT` (r = 2), Stanley vale para todo `(a_1, a_2)`. | Consecuencia directa del Teorema MT y del Lema MT-Tablero |
| DP2 | Catálogo completo `m ≤ 10`: D termina en las 251.906 parejas con `|L_0| ≥ 3`. | **Probado por cómputo** (`dos_pesados.py`, `dos_pesados_catalogo.log`) |
| DP3 | Corolario: toda geometría simple de a lo sumo 10 puntos, con dos puntos de pesos arbitrarios sobre una recta de 3 o más puntos y los demás de peso 1, cumple Stanley. | **Probado por cómputo** (condicional al Teorema MT). Nuevo para `m = 10`: el Teorema 2 cubre hasta 9 clases |
| DP4 | Restricciones de `PG(2,q)`, `q = 5, 7, 11, 13`, incluidos los planos completos: 972 de 972 parejas. | Evidencia |
| DP5 | Las 661 parejas que fallan están todas sobre una recta de 2 puntos (`u_0 = 0`): el tablero no tiene filas llenas. | Cómputo. El caso de dos puntos pesados sobre una recta de 2 puntos queda abierto |

## 1. Construcción

- `L_0` es la recta `v_1 v_2`. `u_0 = |L_0| − 2` filas llenas de largo `k` (puntos fuera de `L_0`).
- Cada `v_j` tiene torre con saltos `z_c(v_j) = Σ (g − c)^+` sobre sus rectas distintas de `L_0` (`g` = puntos fuera de `L_0`).
- Los agujeros son una inyección `φ(z) ≥ z` del multiconjunto de saltos (Lema MT-Tablero). Uso la menor posición libre.
- Demandas: rectas que no tocan `{v_1, v_2}` y distintas de `L_0`.
- `verify_chains_C1_C2` controla (M1) y (M2). (M3) vale porque `r = 2`.

## 2. Lectura

- `MT` probó el caso para planos proyectivos y afines. Esta corrida agrega todas las geometrías de hasta 10 puntos.
- El caso abierto real es la recta `v_1 v_2` de dos puntos. Ahí la recta `v_1 v_2` es distinta de `L_0` para cualquier elección de `L_0`.
  Una construcción virtual debería fusionar las dos torres en los pisos de esa recta. No la escribí.
- Conjetura MT2 (evidencia DP2 y DP4): para toda geometría y toda pareja sobre una recta de 3 o más puntos, D termina en ese tablero.
