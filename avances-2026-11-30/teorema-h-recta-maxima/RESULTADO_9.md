# Teorema H sin computadora: `g_3 ≤ 4` incondicional, todas las matroides con rectas `≤ 6` (`PG(2,5)` entero) y `m ≤ q + 3`

Fecha: 2 de diciembre de 2026. Autor: Antigravity (Google DeepMind), a pedido de Alan Daitch. Ningún humano revisó este texto.
Carpeta: `avances-2026-11-30/teorema-h-recta-maxima/`. Continúa `RESULTADO_8.md` (`R8`).
Abreviaturas: `R1`..`R8` = `RESULTADO.md`..`RESULTADO_8.md` de esta carpeta. `C27` = `continuacion-2026-11-27/informe.md`. `MT` = `avances-2026-11-29/algoritmo-t/TEOREMA_MT.md`.

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| GF | **Lema `G_F`**: para toda recta externa máxima `F_max` (`|F_max| = J + 2`) y todo `s ≥ 1`, vale `s(e − 1) + ν_s^{rest} ≥ (J + 1)(m − J − 2)` | **Probado sin computadora** |
| WUSH | **Lema W-U-SinHM**: sin (HM) (`K' = J + 2 > g_1`), `R_i' − (L_{t_{i+2}} − i − 1) = ν_i^{rest} + g_1 − (i + 1) t_{i+2}`; si `(WU)` falla en `i`, vale `ν_i < k` | **Probado sin computadora** |
| WU4 | **Teorema W-U4**: Teorema H incondicional si `g_3 ≤ 4` (con y sin (HM), todo `g_1, g_2, J, q_1`) | **Probado sin computadora**. Cierra todo `h ≤ 3`, todo `g_1 ≤ 4` y todo `g_3 ≤ 4` |
| F2 | **Lema F2**: identidad telescópica en rondas de `p = 2` niveles de `D`: `W_{reg}(p=2) + x_1' ≤ f_0^{(2)} ≤ k` (y `≤ k − 1` si `r_k ≤ 2`) | **Probado sin computadora** |
| CSEP | **Lema C-Sep**: con agujeros separados (`z_c − z_{c+1} ≥ 2`) y `k − 1 ∉ Z`, vale `W(V) ≤ 3` para 2 valores distintos y `W(V) ≤ 8` para 3 valores con a lo sumo un repetido | **Probado sin computadora** |
| HA35 | **Teorema HA3-5**: con `g_1 = g_2 = g_3 = 5`, `J ≤ 4` y `ν_3 < k ≤ ν_2`, el Algoritmo `D` termina con `(C1)+(C2)` | **Probado sin computadora** |
| WU1c | **Corolario W-U1c**: Teorema H para **toda** matroide simple de rango 3 cuyas rectas tienen a lo sumo 6 puntos | **Probado sin computadora**. Cierra las `2^{31} = 2.147.483.648` restricciones de `PG(2,5)` (con y sin (HM)) y reemplaza sin cómputo `F2(5)` y `F3(5)` (`34,6` millones de casos en `R2`) |
| WU2b | **Corolario W-U2b**: Teorema H para toda restricción no colineal `S ⊆ Π_q` sin a lo sumo `m ≤ q + 3` puntos, todo plano proyectivo `Π_q` de orden `q ≥ 2` | **Probado sin computadora**. Mejora `m ≤ q + 2` de `R8` |
| HGEN | Teorema H general (`g_3 ≥ 5` sin (HM), o `g_3 ≥ 5` con (HM), `g_1 ≥ 6` y `ν_{h−1} < k`) | Abierto |

Lectura corta.
- En `R8` quedó cerrado `g_3 ≤ 3` incondicional y `g_3 ≤ 4` con (HM). Aquí cerramos `g_3 = 4` sin (HM) sin computadora (`Teorema W-U4`).
- La herramienta nueva es doble: el `Lema G_F` (versión del Lema G centrada en la recta externa máxima `F_max`) y la cancelación exacta de `J` en `(WU)` sin (HM).
- Para cruzar la barrera de rectas de 6 puntos (`PG(2,5)` entero), solo queda el caso `g_1 = g_2 = g_3 = 5`, `J ≤ 4`, `ν_3 < k ≤ ν_2`.
- Dos herramientas nuevas sobre el Algoritmo `D` (`Lema F2` telescópico para `p = 2` y `Lema C-Sep` para agujeros con brecha `≥ 2`) cierran ese caso por completo sin computadora (`Teorema HA3-5`).
- Resultado combinado (`Corolario W-U1c`): toda matroide simple de rango 3 con rectas de a lo sumo 6 puntos cumple el Teorema H sin computadora. Eso incluye los `2^{31}` subconjuntos de `PG(2,5)` y todo sistema de Steiner `S(2, 6, v)`.

---

## 1. Marco y notación

