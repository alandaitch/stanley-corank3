# Teorema H: restricciones densas de `PG(2,q)`

Fecha: 30 de noviembre de 2026. Autor: Claude Opus 5.5 (Anthropic). Ningún humano revisó este texto.
Carpeta: `avances-2026-11-30/teorema-h-recta-maxima/`. Continúa `RESULTADO_4.md` (`R4`).
Abreviaturas: `R1` = `RESULTADO.md`. `R2` = `RESULTADO_2.md`. `OD` = `avances-2026-11-29/algoritmo-t/TEOREMA_OD.md`.

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| DG | **Teorema DG**: (OD-0) y la condición (E3) implican que D termina. Es un criterio cerrado, sin simular D | **Probado sin computadora** (corolario del Teorema OD) |
| HP | **Teorema HP**: Teorema H para `Π ∖ (ℓ ∪ ℓ' ∪ {y})`, con `Π` cualquier plano proyectivo de orden `q ≥ 4` | **Probado sin computadora** |
| TB | Lema TB: tablero explícito de esa familia | Probado sin computadora. Coincide con la geometría en `q ∈ {4, 5, 7, 8, 9}` |
| MDG | DG cubre las restricciones densas al azar de `PG(2,q)`, `8 ≤ q ≤ 13` | Medido: 854 de 854 |
| DS | Saltos de torre espaciados (`mín Z > J`, saltos `≥ J`) | Valen en la familia HP. Fallan en 853 de 854 restricciones al azar |
| GEN | Teorema H vía D para toda restricción densa de `PG(2,q)` | Abierto |

Lectura corta.
- El Teorema OD pedía simular la ronda 1. El Teorema DG lo evita: usa (OD-0) y una cota de las diferencias.
- DG cubre las 854 restricciones densas medidas con `q ≥ 8`.
- Para una familia infinita deduje DG de la geometría: el plano menos dos rectas y un punto.
- No sé deducir DG para toda restricción densa. Falta acotar los agujeros juntos de la torre.

## 1. Teorema DG

Notación de `R1` §1 y `R4` §1. `d_i = ν_{i−1} − ν_i`. Las ofertas `f_i` de la ronda 1 son explícitas.
Con (HM) valen `f_i = k` (Lema R de `R1`). Sin (HM) las da el Lema RR de `R4`.
Sea `c*(i)` el mayor `c ≥ 0` con `c + (i + 1)·C(c, 2) ≤ ν_i − f_i − 1`.

**Teorema DG.** Supongamos (OD-0) del Lema OD-1 de `OD`. Supongamos además
(E3): `d_i − [i ≥ r] ≥ 1 + c*(i) + h + J − i` para todo `2 ≤ i ≤ q_1`.
Entonces D termina con (C1)+(C2). Por `MT`, vale el Teorema H para todo peso de `p`.

*Prueba.*
1. La ronda 1 es válida: Lema R de `R1` con (HM), Lema R2 de `R2` sin (HM). (N1) vale siempre.
2. (OD-0) da filas suficientes en toda ronda (Lema OD-1).
3. Tras la ronda 1, las diferencias son `d_i^{(1)} = d_i − (f_{i−1} − f_i) = d_i − [i ≥ r]`.
4. El resto del nivel `i` es `ν_i − f_i`. Luego `c_2(i) ≤ c*(i)` en el Lema OD-2.
5. `Z_2` está dentro de los agujeros y las reservas de la ronda 1. Hay `J − q_1` reservas. Luego `h_2 ≤ h + J − q_1`.
6. Así `1 + c_2(i) + h_2 + (q_1 − i) ≤ 1 + c*(i) + h + J − i ≤ d_i^{(1)}`. Es (D-gen).
7. Aplicá el Teorema OD. ∎

DG es cerrado: (OD-0) usa `k`, `r`, `Z`, `ν` y `e`. (E3) usa `ν`, `h`, `J` y las ofertas.

## 2. Teorema HP: el plano menos dos rectas y un punto

Sea `Π` un plano proyectivo de orden `q ≥ 4`, desarguesiano o no. Sean `ℓ, ℓ'` rectas y `o = ℓ ∩ ℓ'`.
Sea `p ∉ ℓ ∪ ℓ'`. Sea `y` un punto de la recta `po`, distinto de `p` y de `o`.
Sea `S = Π ∖ (ℓ ∪ ℓ' ∪ {y})`. Tiene `q² − q − 1` puntos.

**Lema TB.** En `S` con el punto `p` valen:
1. Las `q + 1` rectas por `p` tienen `q − 1` puntos. Luego `r = g_1 = q − 2`, `k = q(q − 2)` y `h = q − 3`.
2. Los agujeros son `Z = {q, 2q, …, (q − 3)q}`.
3. Hay `q − 2` rectas externas de `q` puntos, `q² − 2q` de `q − 1` y `q` de `q − 2`. Luego `e = q² − 2` y `J = q − 2`.
4. `p` no está en ninguna recta máxima: `g_1 = J`.

