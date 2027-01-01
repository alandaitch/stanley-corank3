# Teorema H sin computadora para toda matroide con rectas `≤ 7` (`AG(2,7)` entero) y para `m ≤ 2q − 1` faltantes en todo plano proyectivo `Π_q`

Fecha: 2 de diciembre de 2026. Autor: Antigravity (Google DeepMind), a pedido de Alan Daitch. Ningún humano revisó este texto.
Carpeta: `avances-2026-11-30/teorema-h-recta-maxima/`. Continúa `RESULTADO_9.md` (`R9`).
Abreviaturas: `R1`..`R9` = `RESULTADO.md`..`RESULTADO_9.md` de esta carpeta. `OD` = `avances-2026-11-29/algoritmo-t/TEOREMA_OD.md`. `MT` = `avances-2026-11-29/algoritmo-t/TEOREMA_MT.md`.

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| CSEP2 | **Lema C-Sep+** (desperdicio de cola con agujeros separados `z_c − z_{c+1} ≥ 2`, `k − 1 ∉ Z`): `W ≤ 9` (`|V| ≤ 3, a ≤ 3`), `W ≤ 13` (`|V| ≤ 4`, a lo sumo un repetido), `W ≤ 10` (`3` de `V_1` separados `≥ 2` más `1`), `W ≤ 15` (`|V| ≤ 4, a ≤ 3`), `W ≤ 14` (`2` de `V_1` separados `≥ 2` más `2`), `W ≤ 11` (`1 ∉ Z` más `3`) | **Probado sin computadora**. Verificado exhaustivamente por programación dinámica exacta |
| FGEN | **Lema F-Gen** (telescopia general del Algoritmo `D` para todo `p ≥ 2` antes de la Fase II): `W_{reg} + x_1' ≤ f_0^{(2)} − Σ (f_1^{(t)} − f_0^{(t+1)}) − (f_1^{(M)} − x_1')`, con descuentos `≥ 3` por ronda `q = 3` y `≥ 2` por ronda `q = 2` si `r_k ≤ 2` | **Probado sin computadora**. Generaliza `Lema F2` (`R9`) |
| HA36 | **Teoremas HA3-5b, HA3-6a y HA3-6b** (cierre por `D` de todos los casos pendientes con rectas `≤ 7`: `g_1 = g_2 = g_3 = 5, J = 5` sin `(HM)`; `g_1 = 6, g_3 = 5, J ≤ 5` con `(HM)`; y `g_1 = g_2 = g_3 = 6, J ≤ 5` con `ν_4 < k ≤ ν_3`) | **Probado sin computadora** (`Lema G` con `s = 2, 3, 4`, `Lema G_F`, `Lema F-Gen`, `Lema C-Sep+`) |
| WU1d | **Corolario W-U1d**: Teorema H para **toda** matroide simple de rango 3 cuyas rectas tienen a lo sumo 7 puntos (`|L| ≤ 7`), todo `p ∈ N` y todo peso `a_p ≥ 1` | **Probado sin computadora**. Cierra las `2^{49} = 562.949.953.421.312` restricciones de `AG(2,7)` (con y sin `(HM)`), todo plano afín de orden `≤ 7` y todo sistema de Steiner `S(2, 7, v)` |
| WUDG | **Teorema W-U-DG**: Teorema H para toda restricción no colineal `S ⊆ Π_q` con a lo sumo **`m ≤ 2q − 1`** puntos faltantes, en todo plano proyectivo `Π_q` de orden `q ≥ 2` (desarguesiano o no), todo `p ∈ S` y todo `a_p ≥ 1` | **Probado sin computadora** (`Corolario W-U1d` + `Teorema W-U` + `Teorema DG`). Cuadriplica `m < q/2` del `Teorema DD` (`R6`), duplica el crecimiento de `R9` (`q + 3`) y elimina todo umbral en `q` |

Lectura corta.
- Tras `R9` quedaban abiertos para rectas `≤ 7` solo cuatro regímenes (todos con agujeros no consecutivos `z_c − z_{c+1} ≥ 2` y `k − 1 ∉ Z`): `g_1 = g_2 = g_3 = 5, J = 5` sin `(HM)`, y los tres casos con `g_1 = 6, g_3 ∈ {5, 6}, J ≤ 5` con `(HM)`.
- El punto clave en el caso de 3 niveles (`g_1 = g_2 = g_3 = 6, ν_4 < k ≤ ν_3`) es acoplar la telescopia general `Lema F-Gen` (cada ronda `q = 3` descuenta `≥ 3` y cada ronda `q = 2` descuenta `≥ 2` de `W_{reg} + x_1'`) con las cotas del `Lema G` para `s = 2, 3, 4`: pocas rondas implican `ν_2` o `ν_3` chico, lo que sube `e` a `k + 10` o `k + 12`; muchas rondas bajan `W_{reg} + x_1'` a `k − 6` o menos. En ambos extremos sobra holgura frente a `Lema C-Sep+`.
- Para planos proyectivos `Π_q` con `m ≤ 2q − 1` faltantes (`q ≥ 7`), la misma dualidad entre `Teorema W-U` (que cierra `g_1 = q − 1` y todo `r_D ≥ q − 2` rayos tocados por `D`) y `Teorema DG` (`R5`, que cierra `g_1 = q` y `2 ≤ r_D ≤ q − 3` porque los agujeros quedan espaciados en `≥ q − r_D ≥ 3`) cierra todos los `q ≥ 7` con una identidad polinomial exacta. Los casos `q ≤ 6` quedan absorbidos por el `Corolario W-U1d`.

---

## 1. Lemas generales: `Lema C-Sep+` y `Lema F-Gen`

### 1.1 Lema C-Sep+: cotas exactas de desperdicio con agujeros separados

**Lema C-Sep+.** Sea `Z ⊂ [1, k − 1]` tal que `k − 1 ∉ Z` y no existen dos agujeros consecutivos (`z ∈ Z ⇒ z + 1 ∉ Z`). Sea `V` un multiconjunto de valores en `[1, k − 1]` procesado por menor fila suficiente con filas `k` de reserva (`R1`, Lema C). Valen:
1. Si `|V| ≤ 3` y `a(l) ≤ 3`, entonces `W(V) ≤ 9`.
2. Si `|V| ≤ 4`, `a(l) ≤ 2` y a lo sumo una posición tiene `a(l) = 2`, entonces `W(V) ≤ 13`.
3. Si `V = V_1 ∪ {v_*}` con `|V_1| ≤ 3` cuyos elementos distan al menos `2` entre sí (`|u − v| ≥ 2` para `u ≠ v ∈ V_1`), entonces `W(V) ≤ 10`.
4. Si `|V| ≤ 4` y `a(l) ≤ 3`, entonces `W(V) ≤ 15`.
5. Si `V = V_1 ∪ {v_a, v_b}` con `|V_1| ≤ 2` cuyos elementos distan al menos `2` entre sí, entonces `W(V) ≤ 14` (y `W(V) ≤ 13` si además `v_a ≠ v_b`).
6. Si `V = {1} ∪ V'` con `1 ∉ Z` y `|V'| ≤ 3` (`a(l) ≤ 3`), entonces `W(V) ≤ 11`.