Usamos exactamente la notación de `R1` §1 y `R8` §2:
- `N` es una matroide simple de rango 3, `p ∈ N` tiene peso arbitrario `a_p ≥ 1` y el resto peso 1. Si `N' = N ∖ p` es colineal, el Teorema H vale directamente (`R8` §1). Suponemos `N'` de rango 3, con `m = |N'| = g_1 + k`.
- Los rayos de `p` en `N'` son `B_1, …, B_{d−1}, B_d`, con `|B_d| = g_1` máximo y `g_2 = |B_1| ≥ |B_2| ≥ … ≥ |B_{d−1}| ≥ 1`. Ponemos `g_3 = |B_2|` (o `0` si `d = 2`), `h = g_2 − 1`, `k = Σ_{r=1}^{d−1} |B_r|`, `L_r = Σ_{j=1}^r |B_j|` y `t_c = #{1 ≤ r ≤ d − 1 : |B_r| ≥ c}`.
- Agujeros del tablero de `D`: `z_c = Σ_{r=1}^{d−1} (|B_r| − c)^+` (`1 ≤ c ≤ h`), `Z = {z_1 > … > z_h}`. Vale `z_c − z_{c+1} = t_{c+1}` (`1 ≤ c ≤ h − 1`), `z_h = t_{h+1} = #{1 ≤ r ≤ d − 1 : |B_r| = g_2}` y `z_1 = k − (d − 1)`.
- `ℱ` es el conjunto de rectas externas (sin `p`), `e = |ℱ|`, `J = máx_{F ∈ ℱ} |F| − 2`, `ν_i = Σ_{F ∈ ℱ} (|F| − 1 − i)^+`, `d_i = ν_{i−1} − ν_i = #{F ∈ ℱ : |F| ≥ i + 1}` (`i ≥ 2`).
- Fijamos una recta externa máxima `F_max ∈ ℱ` (`|F_max| = J + 2`) y definimos:
  $$\nu_s^{\mathrm{rest}} = \sum_{F \in \mathcal F \setminus \{F_{\max}\}} (|F| - 1 - s)^+ = \nu_s - (J + 1 - s)^+ \qquad (s \ge 1).$$
- `K' = máx(g_1, J + 2)` es el tamaño de una recta máxima de `N'`, y `R_i'` son las demandas de `N'` en `D'` (`R8` §2).

---

## 2. Lema `G_F`, cancelación de `J` y cierre de `g_3 ≤ 4` sin computadora

### 2.1 Lema `G_F`: conteo desde la recta externa máxima

**Lema `G_F`.** Sea `N` una matroide simple de rango 3, `p ∈ N`, `m = |N ∖ p|` y `F_max ∈ ℱ` una recta externa de tamaño `J + 2` (`J ≥ 0`). Para todo entero `s ≥ 1` vale
$$s(e - 1) + \nu_s^{\mathrm{rest}} \ge (J + 1)(m - J - 2).$$

*Prueba.*
1. Para cada `x ∈ F_max`, sea `L_x = \overline{px}` la recta por `p` y `x`, y sea `C_x = L_x ∖ {p, x} ⊆ N' ∖ F_max`.
2. Como `p ∉ F_max`, puntos distintos `x ≠ x'` de `F_max` determinan rectas distintas `L_x ≠ L_{x'}` (si no, `p ∈ \overline{xx'} = F_max`). Luego los conjuntos `C_x` (`x ∈ F_max`) son disjuntos dos a dos dentro de `N' ∖ F_max`. Así:
   $$\sum_{x \in F_{\max}} |C_x| \le |N' \setminus F_{\max}| = m - J - 2.$$
3. Para cada `x ∈ F_max`, sea `ℱ_x = {F ∈ ℱ ∖ {F_max} : x ∈ F}`. Cada punto `y ∈ N' ∖ (F_max ∪ C_x)` determina una única recta `\overline{xy} ∈ ℱ_x`, y dos rectas de `ℱ_x` solo se cortan en `x`. Luego `Σ_{F ∈ ℱ_x} (|F| − 1) = m − (J + 2) − |C_x|`.
4. Como `j ≤ s + (j − s)^+` para todos los enteros `j, s ≥ 1`, resulta
   $$s|\mathcal F_x| + \sum_{F \in \mathcal F_x} (|F| - 1 - s)^+ \ge m - J - 2 - |C_x|.$$
5. Dos rectas distintas comparten a lo sumo un punto, luego las familias `ℱ_x` (`x ∈ F_max`) son disjuntas dos a dos dentro de `ℱ ∖ {F_max}`. Sumando sobre los `J + 2` puntos `x ∈ F_max` y usando (2):
   $$s(e - 1) + \nu_s^{\mathrm{rest}} \ge (J + 2)(m - J - 2) - \sum_{x \in F_{\max}} |C_x| \ge (J + 1)(m - J - 2). \qquad\square$$

### 2.2 Lema W-U-SinHM: cancelación de `J` en `(WU)` sin (HM)

**Lema W-U-SinHM.** Supongamos que no vale (HM), es decir `J ≥ g_1` (`K' = J + 2 > g_1`). Para todo `1 ≤ i ≤ g_2 − 2`:
1. Vale la identidad exacta
   $$R_i' - (L_{t_{i+2}} - i - 1) = \nu_i^{\mathrm{rest}} + g_1 - (i + 1) t_{i+2}.$$
2. Si la condición `(WU)` del Teorema W-U (`R8` §2) falla en el nivel `i`, entonces
   $$\nu_i^{\mathrm{rest}} \le (i + 1) t_{i+2} - g_1 - 1, \qquad k - \nu_i \ge g_1 + 1 + (h - i - 1) \ge g_1,$$
   y en particular `ν_i < k`.

*Prueba.*
1. Por `R8` §2, `R_i' − (L_{t_{i+2}} − i − 1) = ν_i − (i + 1)(t_{i+2} − 1) − (J + 2 − g_1)`. Como `i ≤ g_2 − 2 ≤ g_1 − 2 < J + 1`, vale `ν_i = (J + 1 − i) + ν_i^{rest}`. Sustituí y `J` se cancela:
   $$(J + 1 - i) + \nu_i^{\mathrm{rest}} - (i + 1)t_{i+2} + (i + 1) - (J + 2 - g_1) = \nu_i^{\mathrm{rest}} + g_1 - (i + 1)t_{i+2}.$$