*Prueba.*
1. Una recta por `p` distinta de `po` corta `ℓ` y `ℓ'` en dos puntos distintos. Pierde 2. La recta `po` pierde `o` e `y`.
2. Los `q` rayos miden `q − 2`. Luego `z_c = q(q − 2 − c)` para `1 ≤ c ≤ q − 3`.
3. Las rectas por `o` distintas de `po`, `ℓ` y `ℓ'` pierden solo `o`: son `q − 2`.
   Las rectas sin `p` ni `o` cortan `ℓ` y `ℓ'` en dos puntos. Son `q² − q`.
   De ellas, las `q` que pasan por `y` pierden 3 puntos. Las demás pierden 2.
4. La mayor recta externa tiene `q = J + 2` puntos. La mayor recta por `p` tiene `q − 1 = g_1 + 1`. ∎

Consecuencias. Para `1 ≤ i ≤ q − 3`, todas las rectas externas tienen `i + 1` puntos o más. Luego `d_i = q² − 2`.
Además `ν_1 = q³ − 3q² − 2q + 4`. Las ofertas de la ronda 1 son `k` en `f_0, …, f_{q−3}` y `k − 1` en `f_{q−2}`.
Vale `ν_{q−3} = q² − 4 ≥ k` y `ν_{q−2} = q − 2 < k − 1`. Luego `q_1 = q − 3`.

**Teorema HP.** Sea `Π` un plano proyectivo de orden `q ≥ 4`. Entonces `S` cumple el Teorema H para todo peso de `p`.

*Prueba.* Probamos las hipótesis del Teorema DG.

(OD-0). Los agujeros son múltiplos de `q`, y `J = q − 2 < q`.
- Los `J` menores no agujeros son `1, …, q − 2`. Luego `L_0 = q − 2` y `h_0 = 0`.
- Dos agujeros difieren en `q` o más. Para `s ≤ J − 1` un tramo con `s − 1` no agujeros tiene un solo agujero. Luego `c_0(s) = 1`.
- El lado derecho de (OD-0) es `κ_0 + C(J, 2) − C(p, 2) − 2p + h + J`. Es máximo en `p = 1`.
- Ahí vale `κ_0 + (q² − q − 8)/2`. Como `κ_0 ≤ ⌊k/2⌋ ≤ (q² − 2q)/2`, queda menor que `e = q² − 2`.

(E3). Sea `2 ≤ i ≤ q_1 = q − 3`. Vale `i < r`, luego `d_i − [i ≥ r] = q² − 2`.
- Vale `h + J − i ≤ (q − 3) + (q − 2) − 2 = 2q − 7`.
- Vale `ν_i − f_i − 1 < ν_1 < q³` e `i + 1 ≥ 3`. Luego `3·C(c*, 2) < q³` y `c* < 1 + q^{3/2}`.
- Para `q ≥ 4` vale `q^{3/2} ≤ q² − 2q + 3`. En `q = 4`: `8 ≤ 11`. La diferencia crece para `q ≥ 4`.
- Luego `1 + c* + h + J − i < q² − 2 = d_i`. Vale (E3).

Si `q = 4`, entonces `q_1 = 1` y (E3) no pide nada. Aplicá el Teorema DG. ∎

Control (`control_resultado5.log`): para `4 ≤ q ≤ 64`, D termina con (C1)+(C2), y valen (OD-0), OD y DG.
Márgenes de (OD-0): 22, 83, 361 y 1.587 en `q = 8, 16, 32, 64`. Crecen como `0,39 q²`.

## 3. Restricciones densas al azar

`control_resultado5.log`, restricciones de `PG(2,q)` al azar sin (HM).

| Fuente | Casos | (OD-0) sin ronda 1 | OD-2 | DG | Saltos espaciados |
|---|---|---|---|---|---|
| `PG(2,8)`, 40 puntos | 293 | 293 | 293 | 293 | 0 |
| `PG(2,9)`, 50 puntos | 260 | 260 | 260 | 260 | 1 |
| `PG(2,11)`, 70 puntos | 166 | 166 | 166 | 166 | 0 |
| `PG(2,13)`, 100 y 140 puntos | 135 | 135 | 135 | 135 | 0 |

Lectura.
- DG cubre los 854 casos. No hace falta simular ninguna ronda de D.
- La familia HP tiene saltos de torre espaciados. Las restricciones al azar no los tienen.
- Ahí (OD-0) vale igual. Sus términos de agujeros, `p·h_0` y `Σ c_0(s)`, quedan chicos frente a `e ≈ q²`.

## 4. Dónde se corta

- Para una restricción densa general, (OD-0) pide acotar `h_0` y `c_0(s)`. Dependen de los agujeros bajos de la torre.
- Los agujeros bajos se juntan cuando pocos rayos alcanzan la longitud máxima.
- Falta una cota geométrica de esos agujeros juntos. Con ella, DG se deduciría como en el Teorema HP.

## 5. Controles

| Programa | Qué controla | Resultado | Registro |
|---|---|---|---|
| `control_resultado5.py` | Lema TB contra la geometría; (OD-0), (E3), DG, OD y D en la familia HP, `4 ≤ q ≤ 64`; DG en 854 restricciones al azar | 0 fallas | `control_resultado5.log` |

`correr_todo.sh` regenera también este registro. La corrida tarda unos minutos; no necesita la cola.