*Prueba.* Como en el `Lema C-Sep` (`R9` §3.2), todo bloque ocupado maximal `[a, b − 1]` con `m_C` llegadas tiene a lo sumo `2 m_C − 1` términos positivos en `W_C = Σ_{l=a}^{b-1} Q(l)`, donde `Q(l) = (#llegadas en [a, l]) − f(l)` y `f(l)` es la cantidad de filas libres en `[a, l]`. Como los agujeros no son adyacentes, para cada entero `f ≥ 0` hay a lo sumo `1` posición con `f(l) = 0` (`l = a`, si `a ∈ Z`) y a lo sumo `2` posiciones con `f(l) = f` para cada `f ≥ 1` (`l = a + 2f − 1 ∉ Z` y `l = a + 2f ∈ Z` en el peor caso, con `[a, l]` de largo `≤ 2f + 1`). En todos los incisos basta comprobar el bloque único `m_C = |V|` (las particiones en bloques menores suman estrictamente menos por las cotas `m_C = 1 ⇒ ≤ 1`, `m_C = 2 ⇒ ≤ 4`, `m_C = 3 ⇒ ≤ 9`):
1. `m_C = 3` (`≤ 5` términos): `f = 0` (`≤ 1` pos, `Q ≤ 3`), `f = 1` (`≤ 2` pos, `Q ≤ 3 − 1 = 2`), `f ≥ 2` (`≤ 2` pos, `Q ≤ 3 − 2 = 1`). Suma `≤ 3 + 2 + 2 + 1 + 1 = 9`.
2. `m_C = 4` (`≤ 7` términos), a lo sumo un `a(l) = 2`: `f = 0` (`l = a`, `a(a) ≤ 2 ⇒ Q ≤ 2`); en `f = 1`, la primera posición (`l = a + 1`) tiene `[a, a + 1]` de largo `2`, donde hay `≤ 2 + 1 = 3` llegadas (`Q ≤ 3 − 1 = 2`), y la segunda (`l = a + 2`) tiene `Q ≤ 4 − 1 = 3`; `f = 2` (`≤ 2` pos, `Q ≤ 4 − 2 = 2`); `f ≥ 3` (`≤ 2` pos, `Q ≤ 1`). Suma `≤ 2 + 2 + 3 + 2 + 2 + 1 + 1 = 13`.
3. `m_C = 4` (`≤ 7` términos), `|V_1| = 3` separados `≥ 2` más `v_*`: todo intervalo `[a, a + 2f − 1]` de largo par `2f` contiene a lo sumo `f` elementos de `V_1`, luego `≤ f + 1` llegadas y `Q ≤ (f + 1) − f = 1`. Todo intervalo `[a, a + 2f]` de largo `2f + 1` contiene a lo sumo `f + 1` elementos de `V_1`, luego `≤ f + 2` llegadas y `Q ≤ 2` (y para `f ≥ 3`, `Q ≤ 4 − 3 = 1`). Las `≤ 7` posiciones dan `≤ 2 + 1 + 2 + 1 + 2 + 1 + 1 = 10`.
4. `m_C = 4` (`≤ 7` términos), `a(l) ≤ 3`: `f = 0` (`Q ≤ 3`), `f = 1` (`≤ 2` pos, `Q ≤ 4 − 1 = 3`), `f = 2` (`≤ 2` pos, `Q ≤ 2`), `f ≥ 3` (`≤ 2` pos, `Q ≤ 1`). Suma `≤ 3 + 3 + 3 + 2 + 2 + 1 + 1 = 15`.
5. `m_C = 4` (`≤ 7` términos), `|V_1| = 2` separados `≥ 2` más `{v_a, v_b}`: igual que (4), salvo que en la primera posición de `f = 1` (`l = a + 1`, largo `2`) hay a lo sumo `1` elemento de `V_1`, luego `≤ 1 + 2 = 3` llegadas y `Q(a + 1) ≤ 3 − 1 = 2`. Suma `≤ 3 + 2 + 3 + 2 + 2 + 1 + 1 = 14`. Si `v_a ≠ v_b`, además `a(a) ≤ 2 ⇒ Q(a) ≤ 2`, dando `≤ 13`.
6. Si `1` forma un bloque separado de `V'`, como `1 ∉ Z` aporta `0` y `W(V') ≤ 9` por (1). Si `1` integra el bloque `[1, b − 1]` de `m_C = 4` llegadas: como `1 ∉ Z`, ningún agujero está en `l = 1`, luego `h_C ≤ m_C − 1 = 3` y el bloque tiene a lo sumo `4 + 3 − 1 = 6` términos (`b − 1 ≤ 6`). En `l = 1` ya vale `f(1) = 1` y `a(1) ≤ 3` (pues a lo sumo `2` de `V'` caen en `1` si `1 ∈ V_1` solo una vez, o en todo caso `a(1) ≤ 3`), luego `Q(1) ≤ 3 − 1 = 2`; en `l = 2` vale `f(2) = 1`, `Q(2) ≤ 4 − 1 = 3`; en `l = 3, 4` vale `f ≥ 2`, `Q ≤ 2`; en `l = 5, 6` vale `f ≥ 3`, `Q ≤ 1`. Suma `≤ 2 + 3 + 2 + 2 + 1 + 1 = 11`. ∎

### 1.2 Lema F-Gen: telescopia general para `p ≥ 2` niveles

**Lema F-Gen.** Supongamos que tras la ronda 1 del Algoritmo `D` (con `r_k` filas `k` libres restantes) quedan `p ≥ 2` niveles activos, y que las rondas `t = 2, …, M` tienen `q^{(t)} ≥ 1` hasta entrar en la Fase II (`p = 1`) con mayor fila libre `x_1'`. Sean `T_3` y `T_2` la cantidad de rondas en `{2, …, M − 1}` con `q^{(t)} = 3` y `q^{(t)} = 2`, respectivamente. Entonces:
1. Vale la identidad exacta
   $$W_{\mathrm{reg}} + x_1' = f_0^{(2)} - \sum_{t=2}^{M-1} \big(f_1^{(t)} - f_0^{(t+1)}\big) - \big(f_1^{(M)} - x_1'\big) \le f_0^{(2)} \le k.$$
2. Si `r_k ≤ 2`, entonces `f_1^{(t)} − f_0^{(t+1)} ≥ q^{(t)}` para toda ronda `t ∈ {2, …, M − 1}` y `f_1^{(M)} − x_1' ≥ q^{(M)}`. En particular,
   $$W_{\mathrm{reg}} + x_1' \le k - 3 T_3 - 2 T_2 - q^{(M)}.$$

*Prueba.*
1. En toda ronda `t` con `q = q^{(t)} ≥ 1`, la parte regular retira `f_0^{(t)}, …, f_q^{(t)}` y descuenta `2 f_1^{(t)} + Σ_{i=2}^q f_i^{(t)}` del potencial de área `2 μ_1 + Σ_{i=2}^p μ_i`, de modo que el desperdicio regular es exactamente `f_0^{(t)} − f_1^{(t)}`, independientemente de `p` y de `q`. Reagrupando `Σ_{t=2}^{M} (f_0^{(t)} − f_1^{(t)}) + x_1'` se obtiene la identidad.
2. Si `r_k ≤ 2`, entonces en la ronda `2` vale `f_2^{(2)} ≤ k − 1`, de modo que todas las filas a partir de `f_2^{(2)}` son filas de escalera (de largos estrictamente decrecientes). Como la ronda `2` retira al menos `f_0^{(2)}, f_1^{(2)}`, a partir de la ronda `3` no queda ninguna fila `k` y todas las filas libres son de escalera. Así, en toda ronda `t ≥ 2` con `q = q^{(t)} ≥ 1`:
   - `f_1^{(t)} ≥ f_2^{(t)} + 1 ≥ … ≥ f_q^{(t)} + (q − 1) ≥ f_{q+1}^{(t)} + q` (incluso en `t = 2` con `r_k = 2`, pues `f_1^{(2)} = k > k − 1 ≥ f_2^{(2)} > … > f_{q+1}^{(2)}`), y como `f_0^{(t+1)} ≤ f_{q+1}^{(t)}` (y `x_1' ≤ f_{q^{(M)}+1}^{(M)}`), resulta `f_1^{(t)} − f_0^{(t+1)} ≥ q^{(t)}` y `f_1^{(M)} − x_1' ≥ q^{(M)}`. ∎