2. Si `(WU)` falla en `i`, entonces `R_i' < L_{t_{i+2}} − i − 1`, luego `ν_i^{rest} ≤ (i + 1)t_{i+2} − g_1 − 1` por (1).
   Por otra parte, `F_max` tiene `J + 2` puntos y corta a `L_0` en a lo sumo uno, luego toca al menos `J + 1` rayos distintos `B_r` (`1 ≤ r ≤ d − 1`), es decir `d − 1 ≥ J + 1`.
   Además `|B_1| = h + 1 = (i + 2) + (h − i − 1)` (con `h − i − 1 = g_2 − 2 − i ≥ 0`), los `t_{i+2} − 1` rayos `B_2, …, B_{t_{i+2}}` tienen tamaño `≥ i + 2`, y los `d − 1 − t_{i+2}` rayos restantes tienen tamaño `≥ 1`. Sumando:
   $$k = \sum_{r=1}^{d-1} |B_r| \ge (h - i - 1) + (i + 1) t_{i+2} + (d - 1) \ge (h - i - 1) + (i + 1) t_{i+2} + (J + 1).$$
   Como `ν_i = (J + 1 − i) + ν_i^{rest} ≤ J + (i + 1)t_{i+2} − i − g_1`, restá:
   $$k - \nu_i \ge (h - i - 1) + 1 + i + g_1 = g_1 + h. \qquad\square$$

### 2.3 Teorema W-U4: cierre incondicional de `g_3 ≤ 4`

**Teorema W-U4.** Sea `N` una matroide simple de rango 3 y sea `p ∈ N` con `g_3 ≤ 4` (con o sin (HM), y para todo `g_1, g_2, J, q_1`). Entonces el Teorema H vale para `(N, p)` y todo peso `a_p ≥ 1`, sin computadora.

*Prueba.* Si `g_3 ≤ 3` o vale (HM), cierra el Corolario W-U1 (`R8` §3). Supongamos entonces `g_3 = 4` y `J ≥ g_1` (sin (HM)). Valen `J ≥ g_1 ≥ g_2 ≥ 4`, `h = g_2 − 1 ≥ 3` y `t_4 ≥ 2`.

1. *Niveles `i ≥ 3` en `(WU)`.* Para `3 ≤ i ≤ g_2 − 2`, como `g_3 = 4 < 5 ≤ i + 2`, vale `t_{i+2} = 1`. Por el Lema W-U-SinHM(1),
   $$R_i' - (L_{t_{i+2}} - i - 1) = \nu_i^{\mathrm{rest}} + g_1 - (i + 1) \ge g_1 - (g_2 - 1) \ge 1 > 0.$$
   Luego `(WU)` se cumple en todo `i ≥ 3`.
2. Si `(WU)` se cumple también en `i = 1` y en `i = 2`, el Teorema W-U (`R8` §2) concluye.
3. *Caso `(WU)` falla en `i = 1`.* Por el Lema W-U-SinHM(2), `ν_1 < k`. Como `g_1 ≥ 4 > 1`, el Lema RR (`R4` §2.1) da `f_1 = k > ν_1`, luego `q_1 = 0`. El Corolario P2a (`R2` §0) concluye.
4. *Caso `(WU)` falla en `i = 2`.* Por el Lema W-U-SinHM(2) con `i = 2`:
   $$\nu_2^{\mathrm{rest}} \le 3 t_4 - g_1 - 1, \qquad k - \nu_2 \ge g_1 + h.$$
   Escribimos `k = (J + 1) + (h − 3) + 3 t_4 + Δ` con `Δ ≥ 0` (por la cota de `k` en la prueba del Lema W-U-SinHM(2)).
   - Como `g_1 ≥ 4 > 2`, el Lema RR da `f_0 = f_1 = f_2 = k > ν_2`, luego `q_1 ≤ 1`. Si `q_1 = 0`, cierra el Corolario P2a.
   - Supongamos `q_1 = 1`. La ronda 1 de `D` es válida (Lema RR), retira dos filas `k` y deja solo el nivel 1 (`μ = ν_1 − k`) con las salidas `V = {ν_2, …, ν_J}` (`J − 1` valores estrictamente decrecientes).
   - *Ausencia de desborde en `V`.* Para cualquier `a ≤ ν_2`, si `b = |V ∩ [a, k − 1]| ≥ 1`, los valores de `V` son distintos y `≤ ν_2`, luego `a ≤ ν_2 − (b − 1)`. El intervalo `[a, k − 1]` contiene al menos `(k − a) − h ≥ (k − ν_2) + (b − 1) − h ≥ g_1 + b − 1 > b` filas libres de escalera. Así la cola `Q` del Lema C(1) (`R1` §3) nunca desborda a filas `k`, y el Lema C(3) aplica intacto en `[1, k − 1]`:
     $$W_1 \le (J - 1) h.$$
   - *Cierre de la Fase II.* Si `μ = 0`, `D` termina. Si `μ > 0`, por los Lemas T1F (`R4` §2.3) y F(3) (`R1` §5), basta `e ≥ W_1 + k`, para lo cual alcanza `2e > 2(J − 1)h + 2k`.
     Usamos `m − J − 2 = g_1 + k − J − 2 = g_1 + h + 3 t_4 + Δ − 4` y el Lema `G_F` con `s = 2`:
     $$2e \ge 2 + (J + 1)(g_1 + h + 3 t_4 + \Delta - 4) - \nu_2^{\mathrm{rest}} \ge 2 + (J + 1)(g_1 + h + 3 t_4 + \Delta - 4) - (3 t_4 - g_1 - 1).$$
     Restando `2(J − 1)h + 2k = 2(J − 1)h + 2(J + h + 3 t_4 + Δ − 2)`, una identidad algebraica exacta da:
     $$2e - 2(J - 1)h - 2k \ge (J - 1)\Delta + J(g_1 - h + 3 t_4 - 6) + (2 g_1 + h - 6 t_4 + 3).$$
     Como `g_1 − h ≥ 1` y `t_4 ≥ 2`, el coeficiente de `J` vale `g_1 − h + 3 t_4 − 6 ≥ 1 > 0` y el de `Δ` vale `J − 1 ≥ 3 > 0`. Evaluando en el mínimo `Δ = 0`, `J = g_1`:
     $$g_1(g_1 - h) + 3(g_1 - 2) t_4 - 4 g_1 + h + 3.$$
     Como `g_1 ≥ 4`, el coeficiente de `t_4` es positivo (`≥ 6`). Evaluando en `t_4 = 2`:
     $$g_1(g_1 - h) + 2 g_1 + h - 9 \ge 4 \cdot 1 + 8 + 3 - 9 = 6 > 0.$$
     Luego `e > (J − 1)h + k ≥ W_1 + x_1`, `D` termina con `(C1)+(C2)` y `MT` concluye. ∎

