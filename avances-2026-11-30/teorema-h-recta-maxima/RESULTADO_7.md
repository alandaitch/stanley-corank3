# Teorema H: restricciones con `c·q` puntos faltantes

Fecha: 30 de noviembre de 2026. Autor: Claude Opus 5.5 (Anthropic). Ningún humano revisó este texto.
Carpeta: `avances-2026-11-30/teorema-h-recta-maxima/`. Continúa `RESULTADO_6.md`. `R1` = `RESULTADO.md`, `R5` = `RESULTADO_5.md`.

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| DC | **Teorema DC**: `c ≥ 1`, `q ≥ q_0(c) = 32c + 17`, `S ⊆ Π` sin a lo sumo `c·q` puntos, `p ∈ S`. Valen (OD-0) y (E3) | **Probado sin computadora** |
| HC7 | Bajo esas hipótesis vale el Teorema H para todo peso de `p` | Probado: Teorema DG de `R5` |
| CH | Valores chicos: `8 ≤ q ≤ 23`, `c ≤ 3` | Medido: 666 casos al azar. Valen las cotas de la prueba, DG y D |
| QS | Teorema H para `q < 32c + 17` en general | Abierto |

## 1. Prueba

Sea `Π` un plano proyectivo de orden `q`. Sea `D = Π ∖ S`, con `m = |D| ≤ c·q`. Notación de `R1` y `R5`.
Sea `δ_i = q − G_i` lo que pierde el rayo `i`. Vale `Σ_i δ_i ≤ m`. Sea `N(u) = #{i : δ_i ≤ u}`.

**Paso 1: `e ≥ q² − 2c`.** Una recta sin `p` que no es externa pierde `q` puntos o más.
Si hubiera `2c + 1` de esas rectas, perderían al menos `(2c + 1)(q − c) > c·q` puntos. Usá `q ≥ 2c`.
Además `J ≤ q − 1`, `h ≤ q − 1` y `κ_0 ≤ √ν_1 < q^{3/2}`, pues `ν_1 ≤ q²(q − 1)`.

**Paso 2: torre.** Por Markov, `#{i : δ_i > u} ≤ c·q/(u + 1)`. Luego `N(u) ≥ 3q/4` si `u ≥ 4c − 1`.
El agujero `z_j` corresponde a `u = q − 1 − j`. Vale `z_j = Σ_{u' ≤ u} N(u')` y el salto `z_j − z_{j+1}` es `N(u)`.
- Bajos. Si `u ≥ 4c − 1`, entonces `z_j ≥ (u − 4c + 2)·3q/4`. Si `z_j < 2q`, sale `u ≤ 4c`.
  Luego hay a lo sumo `4c + 1` agujeros bajo `2q`.
- `h_0 ≤ 4c + 1`. En `[1, 2q)` hay al menos `2q − 2 − 4c ≥ q − 1 ≥ J` no agujeros. Luego `L_0 < 2q`.
- `c_0(s) ≤ 4c + 1` para `s ≤ J − 1`. Un salto con `u ≥ 4c − 1` encierra `≥ 3q/4 − 1` no agujeros.
  Dos de ellos superan `q − 3 ≥ s − 1`. Un grupo tiene a lo sumo uno, más `4c − 1` saltos con `u ≤ 4c − 2`.

**Paso 3: (OD-0).** El lado derecho es `≤ κ_0 + C(J, 2) + h + J·(h_0 + máx c_0)`.
Por los pasos 1 y 2 es `< q^{3/2} + (q² − 3q + 2)/2 + (q − 1) + (q − 1)(8c + 2)`.
Basta `q/2 − √q ≥ 8c + 3,5`. Equivale a `q ≥ (1 + √(16c + 8))²`. Vale si `q ≥ 32c + 17`.

**Paso 4: (E3).** Sea `2 ≤ i ≤ q_1`. Hay que ver `d_i − 1 ≥ 1 + c*(i) + h + J − i`. El lado derecho es `≤ c*(i) + 2q − 2`.
- Si `i ≤ q − 2c − 1`: sea `t = q + 1 − i ≥ 2c + 2`. Las rectas con `t` faltantes o más son `≤ m²/(t(t − 1)) < q²/4`.
  Luego `d_i ≥ 3q²/4 − 2c`. Además `c*(i) < 1 + q^{3/2}`. Para `q ≥ 49` alcanza.
- Si `i ≥ q − 2c`: vale `J + 1 − i ≤ 2c`. Como `ν_i ≤ (J + 1 − i)·d_i`, sale `d_i ≥ ν_i/(2c)`.
  Por `i ≤ q_1`, `ν_i ≥ f_i ≥ k − q ≥ q² − (c + 1)q`. Luego `d_i ≥ 15,5·q` si `q ≥ 32c + 17`.
  Además `ν_i ≤ 2c·q²` e `i + 1 ≥ q/2`. Luego `c*(i) ≤ 1 + √(8cq) ≤ 1 + q/2`. Alcanza.

Con los pasos 3 y 4 vale DG. Por el Teorema DG de `R5`, D termina con (C1)+(C2). ∎

## 2. Control

`control_resultado7.log`: `8 ≤ q ≤ 23`, `c ∈ {1, 2, 3}`, 666 casos al azar.
Valen `e ≥ q² − 2c`, a lo sumo `4c + 1` agujeros bajo `2q`, grupos de a lo sumo `4c + 1`, DG y D. 0 fallas.
La cota `32c + 17` es grosera: DG valió en todos los casos chicos medidos.