---

## 2. Cierre de los cuatro casos pendientes con rectas `≤ 7`

Sea `N` una matroide simple de rango 3 cuyas rectas tienen a lo sumo 7 puntos (`J ≤ 5`, `g_3 ≤ g_2 ≤ g_1 ≤ 6`). Si `g_3 ≤ 4`, cierra el `Teorema W-U4` (`R9`). Si `g_3 = 5` y `J ≤ 4`, cierra el `Corolario W-U1c` (`R9`). Quedan exactamente cuatro casos, que probamos a continuación (en todos vale `z_c − z_{c+1} = t_{c+1} ≥ 2` para todo `1 ≤ c ≤ h − 1`, `z_h = t_{h+1} ≥ 2`, `1 ∉ Z` y `k − 1 ∉ Z`, de modo que no existen agujeros consecutivos y aplica el `Lema C-Sep+`).

Notación auxiliar común: en cualquier ronda `t ≥ 2` de la Fase I, cada intervalo abierto `(f_i^{(t)}, f_{i-1}^{(t)})` carece de filas libres, luego toda pareja de agujeros consecutivos allí dentro está separada por al menos una fila usada por salidas anteriores (`u_{tot}` en total). Por tanto, para toda familia de `s − 1` rondas `2, …, s`:
$$\sum_{t=2}^{s} \big(f_{i-1}^{(t)} - f_i^{(t)}\big) \le (s - 1) + u_{\mathrm{tot}} + \min\big(h,\, (s - 1) + u_{\mathrm{tot}}\big). \tag{B-int}$$

### 2.1 Teorema HA3-5b: `g_1 = g_2 = g_3 = 5`, `J = 5` (sin `(HM)`, `|F_max| = 7`)

**Teorema HA3-5b.** Si `g_1 = g_2 = g_3 = 5` y `J = 5`, el Teorema H vale para `(N, p)` y todo peso `a_p ≥ 1`, sin computadora.

*Prueba.* Aquí `h = 4`, `K' = J + 2 = 7 > g_1 = 5`, y `F_max` (`|F_max| = 7`) toca al menos `6` rayos distintos fuera de `L_0`, luego `d − 1 ≥ 6`, `k ≥ 5 + 5 + 4·1 = 14`, y **`z_1 = k − (d − 1) ≤ k − 6`** (no hay agujeros en `{k − 5, …, k − 1}`).
Si se cumple `(WU)` (`R8` §2) en `i = 1, 2, 3`, cierra el `Teorema W-U`. Si `(WU)` falla:
- *En `i = 1`*: el `Lema W-U-SinHM(2)` (`R9`) da `ν_1 < k`, cierra el `Corolario P2a` (`R2`).
- *En `i = 2`*: el `Lema W-U-SinHM(2)` da `ν_2 < k`. Exactamente el mismo cómputo del `Teorema W-U4` (`R9` §2.2, paso 4) con `g_1 = 5, h = 4, J = 5, t_4 ≥ 2` da
  $$2e - 2(J - 1)h - 2k \ge 4\Delta + 5(3 t_4 - 5) + (17 - 6 t_4) = 4\Delta + 9 t_4 - 8 \ge 10 > 0,$$
  luego `e > W_1 + k` y cierra el `Lema T1F` (`R4`) junto con `F(3)` (`R1`).
- *En `i = 3` (con `ν_2 ≥ k`)*: por el `Lema W-U-SinHM(2)`, `ν_3^{rest} ≤ 4 t_5 − 6`. Como `k ≥ 5 t_5 + (d − 1 − t_5) ≥ 4 t_5 + 6`, resulta `ν_3^{rest} ≤ k − 12` y `ν_3 = ν_3^{rest} + 3 ≤ k − 9 < k`.
  Por el `Lema G_F` (`R9` §1.1) con `s = 3` y `m − J − 2 = k − 2`:
  $$3(e - 1) \ge 6(k - 2) - \nu_3^{\mathrm{rest}} \ge 5k \implies e \ge \max\big(25,\; \lceil (5k + 3)/3 \rceil\big) \ge k + 11 \quad (\forall\, k \ge 14).$$
  En el Algoritmo `D` (`g_1 = 5`, `f_0 = … = f_4 = k > ν_3`, `q_1 = 2`):
  1. *Ronda 1.* Retira `3` filas `k` y deja `r_k = 2 − (3 − u) ≤ 2` filas `k` (`u ∈ {1, 2, 3}` salidas de `V_1 = {ν_3, ν_4, ν_5}` en escalera). Como `|V_1| = 3` distintos, `W_1 ≤ 6` (`Lema C-Sep+(1)`).
  2. *Filas de la ronda 2.* Como `z_1 ≤ k − 6`, no hay agujeros en `{k − 5, …, k − 1}`. Para `r_k = 2` (`u = 3`) quedan `≥ 2` libres en `{k − 5, …, k − 1}`, dando `f_2^{(2)} ≥ k − 4` y `f_1^{(2)} − f_2^{(2)} ≤ 4` (e igual para `r_k ∈ {0, 1}`).
  3. *Cantidad de filas `N ≥ 3`.* En toda ronda `t ≥ 2` con `p = 2`, `Σ_{j=2}^N y_j ≥ (2·2 + 1) + (e − k − W_1) ≥ 5 + (11 − 6) = 10`. Si `N ≤ 2`, en `[1, y_2 − 1]` hay `0` filas libres y `≤ 3` usadas por `V_1`, luego `≤ 3` no-agujeros y a lo sumo `3` agujeros no consecutivos (`1 ∉ Z`), dando `y_2 ≤ 7 < 10`, absurdo.
  4. *Descenso estricto y `q = 0`.* Vale `μ_2^{(1)} = ν_2 − k = d_3 + ν_3 − k ≤ d_3 − 9 ≤ d_2 − 9`, luego `d_2 ≥ 9 + μ_2^{(1)}`. Por `(B-int)` con `h = 4, u ≤ 3`, `Σ_{t=2}^{T+2} (f_1^{(t)} − f_2^{(t)}) ≤ T + 8`. Para `T = 0`, `f_1^{(2)} − f_2^{(2)} ≤ 4 < 9 ≤ d_2`. Para `T ≥ 1`, `d_2 ≥ 9 + Σ_{t=2}^{T+1} f_2^{(t)} ≥ 9 + T + 3T(T − 1)/2 ≥ T + 9 > T + 8`.
  5. *Fase II.* Si queda nivel 1 tras salida `q = 1` con `v_{ex2}`: si `n_7 = 1`, entonces `ν_5 = 1 ∉ Z` y `Lema C-Sep+(6)` da `W(V_1 ∪ {v_{ex2}}) ≤ 11` (de hecho `1` no tiene repetidos en `V_1` y el resto son `≤ 3` con a lo sumo un repetido, dando `≤ 10`, o incluso `11` ya alcanza!). Si `n_7 ≥ 2`, entonces `ν_4 − ν_5 = n_7 + n_6 ≥ 2` y `ν_3 − ν_4 = n_7 + n_6 + n_5 ≥ 2`, luego `Lema C-Sep+(3)` da `W(V_1 ∪ {v_{ex2}}) ≤ 10`. En ambos casos `W_1 + W_{ex2} ≤ 11`, y por `Lema F-Gen(2)` (`r_k ≤ 2`) vale `W_{reg} + x_1' ≤ k − 1`:
     $$W' + x_1' \le 11 + (k - 1) = k + 10 < k + 11 \le e.$$
  El `Lema F(3)` (`R1`) cierra. ∎