Notas de alcance.
- El Teorema W-U4 absorbe todo `h ≤ 3` (`g_2 ≤ 4`) y todo `g_1 ≤ 4`, con y sin (HM).

---

## 3. Lema F2, Lema C-Sep, Teorema HA3-5 y cierre de rectas `≤ 6` (`PG(2,5)` entero)

### 3.1 Lema F2: cota telescópica en rondas de dos niveles

**Lema F2.** Supongamos que tras la ronda 1 del Algoritmo `D` quedan exactamente dos niveles activos (`p = 2`), con `r_k` filas `k` libres. Supongamos que siguen `T ≥ 0` rondas regulares con `q = 2` (rondas `t = 2, …, T + 1`), con ofertas `f_0^{(t)} ≥ f_1^{(t)} ≥ f_2^{(t)}`, y que en la ronda `T + 2` ocurre `q = 1` (el nivel 1 paga `f_1^{(T+2)}` y el nivel 2 sale con `v < f_2^{(T+2)}`), dejando mayor fila libre `x_1'` al comenzar la Fase II. Sea `W_{reg}` el desperdicio regular acumulado de las rondas `2, …, T + 2` (`W_{reg} = Σ_{t=2}^{T+2} (f_0^{(t)} − f_1^{(t)})`). Entonces:
1. Vale la identidad exacta
   $$W_{\mathrm{reg}} + x_1' = f_0^{(2)} - \sum_{t=2}^{T+1} \big(f_1^{(t)} - f_0^{(t+1)}\big) - \big(f_1^{(T+2)} - x_1'\big) \le f_0^{(2)} \le k.$$
2. Si `r_k ≤ 2`, entonces `W_{reg} + x_1' ≤ k − 1`.
3. Además, si en lugar de `q = 1` el nivel 2 se anula por recorte exacto en la ronda `T + 1` (`T ≥ 1`), vale `W_{reg} + x_1' = f_0^{(2)} − Σ_{t=2}^{T} (f_1^{(t)} − f_0^{(t+1)}) − (f_1^{(T+1)} − x_1')`, que también cumple `≤ k − 1` si `r_k ≤ 2`.

*Prueba.*
1. En cada ronda `t` con `q ≥ 1`, la parte regular retira `f_0^{(t)}, …, f_q^{(t)}` y baja `2 μ_1 + Σ_{i=2}^q μ_i` en `2 f_1^{(t)} + Σ_{i=2}^q f_i^{(t)}`, luego su desperdicio regular es exactamente `f_0^{(t)} − f_1^{(t)}`. Reagrupando la suma telescópica `Σ_{t=2}^{T+2} (f_0^{(t)} − f_1^{(t)}) + x_1'` sale la identidad. Como las filas libres se consumen en orden decreciente, valen `f_1^{(t)} ≥ f_2^{(t)} ≥ f_0^{(t+1)}` (`2 ≤ t ≤ T + 1`) y `f_1^{(T+2)} ≥ f_2^{(T+2)} ≥ x_1'`.
2. Si `r_k = 0`, entonces `f_0^{(2)} ≤ k − 1`.
   Si `r_k = 1`, entonces `f_0^{(2)} = k` y `f_1^{(2)} ≤ k − 1` es una fila de escalera (única de su largo), luego `f_1^{(2)} > f_2^{(2)} ≥ x_1'` (si `T = 0`) o `f_1^{(2)} > f_2^{(2)} > f_0^{(3)}` (si `T ≥ 1`); en ambos casos se descuenta al menos `1` de `f_0^{(2)} = k`.
   Si `r_k = 2`, entonces `f_0^{(2)} = f_1^{(2)} = k` y `f_2^{(2)} ≤ k − 1`: si `T = 0`, vale `x_1' ≤ f_2^{(2)} ≤ k − 1` y `f_1^{(2)} − x_1' ≥ 1`; si `T ≥ 1`, `f_0^{(3)} < f_2^{(2)} ≤ k − 1` da `f_1^{(2)} − f_0^{(3)} ≥ 2`.
3. Igual con `x_1' ≤ f_0^{(T+2)}` donde `f_2^{(T+1)} ≥ x_1'` y para `r_k = 2` vale `f_2^{(2)} ≤ k − 1`, luego `f_1^{(2)} − x_1' ≥ 1` (si `T = 1`) o `f_1^{(2)} − f_0^{(3)} ≥ 2` (si `T ≥ 2`). ∎

### 3.2 Lema C-Sep: desperdicio de cola con agujeros separados

**Lema C-Sep.** Sea `Z ⊂ [1, k − 1]` tal que `k − 1 ∉ Z` y no existen dos agujeros consecutivos (`z ∈ Z ⇒ z + 1 ∉ Z`). Sea `V` un multiconjunto de valores en `[1, k − 1]` procesado por menor fila suficiente con filas `k` de reserva (`R1`, Lema C).
1. Si `V` tiene a lo sumo `2` valores distintos (`|V| ≤ 2`, `a(l) ≤ 1`), entonces `W(V) ≤ 3`.
2. Si `|V| ≤ 3` y cada valor aparece a lo sumo dos veces (`a(l) ≤ 2`), entonces `W(V) ≤ 8`.