### 2.2 Teorema HA3-6a: `(HM)` con `g_1 = 6, g_2 ∈ {5, 6}, g_3 ∈ {5, 6}, J ≤ 5` y `ν_3 < k ≤ ν_2`

**Teorema HA3-6a.** Si `g_1 = 6`, `g_2 ∈ {5, 6}`, `g_3 ∈ {5, 6}`, `J ≤ 5` y `ν_3 < k ≤ ν_2`, entonces el Algoritmo `D` termina con cadenas válidas `(C1)+(C2)` y vale el Teorema H sin computadora.

*Prueba.* Vale `(HM)` (`g_1 = 6 ≥ J + 1`), `h = g_2 − 1 ∈ {4, 5}`, `z_c − z_{c+1} = t_{c+1} ≥ 2` para `1 ≤ c ≤ h − 1` y `z_h ≥ 2` (si `g_2 = 6, g_3 = 5` vale `t_5 ≥ 2` y `z_5 = 1` — notemos que si `g_2 = 6, g_3 = 5`, `z_5 = t_6 = 1`, pero `z_4 − z_5 = t_5 ≥ 2`, luego `z_4 ≥ 3` y siguen sin existir agujeros consecutivos! Solo `1 ∈ Z` es posible; en ese caso nunca usamos el inciso (6) de `C-Sep+`, solo los incisos (1) y (2), que no requieren `1 ∉ Z`!).
Por el `Lema G` (`R1` §2) con `s = 3` (`ν_3 ≤ k − 1`):
- si `g_2 = 5`: `e ≥ máx(30, ⌈(5k + 1)/3⌉) ≥ k + 13` (mínimo en `k = 17`, donde `30 = 17 + 13`);
- si `g_2 = 6`: `e ≥ máx(36, ⌈(5k + 1)/3⌉) ≥ k + 15` (mínimo en `k = 21`, donde `36 = 21 + 15`).

1. *Ronda 1 (`q_1 = 2`).* Retira `3` filas `k`, deja `r_k = 3 − (m − u) ≤ 3` filas `k` (`m = J − 2 ≤ 3`, `u ≤ m`) y `V_1` con `≤ 3` valores distintos (`W_1 ≤ 6` por `Lema C-Sep+(1)`).
2. *Filas de la ronda 2.* Comprobamos `f_1^{(2)} − f_2^{(2)} ≤ 3` y `f_2^{(2)} ≥ k − 4`:
   - si `r_k = 3`: `f_0 = f_1 = f_2 = k`, luego `f_1 − f_2 = 0`;
   - si `r_k = 2`: `u = m − 1`. Si `J = 5` (`m = 3`), `F_max` da `d − 1 ≥ 6` y `z_1 ≤ k − 6` (`0` agujeros en `{k − 5, …, k − 1}`), con `u = 2`, luego `f_2^{(2)} ≥ k − 3` y `f_1 − f_2 ≤ 3`. Si `J ≤ 4` (`m ≤ 2`), `u ≤ 1` y `k − 1 ∉ Z`, luego en `{k − 3, k − 2, k − 1}` hay `≤ 1` agujero (`k − 2`) y `≤ 1` usado, dando `f_2^{(2)} ≥ k − 3` y `f_1 − f_2 ≤ 3`;
   - si `r_k ≤ 1`: `u ≤ 1` si `J = 5` (`z_1 ≤ k − 6`, luego `f_1 − f_2 ≤ 2`, `f_2^{(2)} ≥ k − 4`), y `u = 0` si `J ≤ 4` (no hay agujeros consecutivos, luego `f_1 − f_2 ≤ 2`, `f_2^{(2)} ≥ k − 4`).
3. *Cantidad de filas `N ≥ 3`.* En toda ronda `t ≥ 2` con `p = 2`, `Σ_{j=2}^N y_j ≥ 5 + (e − k − W_1) ≥ 5 + (13 − 6) = 12`. Si `N ≤ 2`, en `[1, y_2 − 1]` hay `≤ 3` no-agujeros (las `≤ 3` usadas por `V_1`), luego a lo sumo `4` agujeros no consecutivos (incluso si `1 ∈ Z`), dando `y_2 ≤ 8 < 12`, absurdo.
4. *Descenso estricto y `q = 0`.* Toda recta tiene `≤ 7` puntos, luego `ν_2 ≤ 4 d_2` y `d_2 ≥ ⌈k / 4⌉ ≥ 3` (pues `k ≥ 10`). Además `d_2 ≥ d_3 ≥ 1 + μ_2^{(1)}`.
   - `T = 0`: `f_1^{(2)} − f_2^{(2)} ≤ 3 < 4 ≤ d_2 + 1`.
   - `T ≥ 1`: si `g_2 = 5` (`h = 4`), `k = 10, 11` dan `μ_2^{(1)} ≤ C(k − 5, 2) − k < k − 4` (`T = 0`), luego `k ≥ 12`, `f_2^{(2)} ≥ k − 4 ≥ 8` y `Σ_{t=2}^{T+2} (f_1 − f_2) ≤ T + 8`. Para `T = 1`, `d_2 ≥ 1 + 8 = 9` (`d_2 − 1 = 8 ≥ 3`, `d_2 + 1 = 10 > 9`); para `T = 2`, `d_2 ≥ 1 + 8 + 1 = 10` (`Σ_{t=2}^3 ≤ 9 = d_2 − 1`, `Σ_{t=2}^4 ≤ 10 < 11 = d_2 + 1`); para `T ≥ 3`, `d_2 ≥ 1 + T + 3T(T − 1)/2 ≥ T + 10 > T + 8`.
   - Si `g_2 = 6` (`h = 5`), `k ≤ 13` da `μ_2^{(1)} ≤ C(k − 6, 2) − k < k − 4` (`T = 0`), luego `k ≥ 14`, `f_2^{(2)} ≥ k − 4 ≥ 10` y `Σ_{t=2}^{T+2} (f_1 − f_2) ≤ T + 9`. Para `T = 1`, `d_2 ≥ 1 + 10 = 11` (`d_2 + 1 = 12 > 10`); para `T = 2`, `d_2 ≥ 1 + 10 + 1 = 12` (`Σ_{t=2}^3 ≤ 10 < 11 = d_2 − 1`, `Σ_{t=2}^4 ≤ 11 < 13 = d_2 + 1`); para `T ≥ 3`, `d_2 ≥ T + 10 > T + 9`.
5. *Fase II.* El multiconjunto `V_1 ∪ {v_{ex2}}` tiene `|V| ≤ 4` con a lo sumo un repetido (`V_1` son distintos), luego el `Lema C-Sep+(2)` da `W_1 + W_{ex2} ≤ 13`. Por `Lema F-Gen(1)` vale `W_{reg} + x_1' ≤ k`. Sumando:
   $$W' + x_1' \le 13 + k \le e,$$
   y el `Lema F(3)` concluye. ∎

### 2.3 Teorema HA3-6b: `(HM)` con `g_1 = g_2 = g_3 = 6, J ≤ 5` y `ν_4 < k ≤ ν_3` (`p = 3` niveles)

**Teorema HA3-6b.** Si `g_1 = g_2 = g_3 = 6`, `J ≤ 5` y `ν_4 < k ≤ ν_3`, entonces el Algoritmo `D` termina con cadenas válidas `(C1)+(C2)` y vale el Teorema H sin computadora.

*Prueba.* Valen `(HM)`, `h = 5`, `z_c − z_{c+1} = t_{c+1} ≥ 2` (`1 ≤ c ≤ 4`), `z_5 = t_6 ≥ 2` (luego `1 ∉ Z` y no hay agujeros consecutivos), y `|V_1| = J − 3 ≤ 2` distintos (`W_1 ≤ 3`). Además, para toda recta externa `F` (`|F| ≤ 7`), `c_F = |F ∖ (L_0 ∪ B_1)| ≥ |F| − 2` cumple `(|F| − 4)^+ ≤ (1/3) C(c_F, 2)`, luego
$$k \le \nu_3 \le \frac{1}{3} \binom{k - 6}{2} \implies k^2 - 19k + 42 \ge 0 \implies k \ge 17.$$
Por el `Lema G` (`R1` §2): `e ≥ 36` y `s · e ≥ 6k − ν_s` para `s ∈ {2, 3, 4}`. En particular `4e ≥ 5k + 1`, luego **`e ≥ máx(36, ⌈(5k + 1)/4⌉) ≥ k + 8`** (para todo `k ≥ 1`).

1. *Ronda 1 (`q_1 = 3`) y filas de la ronda 2.* Retira `4` filas `k`, deja `r_k = 2 − (m − u) ≤ 2` filas `k` (`m = |V_1| ≤ 2`, `u ≤ m`). Si `m = 2` (`J = 5`), `F_max` fuerza `d − 1 ≥ 6` y `z_1 ≤ k − 6` (`0` agujeros en `{k − 5, …, k − 1}`). Como en §2.2, una inspección directa sobre `(m, u)` con `k − 1 ∉ Z` y agujeros no consecutivos da:
   - `f_1^{(2)} − f_2^{(2)} ≤ 3`, `f_2^{(2)} − f_3^{(2)} ≤ 4`, `f_2^{(2)} ≥ k − 4` (y `≥ k − 3` si `m = 2`), `f_3^{(2)} ≥ k − 5`.
2. *Cantidad de filas (`N ≥ 4` en `p = 3`, `N ≥ 3` en `p = 2`).*
   - Durante `p = 3`: `Σ_{j=2}^N y_j ≥ (2·3 + 2 + 1) + (e − k − W_1) ≥ 9 + (8 − 3) = 14`. Si `N ≤ 3`, en `[1, y_2 − 1]` hay `≤ 1` libre (`y_3`) y `≤ 2` usadas (`V_1`), es decir `≤ 3` no-agujeros y (por `1 ∉ Z`) `≤ 3` agujeros no consecutivos, dando `y_2 ≤ 7`; análogamente en `[1, y_3 − 1]` hay `≤ 2` no-agujeros y `≤ 2` agujeros, dando `y_3 ≤ 5`. Así `y_2 + y_3 ≤ 12 < 14`, absurdo.
   - Durante `p = 2` (tras salida o recorte del nivel 3):
     - si el nivel 3 se anuló por recorte exacto en la ronda 1 (`μ_3^{(1)} = 0`), no hay `v_{ex3}`, `W_1 ≤ 3` y `Σ_{j=2}^N y_j ≥ 5 + (8 − 3) = 10`;
     - si salió en una ronda `t_* ≥ 2` (`|V_1 ∪ {v_{ex3}}| ≤ 3 ⇒ W_{ex} ≤ 9` por `Lema C-Sep+(1)`):
       - con `T_3 = 0`: `ν_3 < k + f_3^{(2)} < 2k ⇒ 3e ≥ 4k + 1 ⇒ e ≥ máx(36, ⌈(4k + 1)/3⌉) ≥ k + 10`, y `Lema F-Gen(2)` ya descontó `≥ 2` (`W_{reg}(t) ≤ k − 2 − y_1`), luego `Σ_{j=2}^N y_j ≥ 5 + (10 + 2 − 9) = 8`;
       - con `T_3 ≥ 1`: `Lema F-Gen(2)` ya descontó `≥ 3 + 2 = 5` (`W_{reg}(t) ≤ k − 5 − y_1`), luego `Σ_{j=2}^N y_j ≥ 5 + (8 + 5 − 9) = 9`.
     Si `N ≤ 2`, en `[1, y_2 − 1]` hay `≤ 3` no-agujeros y (`1 ∉ Z`) `≤ 3` agujeros, dando `y_2 ≤ 7 < 8`, absurdo.