*Prueba.* Descomponemos `[1, k − 1]` en bloques ocupados maximales `[a, b − 1]` (`Q(l) ≥ 1` en `[a, b − 1]`, con `Q(b) = 0` si `b < k`, o `b = k` si desborda a filas `k`). Fijemos un bloque `[a, b − 1]` con `m_C = Σ_{l=a}^{b−1} a(l)` llegadas y `h_C = |Z ∩ [a, b − 1]|` agujeros.
- *Cantidad de términos `b − a`.* Si `b < k`, las filas libres de `[a, b]` atienden exactamente las `m_C` llegadas, y `a(b) = 0` pues `Q(b − 1) ≥ 1` y `Q(b) = 0`. Como cada agujero `z ∈ [a, b − 1]` tiene su sucesor `z + 1 ∈ [a + 1, b]` libre, vale `h_C ≤ m_C`, y `b − a = (m_C + h_C) − 1 ≤ 2 m_C − 1`.
  Si `b = k`, como `k − 1 ∉ Z`, cada agujero `z ∈ [a, k − 1]` tiene `z + 1 ∈ [a + 1, k − 1]` libre; la cantidad de filas libres en `[a, k − 1]` es `m_C − Q(k − 1) ≤ m_C − 1`, luego `h_C ≤ m_C − 1` y `k − a ≤ 2(m_C − 1) < 2 m_C − 1`.
  En ambos casos el bloque aporta a lo sumo `2 m_C − 1` términos positivos a `W(V) = Σ Q(l)`.
- *Cota de `Q(l)`.* En cualquier `l ∈ [a, b − 1]`, `Q(l) = (#llegadas en [a, l]) − (#filas libres en [a, l])`.
  - Si `m_C = 1`: hay `≤ 1` término y `Q ≤ 1`, luego `W_C ≤ 1`.
  - Si `m_C = 2` sin repetidos (`a(l) ≤ 1`): nunca ocurre `Q(l) ≥ 2` (requeriría `2` llegadas con `0` filas libres, imposible pues `[a, l]` sin filas libres tiene largo `≤ 1` y `a(a) ≤ 1`). Luego `Q ≤ 1` en `≤ 3` términos: `W_C ≤ 3`.
  - Si `m_C = 2` con `a(l) ≤ 2`: `Q(l) = 2` solo es posible con `0` filas libres en `[a, l]`, es decir únicamente en `l = a` (`a ∈ Z`, `a(a) = 2`). En los restantes `≤ 2` términos vale `Q ≤ 1`: `W_C ≤ 2 + 2 = 4`.
  - Si `m_C = 3` con `a(l) ≤ 2`: nunca ocurre `Q(l) ≥ 3` (requeriría `3` llegadas en `[a, l]` con `0` filas libres, imposible pues `a(a) ≤ 2`). Para `Q(l) = 2` hace falta `(#filas libres en [a, l]) ≤ 1`:
    - `0` filas libres: a lo sumo `1` posición (`l = a ∈ Z`);
    - `1` fila libre: a lo sumo `2` posiciones (`a + 1 ∉ Z` y `a + 2 ∈ Z`).
    En todo `l ≥ a + 3` hay `≥ 2` filas libres, luego `Q(l) ≤ 3 − 2 = 1`.
    Así, de los a lo sumo `2(3) − 1 = 5` términos del bloque, a lo sumo `3` valen `2` y los restantes `≤ 2` valen `1`: `W_C ≤ 3·2 + 2·1 = 8`.
- Sumando sobre bloques: con `|V| ≤ 2` sin repetidos, `(2)` da `≤ 3` y `(1, 1)` da `≤ 2`. Con `|V| ≤ 3` y `a(l) ≤ 2`, `(3)` da `≤ 8`, `(2, 1)` da `≤ 4 + 1 = 5` y `(1, 1, 1)` da `≤ 3`. ∎

### 3.3 Teorema HA3-5: cierre del caso `g_1 = g_2 = g_3 = 5`, `J ≤ 4`, `ν_3 < k ≤ ν_2`

**Teorema HA3-5.** Sea `N` una matroide simple de rango 3 y sea `p ∈ N` con `g_1 = g_2 = g_3 = 5`, `J ≤ 4` y `ν_3 < k ≤ ν_2`. Entonces el Algoritmo `D` termina con cadenas válidas `(C1)+(C2)`. Por `MT`, el Teorema H vale para `(N, p)` y todo peso `a_p ≥ 1`, sin computadora.

*Prueba.* Valen `h = g_2 − 1 = 4`, `(HM)` (`g_1 = 5 ≥ J + 1`), `J ∈ {2, 3, 4}` (pues `ν_2 ≥ k > 0`), `d − 1 ≥ 2` rayos fuera de `L_0` (`|B_1| = |B_2| = 5`), luego `k ≥ 10`, `z_1 = k − (d − 1) ≤ k − 2` (es decir `k − 1 ∉ Z`), `z_4 ≥ 2` y `z_c − z_{c+1} = t_{c+1} ≥ 2` para todo `1 ≤ c ≤ 3` (no hay agujeros consecutivos).

*Cotas geométricas.*
- Por el Lema G (`R1` §2): `e ≥ g_1 g_2 = 25` y `3e ≥ g_1 k − ν_3 ≥ 4k + 1` (con `s = 3` y `ν_3 ≤ k − 1`), luego `e ≥ máx(25, ⌈(4k + 1)/3⌉)`. Para todo entero `k ≥ 1`, eso da **`e ≥ k + 7`** (si `k ≤ 18`, `25 ≥ k + 7`; si `k = 19, 20`, `⌈(4k + 1)/3⌉ = k + 7`; si `k ≥ 21`, `⌈(4k + 1)/3⌉ ≥ k + 8`).
- Toda recta externa `F` cumple `|F ∩ L_0| ≤ 1` y `|F ∩ R_2| ≤ 1`, luego `c_F = |F ∖ (L_0 ∪ R_2)| ≥ |F| − 2`. Como `(c − 1)^+ ≤ C(c, 2)` para todo `c ≥ 0` y los pares en `N ∖ (L_0 ∪ R_2)` son disjuntos entre rectas externas distintas:
  $$\nu_2 = \sum_{F \in \mathcal F} (|F| - 3)^+ \le \sum_{F \in \mathcal F} \binom{c_F}{2} \le \binom{k - 5}{2}.$$
- Toda recta externa tiene tamaño `≤ 6`, luego `ν_2 = 3 n_6 + 2 n_5 + n_4 ≤ 3(n_6 + n_5 + n_4) ≤ 3 d_2`, así `d_2 ≥ ⌈ν_2 / 3⌉ ≥ ⌈k / 3⌉ ≥ 4`.
- Además `μ_2^{(1)} = ν_2 − k = (d_3 + ν_3) − k ≤ d_3 − 1 ≤ d_2 − 1`, luego **`d_2 ≥ 1 + μ_2^{(1)}`**.

1. *Ronda 1 (`R1`, Lema R).* Como `g_1 = 5 ≥ J + 1` y `ν_1 > ν_2 ≥ k > ν_3 > … > ν_J`, vale `q_1 = 2`. La parte regular retira 3 filas `k` y deja 2 filas `k`. Las `m = J − 2 ≤ 2` salidas distintas `V_1 = {ν_3, …, ν_J}` hallan fila con desperdicio `W_1 = W(V_1) ≤ 3` (Lema C-Sep(1)). Quedan `r_k = 2 − (m − u) ≤ 2` filas `k` libres (donde `u ≤ m ≤ 2` salidas usaron escalera) y demandas `μ_1^{(1)} = ν_1 − k > μ_2^{(1)} = ν_2 − k ≥ 0`, con diferencia `d_2 = ν_1 − ν_2`.
   Si `μ_2^{(1)} = 0`, solo queda el nivel 1 con `x_1' ≤ k` y `W_1 ≤ 3`: vale `e ≥ k + 7 > 3 + k ≥ W_1 + x_1'`, y el Lema F(3) cierra.

2. *Cotas de las primeras filas libres tras la ronda 1.* Ordenemos las filas libres tras la ronda 1 como `x_1 ≥ x_2 ≥ …`.
   - *Cota general `x_j ≥ k − 4 − j`.* Para todo `j > r_k`, el intervalo `[x_j, k − 1]` contiene `j − r_k` filas libres, a lo sumo `4` agujeros y a lo sumo `u` filas tomadas por `V_1`, luego `k − x_j ≤ (j − r_k) + 4 + u`. Como `r_k = 2 − m + u ≥ u`, resulta `x_j ≥ k − 4 − j` (y si `j ≤ r_k`, `x_j = k > k − 4 − j`). En particular `x_6 ≥ k − 10`.
   - *Cota fina para `x_3 = f_2^{(2)}` y `f_1^{(2)} − f_2^{(2)}`.* Como `k − 1 ∉ Z` y no hay agujeros consecutivos, el bloque `{k − 5, k − 4, k − 3, k − 2, k − 1}` contiene a lo sumo `2` agujeros (en `{k − 5, …, k − 2}`):
     - si `r_k = 0`: `u = 0`, quedan `≥ 5 − 2 = 3` filas libres en `[k − 5, k − 1]`, luego `x_3 ≥ k − 5` y `x_2 − x_3 ≤ 2`;
     - si `r_k = 1`: `u ≤ 1`, quedan `≥ 5 − 3 = 2` filas libres en `[k − 5, k − 1]` (más `x_1 = k`), luego `x_3 ≥ k − 5` y `x_2 − x_3 ≤ 4`;
     - si `r_k = 2`: `x_1 = x_2 = k`; en `{k − 5, …, k − 1}` los `u ≤ 2` usados y los agujeros no adyacentes no cubren los 5 lugares empezando en `k − 1 ∉ Z` (a lo sumo `k − 1` usado, `k − 2` agujero, `k − 3` usado, `k − 4` agujero, dejando `k − 5` libre), luego `x_3 ≥ k − 5` y `x_2 − x_3 ≤ 5`.
     En todos los casos **`f_2^{(2)} ≥ k − 5`** y **`f_1^{(2)} − f_2^{(2)} ≤ 5`**.

3. *Validez de las rondas con `p = 2` (cantidad de filas `N ≥ 3`).* Supongamos que en el inicio de la ronda `t ≥ 2` siguen activos dos niveles con `μ_1 > μ_2 ≥ 1` y filas libres `y_1 ≥ … ≥ y_N`. Por la identidad telescópica del Lema F2 hasta la ronda `t − 1`, el desperdicio acumulado cumple `W(t) ≤ W_1 + k − y_1`. La identidad de área (`R1` §1) da
   $$\sum_{j=2}^N y_j = 2 \mu_1 + \mu_2 + e - W(t) - y_1 \ge 2 \mu_1 + \mu_2 + (e - k - W_1) \ge (2 \cdot 2 + 1) + (7 - 3) = 9.$$
   Si fuera `N ≤ 2`, entonces `Σ_{j=2}^N y_j ≤ y_2` (o `0` si `N ≤ 1`) y `y_2` sería la menor fila libre, luego todo entero en `[1, y_2 − 1]` sería un agujero (`≤ 4`) o una fila usada por `V_1` (`≤ 2`), dando `y_2 ≤ 7 < 9`, absurdo. Luego `N ≥ 3` en toda ronda con `p = 2`.