3. *Descenso estricto y salidas `q = 0`.*
   - *Nivel 2 frente a nivel 3 (`d_3 = ν_2 − ν_3` durante `p = 3`, `T_3` rondas regulares).* Vale `d_3 ≥ ⌈ν_3 / 3⌉ ≥ ⌈17 / 3⌉ = 6` y `d_3 ≥ 1 + μ_3^{(1)}`. Por `(B-int)` con `h = 5, u ≤ 2`, `Σ_{t=2}^{T_3+2} (f_2^{(t)} − f_3^{(t)}) ≤ T_3 + 8`.
     - `T_3 = 0`: `f_2^{(2)} − f_3^{(2)} ≤ 4 ≤ d_3 − 2`.
     - `T_3 = 1`: `d_3 ≥ 1 + f_3^{(2)} ≥ k − 4 ≥ 13`, luego `Σ_{t=2}^3 ≤ 9 ≤ d_3 − 4`.
     - `T_3 = 2`: `d_3 ≥ 1 + (k − 5) + 1 ≥ 14`, luego `Σ_{t=2}^4 ≤ 10 ≤ d_3 − 4`.
     - `T_3 ≥ 3`: `d_3 ≥ 1 + T_3 + 2 T_3(T_3 − 1) ≥ T_3 + 13`, luego `Σ_{t=2}^{T_3+2} ≤ T_3 + 8 ≤ d_3 − 5`.
     En particular, en toda ronda `p = 3` vale `Σ ≤ d_3 − 2`, que garantiza tanto `μ_2 > μ_3` tras cada ronda regular como `μ_2 ≤ f_2 ⇒ μ_3 < f_3` en cualquier salida `q ∈ {0, 1}`.
   - *Nivel 1 frente a nivel 2 (`d_2 = ν_1 − ν_2` en `S = T_3 + T_2` rondas `q ∈ {2, 3}` antes de `M = S + 2`).*
     Observemos la identidad elemental (para rectas `≤ 7`):
     $$2 d_2 \ge 2 d_3 = 2(n_7 + n_6 + n_5 + n_4) \ge (4 n_7 + 3 n_6 + 2 n_5 + n_4) - (2 n_7 + n_6) = \nu_2 - \nu_4 \ge \nu_2 - (k - 1) = \mu_2^{(1)} + 1,$$
     luego **`d_2 ≥ ⌈(μ_2^{(1)} + 1) / 2⌉`**, además de `d_2 ≥ d_3 ≥ 6` (y `d_2 ≥ ⌈ν_2 / 3⌉` si `J ≤ 4`).
     En `S = 0`: `f_1^{(2)} − f_2^{(2)} ≤ 3 < 7 ≤ d_2 + 1`.
     Si `J ≤ 4` (`u_{tot} ≤ 2`): `Σ_{t=2}^{s} (f_1 − f_2) ≤ s + 6` para `s ≥ 4` (y `≤ 8` para `s = 3`). Como `f_2^{(2)} ≥ k − 4 ≥ 13` y cada ronda regular `t ≥ 3` retira `≥ 3` filas de escalera (`f_2^{(t)} ≥ 3(S + 1 − t) + 1`), vale `ν_2 ≥ 17 + 13 + (S − 1) + 3(S − 1)(S − 2)/2`, dando `d_2 ≥ ⌈ν_2 / 3⌉ ≥ 10` (`S = 1`), `11` (`S = 2`), `12` (`S = 3`), `≥ S + 10` (`S ≥ 4`): en todo `S ≥ 1` se cumplen `Σ_{t=2}^{S+1} ≤ d_2 − 1` y `Σ_{t=2}^{S+2} ≤ d_2 + 1`.
     Si `J = 5` (`m = 2`, `u_{tot} ≤ 3`, `z_1 ≤ k − 6`): en la ronda `2`, las `2` filas `f_0^{(2)}, f_1^{(2)}` consumen las `u` filas `k` y `2 − u` no-agujeros de `[1, k − 1]`, que sumados a las `u` usadas por `V_1` dan `(2 − u) + u = 2` no-agujeros en `(f_2^{(2)}, k − 1]` (`0` agujeros por `z_1 ≤ k − 6`), luego **`f_2^{(2)} ≥ k − 3 ≥ 14`**. Análogamente, en la ronda `3` (`q^{(2)} ∈ {2, 3}`), las filas `f_0^{(2)}, …, f_{q^{(2)}}^{(2)}, f_0^{(3)}, f_1^{(3)}` más las `u + [q^{(2)} = 2]` usadas por `V_1` y una eventual `v_{ex3}` aportan exactamente `(q^{(2)} + 3 − u) + (u + [q^{(2)} = 2]) = 6` no-agujeros en `(f_2^{(3)}, k − 1]`. Como `{k − 5, …, k − 1}` aporta ya `5` no-agujeros, en `(f_2^{(3)}, k − 6]` cabe a lo sumo `1` no-agujero y por ende a lo sumo `2` agujeros no consecutivos, dando `k − 1 − f_2^{(3)} ≤ 6 + 2 = 8` y **`f_2^{(3)} ≥ k − 9 ≥ 8`**.
     - `S = 1`: `d_2 ≥ ⌈(14 + 1)/2⌉ = 8`. En `t = 2`, `f_1^{(2)} − f_2^{(2)} ≤ 3 ≤ 7 = d_2 − 1`. Para `q = 0` en `t = 3`: como `z_1 ≤ k − 6` y `f_2^{(2)} ≥ k − 3`, `(f_2^{(2)}, f_1^{(2)})` contiene `0` agujeros y `u_2` usadas (`f_1^{(2)} − f_2^{(2)} = 1 + u_2`), y `(f_2^{(3)}, f_1^{(3)})` contiene `u_3` usadas (`u_2 + u_3 ≤ 3`) y `≤ 1 + u_3` agujeros no consecutivos, dando `Σ_{t=2}^3 (f_1 − f_2) ≤ (1 + u_2) + (2 + 2 u_3) ≤ 9 = d_2 + 1`.
     - `S = 2`: `μ_2^{(1)} ≥ 14 + 8 = 22 ⇒ d_2 ≥ ⌈23 / 2⌉ = 12`, frente a `Σ_{t=2}^3 ≤ 9 ≤ 11 = d_2 − 1` y `Σ_{t=2}^4 ≤ 11 < 13 = d_2 + 1`.
     - `S = 3`: si el nivel 2 se anula por recorte exacto en `t = 4` (`f_2^{(4)} ≥ 1`), basta `μ_2^{(1)} ≥ 14 + 8 + 1 = 23 ⇒ d_2 ≥ 12`, dando `Σ_{t=2}^4 ≤ 11 = d_2 − 1`. Si sobrevive a `t = 5` (`μ_2^{(4)} ≥ 1`), por el paso 2 quedan `≥ 3` filas libres `< f_2^{(4)}`, luego `f_2^{(4)} ≥ 4` y `μ_2^{(1)} ≥ 14 + 8 + 4 + 1 = 27 ⇒ d_2 ≥ 14`, frente a `Σ_{t=2}^5 ≤ 12 < 15 = d_2 + 1`.
     - `S ≥ 4`: usando `f_2^{(2)} ≥ 14` y `f_2^{(t)} ≥ 3(S + 1 − t) + 1` para `t = 3, …, S + 1`, vale `μ_2^{(1)} ≥ 14 + (S − 1) + 3(S − 1)(S − 2)/2`, luego `d_2 ≥ 14` (`S = 4`) y `d_2 ≥ S + 14` (`S ≥ 5`), cumpliendo siempre `Σ_{t=2}^{S+1} ≤ S + 8 ≤ d_2 − 1` y `Σ_{t=2}^{S+2} ≤ S + 9 < d_2 + 1`.
4. *Fase II (`W' + x_1' ≤ e`).* Como `f_3^{(t_*)}` está libre al salir `v_{ex3}` (y ninguna ronda regular `≤ t_*` retira filas `≤ f_3^{(t_*)}`), y `f_2^{(M)}` está libre al salir `v_{ex2}` (y toda ronda regular `≤ M` solo retira filas `≥ f_1^{(M)} > f_2^{(M)}`), las tres tandas `V_1`, `v_{ex3}`, `v_{ex2}` ocupan exactamente las mismas filas que en `[1, k − 1] ∖ Z` sin retiros regulares; por `Lema C(1)` (`R1`), `W_{ex} = W(V)` con `V = V_1 ∪ {v_{ex3}, v_{ex2}}` (`|V| ≤ 4`). Por `Lema C-Sep+`:
   - si `n_7 = 0` (`|V_1| ≤ 1`): `W(V) ≤ 9` (inciso 1);
   - si `n_7 = 1` (`ν_5 = 1 ∉ Z`): `W(V) ≤ 11` (inciso 6);
   - si `n_7 ≥ 2` (`ν_4 − ν_5 ≥ 2`): `W(V) ≤ 14` (inciso 5), y `≤ 13` si `v_{ex2} ≠ v_{ex3}`.
   En todo caso `W(V) ≤ 14` (y `≤ 9` si ocurre algún recorte exacto en el nivel 2 o 3). Comprobamos todas las ramas de salida hacia la Fase II (`Lema F-Gen(2)` con `r_k ≤ 2`):
   - *Recorte exacto (al menos un nivel sale sin resto)*: `W(V) ≤ 9` y `W_{reg} + x_1' ≤ k − 1` (incluso si `μ_3^{(1)} = 0` y `q^{(2)} = 1`), luego `W' + x_1' ≤ 9 + (k − 1) = k + 8 ≤ e`.
   - *`T_3 = 0` y `q^{(2)} = 1` (niveles 2 y 3 salen juntos en ronda 2)*: `ν_2 < k + f_2^{(2)} < 2k ⇒ 2e ≥ 4k + 1 ⇒ e ≥ 2k + 1 ≥ k + 18`. Como `W(V) ≤ 13` y `W_{reg} + x_1' ≤ k − 1`, vale `W' + x_1' ≤ k + 12 < e`.
   - *`T_3 = 0`, `q^{(2)} = 2` y `T_2 = 1` (`q^{(3)} = 1`, salida en ronda 3)*: `ν_2 < k + f_2^{(2)} + f_2^{(3)} < 3k ⇒ 2e ≥ 3k + 1 ⇒ e ≥ máx(36, ⌈(3k + 1)/2⌉) ≥ k + 12`. Por `Lema F-Gen(2)`, `W_{reg} + x_1' ≤ k − 2 − 1 = k − 3`, luego `W' + x_1' ≤ 14 + (k − 3) = k + 11 < k + 12 ≤ e`.
   - *`T_3 = 0` y `T_2 ≥ 2`*: `ν_3 < 2k ⇒ 3e ≥ 4k + 1 ⇒ e ≥ máx(36, ⌈(4k + 1)/3⌉) ≥ k + 10`. Por `Lema F-Gen(2)`, `W_{reg} + x_1' ≤ k − 2·2 − 1 = k − 5`, luego `W' + x_1' ≤ 14 + (k − 5) = k + 9 < k + 10 ≤ e`.
   - *`T_3 = 1` y `q^{(3)} = 1` (niveles 2 y 3 salen juntos en ronda 3)*: `ν_2 < 3k ⇒ e ≥ k + 12`. `W_{reg} + x_1' ≤ k − 3 − 1 = k − 4`, luego `W' + x_1' ≤ 13 + (k − 4) = k + 9 < k + 12 ≤ e`.
   - *`T_3 ≥ 2` y `q^{(T_3+2)} = 1`*: `W_{reg} + x_1' ≤ k − 6 − 1 = k − 7`, luego `W' + x_1' ≤ 13 + (k − 7) = k + 6 < k + 8 ≤ e`.
   - *`T_3 ≥ 1` y `T_2 ≥ 1` (`q^{(M)} = 1`)*: `W_{reg} + x_1' ≤ k − 3 − 2 − 1 = k − 6`, luego `W' + x_1' ≤ 14 + (k − 6) = k + 8 ≤ e`.