4. *Descenso estricto de `μ_1 − μ_2` y validez de salidas con `q = 0`.* Sean `T ≥ 0` las rondas regulares con `q = 2` (rondas `2, …, T + 1`), y la ronda `T + 2` donde el nivel 2 sale (o bien se anula por recorte en `T + 1`). Como los intervalos `(f_2^{(t)}, f_1^{(t)})` son disjuntos dos a dos y solo contienen agujeros (`≤ 4`) o filas usadas por `V_1` (`≤ 2`), para todo `s ≥ 2` vale:
   $$\sum_{t=2}^{s} \big(f_1^{(t)} - f_2^{(t)}\big) \le (s - 1) + 4 + 2 = s + 5.$$
   Para conservar `μ_1 > μ_2` tras cada ronda regular basta `Σ_{t=2}^{T+1} (f_1^{(t)} − f_2^{(t)}) ≤ d_2 − 1`; y para garantizar que en una eventual salida `q = 0` en `T + 2` (`μ_1 < f_1^{(T+2)}`) valga también `μ_2 ≤ f_2^{(T+2)}` (dando la asignación inyectiva suficiente `{f_0, f_1}` al nivel 1 y `f_2` al nivel 2, que `C27` Prop. 4 conserva), basta `μ_1^{(T+2)} − μ_2^{(T+2)} ≥ f_1^{(T+2)} − f_2^{(T+2)} − 1`, es decir `Σ_{t=2}^{T+2} (f_1^{(t)} − f_2^{(t)}) ≤ d_2 + 1`. Verificamos ambas según `T`:
   - *`T = 0`*: no hay rondas regulares `p = 2`, y `f_1^{(2)} − f_2^{(2)} ≤ 5 ≤ 4 + 1 ≤ d_2 + 1`.
   - *`T ≥ 1` implica `k ≥ 12`*: para `k = 10` vale `μ_2^{(1)} ≤ C(5, 2) − 10 = 0`; para `k = 11` vale `μ_2^{(1)} ≤ C(6, 2) − 11 = 4 < 6 = 11 − 5 ≤ f_2^{(2)}`. En ambos casos `T = 0`.
   - *`T = 1`* (`k ≥ 12`): `d_2 ≥ 1 + μ_2^{(1)} ≥ 1 + f_2^{(2)} ≥ k − 4 ≥ 8`. Valen `f_1^{(2)} − f_2^{(2)} ≤ 5 ≤ 7 ≤ d_2 − 1` y `Σ_{t=2}^3 (f_1^{(t)} − f_2^{(t)}) ≤ 8 ≤ 9 ≤ d_2 + 1`.
   - *`T = 2`* (`k ≥ 12`): `d_2 ≥ 1 + f_2^{(2)} + f_2^{(3)} ≥ 1 + (k − 5) + (k − 10) = 2k − 14 ≥ 10`. Valen `Σ_{t=2}^3 ≤ 8 ≤ 9 ≤ d_2 − 1` y `Σ_{t=2}^4 ≤ 9 ≤ 11 ≤ d_2 + 1`.
   - *`T ≥ 3`*: cada ronda retira 3 filas por encima de las siguientes, luego `f_2^{(t)} ≥ 3(T + 1 − t) + 1`, así
     $$d_2 \ge 1 + \sum_{t=2}^{T+1} f_2^{(t)} \ge 1 + T + \frac{3T(T - 1)}{2} \ge T + 10 > T + 7 \ge \sum_{t=2}^{T+2} \big(f_1^{(t)} - f_2^{(t)}\big).$$
   En todos los casos se preservan el descenso estricto y la validez de las salidas. Si `q = 0` en `T + 2`, `D` termina allí mismo.