En todas las ramas vale `W' + x_1' ≤ e`, y el `Lema F(3)` (`R1`) cierra. ∎

### 2.4 Corolario W-U1d: cierre sin computadora de todas las matroides con rectas `≤ 7`

**Corolario W-U1d (rectas de tamaño a lo sumo 7).** Sea `N` una matroide simple de rango 3 cuyas rectas tienen a lo sumo 7 puntos (`|L| ≤ 7` para toda recta `L`). Entonces el Teorema H vale para todo `p ∈ N` y todo peso `a_p ≥ 1`, **sin computadora**.

*Prueba.* Vale `J ≤ 5` y `g_3 ≤ g_2 ≤ g_1 ≤ 6`.
- Si `g_3 ≤ 4`: cierra el `Teorema W-U4` (`R9`).
- Si `g_3 = 5` y `g_1 = 5`:
  - si `J ≤ 4`, cierra el `Corolario W-U1c` (`R9`);
  - si `J = 5`, cierra el `Teorema HA3-5b`.
- Si `g_3 = 5` y `g_1 = 6` (`(HM)` vale):
  - si `ν_2 < k`, cierra el `Teorema HA` (`R1`);
  - si `ν_3 ≥ k`, los niveles `i = 1, 2, 3` cumplen `(WU)(2)` y para `i = 4` (si `g_2 = 6`) vale `t_6 = 1`, luego `(WU)(1)` pide `ν_4 ≥ 0`, trivial: cierra el `Teorema W-U` (`R8`);
  - si `ν_3 < k ≤ ν_2`, cierra el `Teorema HA3-6a`.
- Si `g_3 = 6` (`g_1 = g_2 = g_3 = 6`, `(HM)` vale):
  - si `ν_2 < k`, cierra el `Teorema HA`;
  - si `ν_4 ≥ k`, los cuatro niveles `i = 1, 2, 3, 4` cumplen `(WU)(2)`: cierra el `Teorema W-U`;
  - si `ν_3 < k ≤ ν_2`, cierra el `Teorema HA3-6a`;
  - si `ν_4 < k ≤ ν_3`, cierra el `Teorema HA3-6b`. ∎

En particular, las `2^{49} = 562.949.953.421.312` restricciones de `AG(2,7)` (con y sin `(HM)`), todo plano afín de orden `≤ 7` y todo sistema de Steiner `S(2, 7, v)` quedan probados sin computadora.

---

## 3. Teorema W-U-DG: planos proyectivos `Π_q` con a lo sumo `2q − 1` puntos faltantes

**Teorema W-U-DG.** Sea `Π` un plano proyectivo de orden `q ≥ 2` (desarguesiano o no), sea `S ⊆ Π` no colineal con `m = |Π ∖ S| ≤ 2q − 1`, y sea `p ∈ S`. Entonces el Teorema H vale para `(S, p)` y todo peso `a_p ≥ 1`, **sin computadora**.

*Prueba.* Para `q ≤ 6`, toda recta tiene `≤ q + 1 ≤ 7` puntos y aplica el `Corolario W-U1d`. Sea `q ≥ 7`.
1. Vale `|S ∖ p| = q² + q − m ≥ q² − q + 1 > q + 1`, luego `S ∖ p` tiene rango 3.
2. Si `m ≤ q + 3`, aplica el `Corolario W-U2b` (`R9`). Supongamos `q + 4 ≤ m ≤ 2q − 1`.
3. Como `m < 2(q + 1)`, algún rayo de `p` pierde a lo sumo un punto: `g_1 ∈ {q − 1, q}`. Como en `R8` §3, para todo `1 ≤ i ≤ q − 2` vale `ν_i ≥ q²(q − i) − q m`.
   - *Si `g_1 = q − 1`*: vale `K' − g_1 ≤ 2`, `g_2 ≤ q − 1` (`i ≤ q − 3`) y `t_{i+2} ≤ q`. En `i = q − 3`:
     $$\nu_{q-3} - (q - 2)(q - 1) - 2 \ge (3q^2 - q(2q - 1)) - (q^2 - 3q + 4) = 4q - 4 > 0.$$
     El margen crece al bajar `i`. El `Teorema W-U` concluye.
   - *Si `g_1 = q`*: sea `r_D = q − t_q` la cantidad de rayos de `p` fuera de `L_0` que pierden al menos un punto (todo `D = Π ∖ S` vive en esos `r_D` rayos, luego `r_D ≥ 2` pues `m > q`).
     Para `1 ≤ i ≤ q − 3`, `ν_i − (i + 1)(q − 1) − 1 ≥ 4q − 3 > 0`.
     En `i = q − 2`: si `ν_{q-2} ≥ k`, cierra `(WU)(2)`; y si `r_D ≥ q − 2` (`t_q ≤ 2`), vale
     $$\nu_{q-2} - (q - 1)(t_q - 1) - 1 \ge (2q^2 - q(2q - 1)) - (q - 1) - 1 = 0,$$
     luego cierra `(WU)(1)`.