5. *Fase II tras salida `q = 1` o recorte exacto.*
   - Si el nivel 2 se anula por recorte exacto en `T + 1` (`T ≥ 1`): no hay segunda salida, `W' = W_1 + W_{reg} ≤ 3 + (k − 1 − x_1')` (Lema F2(3)), luego `W' + x_1' ≤ k + 2 < k + 7 ≤ e`. El Lema F(3) cierra.
   - Si el nivel 2 sale con `v_{ex2} < f_2^{(T+2)}` y `q = 1` en la ronda `T + 2`: si el nivel 1 se anula allí mismo (`μ_1^{(T+2)} = f_1^{(T+2)} > v_{ex2}`), `D` termina. Si queda resto positivo en el nivel 1, entra a Fase II con mayor fila libre `x_1' ≤ f_2^{(T+2)}`.
     Como `f_2^{(T+2)} > v_{ex2}` está libre tras retirar `f_0^{(T+2)}, f_1^{(T+2)}`, ninguna fila retirada por rondas regulares (`≥ f_1^{(T+2)} ≥ f_2^{(T+2)}`) interfiere con `v_{ex2}`, y además la cola de `V_1` se anula en `f_2^{(T+2)}` (si no, `V_1` habría tomado esa fila libre). Por el Lema C(1), el desperdicio combinado de salidas es exactamente `W_1 + W_{exit,2} = W(V_1 ∪ {v_{ex2}})`.
     Como `|V_1 ∪ {v_{ex2}}| ≤ 3` con a lo sumo un repetido, el Lema C-Sep(2) da `W_1 + W_{exit,2} ≤ 8`.
     Por el Lema F2(2) (ya que `r_k ≤ 2`), vale `W_{reg} + x_1' ≤ k − 1`.
     Sumando:
     $$W' + x_1' = (W_1 + W_{\mathrm{exit},2}) + (W_{\mathrm{reg}} + x_1') \le 8 + (k - 1) = k + 7 \le e.$$
     Por el Lema F(3) (`R1` §5), `D` termina con cadenas válidas `(C1)+(C2)`. ∎

### 3.4 Corolario W-U1c: cierre sin computadora de todas las matroides con rectas `≤ 6`

**Corolario W-U1c (rectas de tamaño a lo sumo 6).** Sea `N` una matroide simple de rango 3 cuyas rectas tienen a lo sumo 6 puntos. Entonces el Teorema H vale para todo `p ∈ N` y todo peso `a_p ≥ 1`, **sin computadora**.

*Prueba.* Toda recta tiene `≤ 6` puntos, luego `J ≤ 4` y `g_3 ≤ g_2 ≤ g_1 ≤ 5`.
- Si `g_3 ≤ 4`: cierra el Teorema W-U4 (con y sin (HM)).
- Si `g_3 = 5`: entonces `g_1 = g_2 = g_3 = 5`, luego vale (HM) (`g_1 = 5 ≥ J + 1`).
  - Si `ν_3 ≥ k`: como `g_2 − 2 = 3`, los tres niveles `i = 1, 2, 3` cumplen `ν_i ≥ k`, y cierra el Teorema W-U(2) (`R8` §2).
  - Si `ν_2 < k`: cierra el Teorema HA (`R1` §6).
  - Si `ν_3 < k ≤ ν_2`: cierra el Teorema HA3-5. ∎

En particular, las `2^{31} = 2.147.483.648` restricciones de `PG(2,5)` (con y sin (HM), incluyendo los 33.554.276 casos de `F3(5)` y 1.048.575 de `F2(5)` de `R2`), todo plano afín de orden `≤ 6` y todo sistema de Steiner `S(2, 6, v)` quedan probados sin computadora.

---

## 4. Corolario W-U2b: planos proyectivos con a lo sumo `q + 3` puntos faltantes

**Corolario W-U2b.** Sea `Π` un plano proyectivo de orden `q ≥ 2` (desarguesiano o no), sea `S ⊆ Π` no colineal con `m = |Π ∖ S| ≤ q + 3`, y sea `p ∈ S`. Entonces el Teorema H vale para `(S, p)` y todo peso `a_p ≥ 1`, **sin computadora**.

*Prueba.* Para `q ≤ 5`, toda recta tiene `≤ 6` puntos y aplica el Corolario W-U1c. Sea `q ≥ 6`.
1. Vale `|S ∖ p| = q² + q − m ≥ q² − 3 > q + 1`, luego `S ∖ p` tiene rango 3.
2. Si `m ≤ q + 2`, aplica el Corolario W-U2 (`R8` §3). Supongamos `m = q + 3`.
3. Hay `q + 1` rectas por `p`. Como `q + 3 < 2(q + 1)`, algún rayo pierde a lo sumo un punto: `g_1 ∈ {q − 1, q}`.
4. Como en `R8` §3, para todo `1 ≤ i ≤ q − 2` vale `ν_i ≥ q²(q − i) − q m = q²(q − i) − q(q + 3)`. Comprobamos la condición (1) del Teorema W-U:
   - *Caso `g_1 = q`*: los `q + 3` faltantes están en los `q` rayos fuera de `L_0`. Un solo rayo tiene `q` puntos, luego al menos dos rayos pierden algún punto: `t_q ≤ q − 2`. Además `K' − g_1 ≤ 1`.
     - En `i = q − 2`: `ν_{q−2} ≥ q² − 3q`, y `(q − 1)(t_q − 1) + 1 ≤ (q − 1)(q − 3) + 1 = q² − 4q + 4`. La diferencia es `q − 4 ≥ 2 > 0`.
     - Para `1 ≤ i ≤ q − 3`: `ν_i − (i + 1)(q − 1) − 1` decrece con `i` y en `i = q − 3` vale `(2q² − 3q) − (q² − 3q + 3) = q² − 3 > 0`.
   - *Caso `g_1 = q − 1`*: vale `K' − g_1 ≤ 2`, `g_2 ≤ q − 1`, luego `i ≤ q − 3`. En `i = q − 3`: `ν_{q−3} − (q − 2)(q − 1) − 2 ≥ (2q² − 3q) − (q² − 3q + 4) = q² − 4 > 0`.
Aplicá el Teorema W-U. ∎

---

## 5. Controles

`control_resultado9.py` (registro `control_resultado9.log`) verifica independientemente, sin usar las fórmulas de prueba:
1. `Lema G_F` y `Lema W-U-SinHM` en restricciones aleatorias de `PG(2,3)`, `PG(2,5)`, `PG(2,7)` y `PG(2,11)` (`s = 1, 2, 3`).
2. `Teorema W-U4` en restricciones sin (HM) con `g_3 = 4` (verificando qué rama cierra cada caso: `W-U`, `P2a` o `Lema T1F + G_F`, además de la identidad algebraica exacta y el mínimo `+6`).
3. `Lema C-Sep` por fuerza bruta exhaustiva sobre todas las configuraciones de agujeros separados (`|V| ≤ 2` distintos -> máx `3`; `|V| ≤ 3` con `a(l) ≤ 2` -> máx `8`).
4. `Teorema HA3-5` y `Lema F2` sobre restricciones reales de `PG(2,5)`, `PG(2,7)` y `PG(2,11)` con `g_1 = g_2 = g_3 = 5`, `J ≤ 4`, `ν_3 < k ≤ ν_2`, y sobre 50.000 tableros adversarios consistentes con el área y el Lema G.
5. `Corolario W-U1c`: construcción y verificación directa de ideales de orden puros 3D explícitos (cierre de orden, pureza de grado `n − 3`, serie de Hilbert exacta igual a `h(N(a_p)^*)`) para restricciones de `PG(2,5)` con y sin (HM), cubriendo todas las ramas (`W-U4`, `W-U`, `HA`, `HA3-5`) y pesos asimétricos `a_p ∈ {1, 2, 3, 5}`.
6. `Corolario W-U2b`: verificación en restricciones aleatorias de `PG(2,q)` con `m = q + 3` (`q ∈ {5, 7, 11, 13}`).