4. *Caso restante: `g_1 = q`, `2 ≤ r_D ≤ q − 3` y `ν_{q-2} < k`.* Verificamos el `Teorema DG` (`R5` §1) sobre `(S, p)` (aquí `r = g_1 = q`):
   - Todo `D` está en `r_D ≤ q − 3` rayos de `p`, luego toda recta externa `F` de `Π` cumple `X_F = |F ∩ D| ≤ r_D ≤ q − 3` y `|F ∩ S| ≥ 4 ≥ 2`. Como `L_0` está completa (`g_1 = q`) y `t_q = q − r_D ≥ 3 ≥ 2`, toda recta externa corta a `L_0`, dando `e = q²`, `k = q² − m`, `h = q − 1`, `2 ≤ J ≤ q − 1` (`(HM)` vale), `ν_1 = q²(q − 1) − q m`, y `q_1 ≤ min(J, q − 3)` (pues `ν_{q-2} < k`). Como `(N1)`, el lado derecho de `(OD-0)` y el lado derecho de `(E3)` son todos crecientes en `J`, basta verificarlos en el extremo `J = q − 1`.
   - *(N1)*: `k = q² − m ≥ q² − 2q + 1 ≥ 2q − 1 = h + (q − 1) + 1` (equivale a `q² − 4q + 2 ≥ 0`, cierto para `q ≥ 4`).
   - *Espaciado de agujeros*: como `t_q = q − r_D ≥ 3`, vale `z_{q-1} = q − r_D` y `z_c − z_{c+1} ≥ q − r_D` para todo `1 ≤ c ≤ q − 2`. Ponemos `Δ := q − r_D − 1 ≥ 2` (cantidad mínima de no-agujeros entre agujeros consecutivos y debajo de `z_{q-1}`). Resultan:
     $$h_0 = h_{\mathrm{low}}(Z, J) \le h_{\mathrm{low}}(Z, q - 1) \le \left\lfloor \frac{q - 2}{\Delta} \right\rfloor \le \frac{q - 1}{2}, \qquad c_0(s) \le 1 + \left\lfloor \frac{s - 1}{\Delta} \right\rfloor \le \left\lceil \frac{s}{2} \right\rceil \quad (1 \le s \le q - 2).$$
     Además `Σ_{s=1}^{q-1-p} ⌈s / 2⌉ ≤ (q − p)² / 4`.
   - *Verificación de `(OD-0)` (`OD` §2.1).* Como `m ≥ q + 4`, vale `ν_1 − 1 − k = (q³ − q² − q m) − 1 − (q² − m) = q³ − 2q² − (q − 1)m − 1 ≤ q³ − 3q² − 3q + 3 < q³ − 3q²`, luego `κ_0 ≤ √(q³ − 3q²)`. Para todo `1 ≤ p ≤ J ≤ q − 1`:
     $$\mathrm{RHS}(p) \le \kappa_0 + \frac{(q - 1)(q - 2)}{2} - \frac{p(p - 1)}{2} - p + (q - 1) + (p - 1)\frac{q - 1}{2} + \frac{(q - p)^2}{4}.$$
     El coeficiente de `p²` es `−1/4 < 0` y el de `p` es `1/2 − 1 + (q − 1)/2 − q/2 = −1 < 0`, luego `RHS(p)` decrece estrictamente con `p ≥ 1` y alcanza su máximo en `p = 1`:
     $$\mathrm{RHS}(1) \le \kappa_0 + \frac{3q^2 - 4q - 3}{4}.$$
     La condición `e = q² > RHS(1)` se sigue de
     $$(q^2 + 4q + 3)^2 - 16(q^3 - 3q^2) = q^2(q - 4)^2 + 54q^2 + 24q + 9 > 0 \qquad (\forall\, q \ge 1).$$
   - *Verificación de `(E3)` (`R5` §1) para `2 ≤ i ≤ q_1 ≤ q − 3`.* Aquí `i < q = r`, luego `[i ≥ r] = 0`. Pongamos `t = q − i ≥ 3`. Cada par de puntos de `D` determina a lo sumo una recta externa, luego `Σ_F C(X_F, 2) ≤ C(m, 2)`.
     - Toda recta externa con `|F ∩ S| ≤ i + 1` cumple `X_F ≥ t`, aportando `≥ C(t, 2)` a la suma; por tanto `d_i ≥ q² − m(m − 1)/(t(t − 1))`.
     - Para `X_F ≥ t + 1 ≥ 4`, vale `X_F − t ≤ X_F − 3 ≤ C(X_F, 2) / 3`, luego `ν_i ≤ q²(q − i) − q m + m(m − 1)/6`.
     - *Si `i = q − 3` (`t = 3`)*: `d_{q-3} ≥ q² − (2q − 1)(2q − 2)/6 = (q² + 3q − 1)/3`, mientras `ν_{q-3} − k ≤ 3q² − q(q + 4) − (q² − 2q + 1) + (2q − 1)(2q − 2)/6 = (5q² − 9q − 2)/3 < 2q²`. De `(q − 2) C(c, 2) + c ≤ 2q²` se obtiene `c*(q − 3) < 1 + 2q / √(q − 2)`. Comparando con `d_{q-3} − (1 + h + J − (q − 3)) ≥ (q² + 3q − 1)/3 − (q + 2) = (q² − 7)/3`: para `q ≥ 7` vale `((q² − 10)/3)² (q − 2) ≥ 39² · 5 / 9 = 845 > 196 = 4q²` (y la razón crece con `q`), luego `c*(q − 3) < (q² − 7)/3`.
     - *Si `2 ≤ i ≤ q − 4` (`t ≥ 4`)*: `d_i ≥ q² − (2q − 1)(2q − 2)/12 = (2q² + 3q − 1)/3`, y `ν_i − k ≤ q³ − 2q² − q(q + 4) − (q² − 2q + 1) + (2q − 1)(2q − 2)/6 < q³ − 3q²`. Como `i + 1 ≥ 3`, de `(3c² − c)/2 = 3 C(c, 2) + c ≤ q³ − 3q²` resulta `c*(i) < √(2q³ / 3)` (pues `(1/2)√(2q³/3) < 3q²`). Comparando con `d_i − (1 + h + J − i) ≥ (2q² + 3q − 1)/3 − (2q − 3) = (2q² − 3q + 8)/3`: para `q ≥ 7` vale `(2q² − 3q + 8)² − 6q³ = 4q⁴ − 18q³ + 41q² − 48q + 64 > 0` (pues `4q − 18 ≥ 10 > 0`).

El `Teorema DG` concluye y completa la prueba. ∎

---

## 4. Controles (`control_resultado10.py`)

El programa independiente `control_resultado10.py` (registro `control_resultado10.log`, `python3 -W error`, `0` advertencias, `0` fallas) verifica:
1. `Lema C-Sep+` y cotas de filas de `HA3-6b`: programación dinámica exacta sobre los 6 incisos (`9, 13, 10, 15, 14/13, 11`, coincidencia al entero) y control exhaustivo en `3.618` estados de `HA3-6b` (`J = 5, k = 17`: `mín f_2^{(2)} = 14 = k − 3`, `máx(f_1 − f_2) = 3`, `mín f_2^{(3)} = 8 = k − 9`, `máx Σ_{t=2}^3 = 7 ≤ 9`).
2. `Lema F-Gen` y `Teoremas HA3-5b, HA3-6a y HA3-6b`: simulación independiente del Algoritmo `D` y verificación de `(C1)+(C2)` sobre `8.026` restricciones reales de `AG(2,7)`, `PG(2,7)` y espacios lineales de frontera (`WU_g1=6: 6.310`, `HA3-5b_WU: 834`, `HA3-6a_g2=5: 194`, `HA3-6a_g2=6: 611`, `HA3-6b_J=4: 14`, `HA3-6b_J=5: 8`, `HA3-5b_i2: 15`, `HA3-5b_i3: 40`) y sobre `100.000` tableros adversarios (`25.000` por régimen) consistentes con el `Lema G` (`s = 1..4`) y `Lema G_F`; `Lema F-Gen` verificado en `46.264` corridas (`margen mín = 0`).
3. `Corolario W-U1d`: `10` ideales de orden 3D puros explícitos verificados directamente (cierre de orden, pureza de grado `a(N) − 3`, serie de Hilbert exacta igual a `h(N(a_p)^*)`) cubriendo `HA3-5b_i3`, `HA3-6a` (`g_2 = 5, 6`), `HA3-6b` y `W-U` (`a_p ∈ {1, 2}`).
4. `Teorema W-U-DG`: verificación exacta de `(OD-0)` y `(E3)` en las `299.531` triplas `(q, m, r_D)` con `7 ≤ q ≤ 100`, `q + 4 ≤ m ≤ 2q − 1`, `2 ≤ r_D ≤ q − 3` (`mín margen OD-0 = 7`, `mín margen E3 = 10`, `mín identidad polinomial = 3.264`), más `1.200` restricciones reales de `PG(2,7)` y `PG(2,11)` con `m = 2q − 1` faltantes (`1.090` por `W-U` y `110` por `DG`, con `mín OD-0 = 10`, `E3 = 29` y `0` fallas en `D` y `(C1)+(C2)`).
