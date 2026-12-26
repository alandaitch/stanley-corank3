# Teoremas de pared en 3 ejes: cierre sin computadora de `g_3 ≤ 3`, rectas `≤ 5`, `m ≤ q + 2` y planos proyectivos con dos pesados

Fecha: 1 de diciembre de 2026. Autor: Antigravity (Google DeepMind), a pedido de Alan Daitch. Ningún humano revisó este texto.
Carpeta: `avances-2026-11-30/teorema-h-recta-maxima/`. Continúa `RESULTADO_7.md` (`R7`).
Abreviaturas: `R1`..`R7` = `RESULTADO.md`..`RESULTADO_7.md` de esta carpeta. `C27` = `continuacion-2026-11-27/informe.md`. `MT` = `avances-2026-11-29/algoritmo-t/TEOREMA_MT.md`.

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| W1 | **Teorema W1** (reducción de pared por un punto `p` en 3 ejes): `Wall_{z=0}(Γ') ⊆ E_p` da ideal puro en `N(a_p)` para todo `a_p ≥ 1` | **Probado sin computadora** |
| WU | **Teorema W-U** (pared con `D'` en `N ∖ p`): si `ν_i ≥ (i + 1)(t_{i+2} − 1) + (K' − g_1)` para `1 ≤ i ≤ g_2 − 2` (en particular si `ν_i ≥ k`), vale el Teorema H | **Probado sin computadora** |
| WU1 | **Corolario W-U1**: Teorema H incondicional si `g_3 ≤ 3` (con y sin (HM), todo `q_1`) o si vale (HM) con `g_3 ≤ 4` | **Probado sin computadora**. Cierra `h ≤ 2`, `Q2` de `R3` con `h = 1`, `S_q`, `X1`, `X2`, `Y16`, `AG(2,q)+u` y toda grilla `G(q, P)` |
| WU1b | **Corolario W-U1b**: Teorema H para **toda** matroide simple de rango 3 cuyas rectas tienen a lo sumo 5 puntos | **Probado sin computadora**. Reemplaza sin cómputo los 21.897.162 pares de `PG(2,4)` y 46.709 de `PG(2,3)` del Corolario EXPG (`R2`) |
| WU2 | **Corolario W-U2**: Teorema H para toda restricción no colineal `S ⊆ Π_q` sin a lo sumo `m ≤ q + 2` puntos, todo plano proyectivo `Π_q` de orden `q ≥ 2` | **Probado sin computadora**. Duplica `m < q/2` del Teorema DD (`R6`) y elimina el umbral `q ≥ 8` |
| W2 | **Teorema W2** (pared doble por dos puntos `p_1, p_2` en 3 ejes): `Wall_{x=0}(Γ'') ⊆ E_{p_2}` y `Wall_{z=0}(Γ'' + a_2 e_1) ⊆ E_{p_1}` con `a_1, a_2 ≥ 1` libres | **Probado sin computadora** |
| W2PG | **Corolario W2-PG**: Conjetura de Stanley para **todo** plano proyectivo `Π_q` (`q ≥ 2`, desarguesiano o no) con **cualesquiera dos puntos** de pesos `(a_1, a_2) ∈ Z_{≥1}^2` | **Probado sin computadora**. Elimina el cómputo de `5 ≤ q ≤ 15` y las pilas de `PG(2,3)`, `PG(2,4)` del Corolario MT-PG-2 (`MT`) |
| W2C | **Corolario W2-C**: dos puntos pesados arbitrarios `(a_1, a_2)` en toda matroide simple de rango 3 donde toda recta por `p_1` o `p_2` distinta de `L_{12}` tiene `≤ 3` puntos | **Probado sin computadora** |
| TRI | **Teorema W1-MT-Tri**: tres puntos pesados no colineales `{p, v_1, v_2}` en todo plano proyectivo `Π_q` (`q ≥ 4`) con `máx ≥ q − 1` o `mín ≤ 2`, y en todo plano afín `A_q` (`q ≥ 4`) con `máx ≥ q − 2` o `mín ≤ 2` | **Probado** (`q ≥ 15` en `Π_q` y `q ≥ 10` en `A_q` sin computadora vía `OD`; `4 ≤ q ≤ 14` y `4 ≤ q ≤ 9` por cadenas verificadas de `D`). Cierra **todo** `(a_p, a_1, a_2) ∈ Z_{≥1}^3` en `PG(2,4)`, `AG(2,4)` y `AG(2,5)` |
| HGEN | Teorema H general (`g_3 ≥ 4` sin (HM), o `g_3 ≥ 5` con (HM) y `ν_{h−1} < k`) | Abierto |

Lectura corta.
- Hasta aquí el Teorema H se atacó corriendo el Algoritmo D sobre el tablero perforado de `N` (`MT`).
- La idea nueva es dual: quitá el punto pesado `p` por el eje `z` (`Teorema W1`), y corré el Algoritmo `D'` **sin pesos** (`C27`, Teorema A) sobre `N' = N ∖ p`.
- El peso `a_p ≥ 1` desaparece por completo. Solo hace falta que la pared `z = 0` de `Γ'` quepa dentro de la escalera `E_p`.
- Esa condición depende de un solo ladrillo por piso: el primero de `π_s`. Poniendo allí la primera cadena de `D'`, sale un criterio explícito que se verifica cuando `ν_i` es grande — exactamente el régimen complementario del Teorema HA (`ν_2 < k`) y del Corolario P2a (`ν_1 < k`).
- La versión con dos puntos (`Teorema W2`), poniendo la primera cadena a la izquierda y la segunda a la derecha en `D'` sobre `Π_q ∖ {p_1, p_2}`, cierra todo plano proyectivo con dos pesos arbitrarios sin computadora.

---

## 1. Teorema W1: reducción de pared por un punto

Sea `N` una matroide ponderada de rango 3 con pesos enteros positivos `a`. Sea `p ∈ N` un punto de peso `a_p ≥ 1` tal que `N' = N ∖ p` tiene rango 3 (si `N'` es colineal de peso total `m`, `Γ = E_p × [0, a_p)` con la escalera triangular `E_p` ya es un ideal de orden puro de grado `m + a_p − 3` con vector `h` igual al de `N^*`).

Sean `B_1, …, B_d` las clases paralelas de `N / p` (los rayos de `p` en `N'`), con pesos totales `w_r = a(B_r)` y suma `m = a(N')`. Para cualquier orden `(B_1, …, B_d)`, definimos los cortes `L_r = w_1 + … + w_r` (`1 ≤ r ≤ d − 1`) y la escalera 2D en `(x, y)`:
$$E_p = \bigcup_{r=1}^{d-1} [0, L_r) \times [0, m - L_r) \subset \mathbb N^2.$$

**Teorema W1.** Sea `Γ' ⊂ N^3` un ideal de orden puro de grado `m − 3` cuya función de Hilbert coincide con `H_{N'}`. Sea `Wall_{z=0}(Γ') = {(x, y) ∈ N^2 : (x, y, 0) ∈ Γ'}`. Supongamos que
$$\mathrm{Wall}_{z=0}(\Gamma') \subseteq E_p.$$
Entonces el conjunto
$$\Gamma = (E_p \times [0, a_p)) \cup (\Gamma' + (0, 0, a_p)) \subset \mathbb N^3$$
es un ideal de orden puro de grado `m + a_p − 3` cuya función de Hilbert coincide con `H_N`, para **todo** `a_p ≥ 1`.

*Prueba.*
1. *Ideal de orden.* `E_p` es un ideal de orden en `N^2`, luego `E_p × [0, a_p)` es cerrado por decrementos en `x, y, z`. Todo punto `(x, y, z + a_p)` de `Γ' + a_p e_3` cierra en `x, y` porque `Γ'` es ideal de orden; al bajar `z`, si `z > 0` sigue en `Γ' + a_p e_3`, y si `z = 0` cae en `(x, y, a_p − 1) ∈ E_p × [0, a_p)` precisamente porque `(x, y) ∈ Wall_{z=0}(Γ') ⊆ E_p`.
2. *Pureza.* Los maximales de `Γ' + a_p e_3` tienen grado `(m − 3) + a_p = m + a_p − 3`. En `E_p × [0, a_p)`, un punto `(x, y, z)` con `z < a_p − 1` tiene `(x, y, z + 1) ∈ Γ`; con `z = a_p − 1`, si `(x, y)` no es maximal en `E_p` crece en `x` o en `y` dentro de `E_p × {a_p − 1}`. Los maximales de `E_p` son esquinas `(L_r − 1, m − L_r − 1)`, todas de grado `m − 2`. Con `z = a_p − 1` dan grado `(m − 2) + (a_p − 1) = m + a_p − 3`.
3. *Función de Hilbert.* La unión es disjunta (por la coordenada `z`), luego `H_Γ(y) = H_{E_p}(y)[a_p]_y + y^{a_p} H_{Γ'}(y)`. Por la identidad de borrado-contracción para matroides ponderadas de rango 3 (`RESULTADO.md` §3, Lema 2 y Teorema 1′), `H_N(y) = H_{N/p}(y)[a_p]_y + y^{a_p} H_{N'}(y)`. Como `E_p` realiza el polinomio `h` de la matroide de rango 2 `N/p` (`C27` §4, ecuación de `P_E`), resulta `H_Γ = H_N`. ∎

---

## 2. Teorema W-U: pared con `D'` en `N ∖ p`

Sea `N` una matroide simple de rango 3 y `p ∈ N` con peso arbitrario `a_p ≥ 1` (peso 1 en `N' = N ∖ p`). Si `N'` es colineal, vale el Teorema H directamente por el párrafo inicial de §1. Supongamos `N'` de rango 3, con `m = |N'|`.

Notación de `R1` §1:
- Los rayos de `p` en `N'` son `B_1, …, B_{d-1}, B_d`, con `B_d` de tamaño máximo `|B_d| = g_1`, y los demás ordenados en forma decreciente: `g_2 = |B_1| ≥ |B_2| ≥ … ≥ |B_{d-1}| ≥ 1`.
- Ponemos `g_3 = |B_2|` (o `0` si `d = 2`), `k = Σ_{r=1}^{d-1} |B_r| = m − g_1`, `L_r = Σ_{j=1}^r |B_j|` (`1 ≤ r ≤ d − 1`, `L_0 = 0`) y `t_c = #{1 ≤ r ≤ d − 1 : |B_r| ≥ c}`.
- `ℱ` son las rectas externas (sin `p`), `J = máx_{F ∈ ℱ} |F| − 2`, `ν_i = Σ_{F ∈ ℱ} (|F| − 1 − i)^+`.
- `K' = máx(g_1, J + 2)` es el tamaño de una recta máxima `L_0'` de `N'`, y `k' = m − K'`. (Si `L_0'` es un rayo de `p`, intercambiamos para tener `B_d = L_0'`.)
- `R_i' = Σ_{L ≠ L_0'} (|L| − 1 − i)^+` son las demandas de `N'` en el Algoritmo `D'` de `C27`.

**Teorema W-U.** Supongamos que para todo `i ∈ {1, …, g_2 − 2}` (vacío si `g_2 ≤ 2`) vale
$$R_i' \ge \min(k',\, L_{t_{i+2}} - i - 1). \tag{WU}$$
En particular, como `R_i' − (L_{t_{i+2}} − i − 1) = ν_i − (i + 1)(t_{i+2} − 1) − (K' − g_1)`, basta cualquiera de las dos condiciones:
1. `ν_i ≥ (i + 1)(t_{i+2} − 1) + (K' − g_1)` para todo `1 ≤ i ≤ g_2 − 2`;
2. `ν_i ≥ k` para todo `1 ≤ i ≤ g_2 − 2`.

Entonces el Teorema H vale para `(N, p)` y todo peso `a_p ≥ 1`.

*Prueba.*
1. *Construcción de `Γ'`.* Aplicamos el Algoritmo `D'` (`C27` §2–§4, Teorema A, sin computadora) a la matroide simple `N'`. Obtenemos cadenas `ch_1, ch_2, …` y un ideal puro `Γ'` apilado por el eje `x` en pisos `s = 1, …, k'` (con `x = s − 1`), donde el piso `s` tiene escalera `E_s' = ⋃_{j} [0, m − s − l_{s,j}) × [0, l_{s,j})` en `(y, z)` asociada a una composición `π_s = (p_{s,1}, …, p_{s,t_s})` de `m − s` (`t_s ≥ 2`).
2. *Primera parte `p_{s,1}`.* En `C27` §4 el orden inicial de los ladrillos y unidades es libre. Colocamos la primera cadena `ch_1` (si existe) en el extremo izquierdo de `π_1`. En cada transición `s → s + 1`, si `ch_1` pierde una unidad se reemplaza por `(w − 1, 1)` o por `w − 1`: sigue siendo la primera parte mientras su tamaño sea `≥ 2`. Así, para todo `1 ≤ s ≤ k'`,
   $$p_{s,1} \ge \max\big(1,\, 1 + \#\{i : \lambda_i^{(1)} \ge s\}\big).$$
   En la ronda 1 de `D'`, como `K' ≥ J' + 2` (`C27`, Lema 1), todas las ofertas valen `k'`. Cada nivel `1 ≤ i ≤ J'` paga `k'` si `R_i' ≥ k'` o sale con `R_i'` si `R_i' < k'`. Por tanto `λ_i^{(1)} = mín(k', R_i')` exactamente. Además `B_1 ≠ L_0'` tiene tamaño `g_2`, luego `J' ≥ g_2 − 2`.
3. *Contención de pared.* Ordenamos `E_p` como `(B_1, …, B_{d-1}, B_d)`. Como `K' ≥ g_1`, vale `k' = m − K' ≤ m − g_1 = L_{d-1}`. Fijemos `s ∈ {1, …, k'}` y sea `r ∈ {1, …, d − 1}` el único índice con `L_{r-1} < s ≤ L_r`. Para que `{s − 1} × [0, m − s − p_{s,1}) ⊆ [0, L_r) × [0, m − L_r) ⊆ E_p`, basta `L_r − s ≤ p_{s,1}`.
   Pongamos `w = L_r − s ∈ [0, |B_r| − 1]`. Si `w ≤ 1`, vale `p_{s,1} ≥ 1 ≥ w`. Si `w ≥ 2`, sea `i = w − 1 ∈ [1, g_2 − 2]`. Como `|B_r| ≥ w + 1 = i + 2` y los rayos decrecen, vale `r ≤ t_{i+2}`, luego `s = L_r − i − 1 ≤ L_{t_{i+2}} − i − 1`. También `s ≤ k'`. Por `(WU)`, `λ_i^{(1)} = mín(k', R_i') ≥ mín(k', L_{t_{i+2}} − i − 1) ≥ s`. Así `p_{s,1} ≥ 1 + i = w = L_r − s`.
   Resulta `Wall_{z=0}(Γ') ⊆ E_p`, y el Teorema W1 concluye.
4. *Identidad algebraica y suficiencia de (1) y (2).* Para `1 ≤ i ≤ g_2 − 2` vale `Σ_{r=1}^{d-1} (|B_r| − 1 − i)^+ = Σ_{r=1}^{t_{i+2}} (|B_r| − 1 − i) = L_{t_{i+2}} − (i + 1) t_{i+2}`.
   - Si `L_0' = B_d` (`K' = g_1`): las rectas secundarias de `N'` son `ℱ` junto con `{B_1, …, B_{d-1}}`, luego `R_i' = ν_i + L_{t_{i+2}} − (i + 1) t_{i+2}`.
   - Si `L_0' = F_max ∈ ℱ` (`K' = J + 2 ≥ g_1`): como `J + 2 ≥ g_1 ≥ g_2 ≥ i + 2`, valen `J + 1 − i ≥ 1` y `g_1 − 1 − i ≥ 1`. Las rectas secundarias son `(ℱ ∖ F_max)` junto con `{B_1, …, B_d}`, luego `R_i' = ν_i − (J + 1 − i) + (g_1 − 1 − i) + L_{t_{i+2}} − (i + 1) t_{i+2} = ν_i − (K' − g_1) + L_{t_{i+2}} − (i + 1) t_{i+2}`.
   En ambos casos `R_i' − (L_{t_{i+2}} − i − 1) = ν_i − (i + 1)(t_{i+2} − 1) − (K' − g_1)`. Esto prueba (1).
   Para (2), observemos que `k = Σ_{r=1}^{d-1} |B_r| ≥ (i + 2) t_{i+2} + (d − 1 − t_{i+2}) = (i + 1) t_{i+2} + (d − 1)`.
   - Si `K' = g_1`: `ν_i ≥ k > (i + 1)(t_{i+2} − 1)`.
   - Si `K' = J + 2 > g_1`: `F_max` corta `L_0` en a lo sumo un punto, luego toca al menos `J + 1` rayos distintos `B_r` (`r < d`), es decir `d − 1 ≥ J + 1`. Así
     `ν_i − (J + 2 − g_1) − (i + 1)(t_{i+2} − 1) ≥ (i + 1) t_{i+2} + (J + 1) − (J + 2 − g_1) − (i + 1)(t_{i+2} − 1) = g_1 + i > 0`.
   Vale (1). ∎

---

## 3. Corolarios del Teorema W-U (cierre de casos abiertos del Teorema H)

**Corolario W-U1.** Sea `N` una matroide simple de rango 3 y `p ∈ N`. El Teorema H vale para `(N, p)` y todo peso `a_p ≥ 1` en cada uno de los siguientes casos:
1. `g_3 ≤ 2` (a lo sumo dos rectas por `p` tienen `≥ 4` puntos), con o sin (HM) y sin condición sobre `ν`;
2. `g_3 = 3`, con o sin (HM) y para todo `q_1 ≥ 0`;
3. vale (HM) y `g_3 ≤ 4`, para todo `q_1 ≥ 0`.

*Prueba.*
1. Para todo `1 ≤ i ≤ g_2 − 2`, como `|B_2| = g_3 ≤ 2 < i + 2`, vale `t_{i+2} = 1`. La condición (1) del Teorema W-U pide `ν_i ≥ K' − g_1`. Si `K' = g_1`, pide `ν_i ≥ 0`, trivial. Si `K' = J + 2 > g_1`, la sola recta `F_max` aporta `J + 1 − i` a `ν_i`; como `i ≤ g_2 − 2 ≤ g_1 − 2`, vale `ν_i ≥ J + 1 − (g_1 − 2) = J + 3 − g_1 > K' − g_1`. Aplicá el Teorema W-U.
2. Si `ν_1 < k`: como `g_1 ≥ g_3 = 3 ≥ 2`, en la ronda 1 de D vale `f_0 = f_1 = k > ν_1`, luego `q_1 = 0`. Con (HM) cierra el Lema R(3) (`R1`); sin (HM) cierra el Corolario P2a (`R2`). Si `ν_1 ≥ k`: el nivel `i = 1` cumple (2) del Teorema W-U; todo `2 ≤ i ≤ g_2 − 2` tiene `t_{i+2} = 1` (pues `g_3 = 3 < 4 ≤ i + 2`) y cumple (1) igual que en el inciso anterior. Aplicá el Teorema W-U.
3. Si `ν_2 < k`, cierra el Teorema HA (`R1`). Si `ν_2 ≥ k`, los niveles `i = 1, 2` cumplen (2) del Teorema W-U (pues `ν_1 > ν_2 ≥ k`), y todo `3 ≤ i ≤ g_2 − 2` tiene `t_{i+2} = 1` (pues `g_3 ≤ 4 < 5 ≤ i + 2`) y cumple (1) igual que en el inciso 1. Aplicá el Teorema W-U. ∎

Notas de alcance.
- El inciso 1 absorbe todo `h ≤ 1` (`g_2 ≤ 2`), cerrando el problema abierto `Q2` de `R3` (`h = 1, q_1 ≥ 2` sin (HM)), los Teoremas HE (`R3`) y HG (`R4`), y toda la familia `S_q`.
- El inciso 2 absorbe todo `h = 2` (`g_2 = 3`), todo `g_1 ≤ 3`, y los ejemplos adversarios `X1`, `X2`, `Y16` y `AG(2,q) + u`.

**Corolario W-U1b (rectas de tamaño a lo sumo 5).** Sea `N` una matroide simple de rango 3 cuyas rectas tienen a lo sumo 5 puntos. Entonces el Teorema H vale para todo `p ∈ N` y todo `a_p ≥ 1`, sin computadora.

*Prueba.* Toda recta tiene `≤ 5` puntos, luego `J ≤ 3` y `g_3 ≤ g_2 ≤ g_1 ≤ 4`. Si `g_1 ≤ 3`, vale `g_3 ≤ 3` (Corolario W-U1(2)). Si `g_1 = 4`, entonces `g_1 ≥ J + 1`, luego vale (HM) con `g_3 ≤ 4` (Corolario W-U1(3)). ∎

En particular, todas las restricciones de `PG(2,2)`, `PG(2,3)` y `PG(2,4)` (los 21.897.162 pares del Corolario EXPG de `R2`) quedan probadas sin cómputo.

**Corolario W-U2 (planos proyectivos con a lo sumo `q + 2` puntos faltantes).** Sea `Π` un plano proyectivo de orden `q ≥ 2` (desarguesiano o no), sea `S ⊆ Π` no colineal con `m = |Π ∖ S| ≤ q + 2`, y sea `p ∈ S`. Entonces el Teorema H vale para `(S, p)` y todo peso `a_p ≥ 1`, sin computadora.

*Prueba.* Para `q ≤ 4`, toda recta tiene `≤ 5` puntos y aplica el Corolario W-U1b. Sea `q ≥ 5`.
1. Vale `|S ∖ p| = q² + q − m ≥ q² − 2 > q + 1`, luego `S ∖ p` tiene rango 3.
2. Hay `q + 1` rectas por `p`. Como `m ≤ q + 2 < 2(q + 1)`, algún rayo pierde a lo sumo un punto: `g_1 ∈ {q − 1, q}`.
3. Cada punto de `D = Π ∖ S` está en `q` rectas externas de `Π`. Para cada `1 ≤ i ≤ q − 2`, cada una de las `q²` rectas externas `F` cumple `(|F ∩ S| − 1 − i)^+ ≥ (q − i) − |F ∩ D|`. Sumando sobre las `q²` rectas externas:
   $$\nu_i \ge q^2(q - i) - qm.$$
4. Comprobamos la condición (1) del Teorema W-U para todo `1 ≤ i ≤ g_2 − 2`:
   - *Caso `g_1 = q` y `m ≤ q + 1`.* Vale `K' − g_1 ≤ 1` y `t_{i+2} ≤ q`. La diferencia `q²(q − i) − q(q + 1) − (i + 1)(q − 1) − 1` decrece con `i` y en `i = q − 2` vale `q − 2 > 0`.
   - *Caso `g_1 = q` y `m = q + 2`.* Los `q + 2` faltantes están en los `q` rayos distintos de `L_0`. Como cada rayo tiene `q` puntos, al menos dos rayos pierden algún punto: `t_q ≤ q − 2`. En `i = q − 2`: `ν_{q−2} ≥ q² − 2q`, y `(q − 1)(t_q − 1) + 1 ≤ q² − 4q + 4 < q² − 2q`. Para `1 ≤ i ≤ q − 3`: `ν_i − (i + 1)(q − 1) − 1` se minimiza en `i = q − 3`, donde vale `q² + q − 3 > 0`.
   - *Caso `g_1 = q − 1`.* Vale `K' − g_1 ≤ 2` y `g_2 ≤ q − 1`, luego `i ≤ q − 3`. En `i = q − 3`: `ν_{q−3} − (q − 2)(q − 1) − 2 ≥ (2q² − 2q) − (q² − 3q + 4) = q² + q − 4 > 0`.
Aplicá el Teorema W-U. ∎

---

## 4. Teorema W2 y cierre sin computadora de planos proyectivos con dos pesados

Sea `N` una matroide ponderada de rango 3 con pesos `a ≥ 1`. Sean `p_1, p_2 ∈ N` dos puntos distintos sobre la recta `L_{12}`, y `K_0 = L_{12} ∖ {p_1, p_2}`. Pongamos `N' = N ∖ p_1`, `N'' = N ∖ {p_1, p_2}`, `m'' = a(N'')`, `m' = m'' + a_2`.

Sean `B_1, …, B_{d_1 − 1}` los rayos de `p_1` distintos de `L_{12}` (subconjuntos de `N''`), y `B_{d_1} = {p_2} ∪ K_0`.
Sean `A_1, …, A_{d_2 − 1}` los rayos de `p_2` en `N''` distintos de `K_0`, con `A_{d_2} = K_0` (si `K_0 = ∅`, ponemos cualquier rayo de `p_2` último y omitimos `K_0`).
Definimos las dos escaleras 2D:
$$E_{p_2} = \bigcup_{t=1}^{d_2-1} [0, M_t) \times [0, m'' - M_t) \text{ en } (y, z),\qquad
  E_{p_1} = \bigcup_{r=1}^{d_1-1} [0, m' - L_r) \times [0, L_r) \text{ en } (x, y),$$
donde `M_t = a(A_1 ∪ … ∪ A_t)` y `L_r = a(B_1 ∪ … ∪ B_r)`. Notemos que `M_{d_2 − 1} ≤ m'' − a(K_0) = L_{d_1 − 1}` (con igualdad si `K_0 ≠ ∅`).

**Teorema W2.** Sea `Γ'' ⊂ N^3` un ideal de orden puro de grado `m'' − 3` con función de Hilbert `H_{N''}` (o `Γ'' = ∅` si `N''` es colineal). Supongamos que:
1. `Wall_{x=0}(Γ'') = {(y, z) : (0, y, z) ∈ Γ''} ⊆ E_{p_2}`;
2. para todo `(x, y)` con `(x, y, 0) ∈ Γ''`, existe `r ∈ {1, …, d_1 − 1}` con `y < L_r` y `x < m'' − L_r`.

Entonces `Γ' = ([0, a_2) × E_{p_2}) ∪ (Γ'' + a_2 e_1)` y `Γ = (E_{p_1} × [0, a_1)) ∪ (Γ' + a_1 e_3)` forman un ideal de orden puro de grado `m'' + a_1 + a_2 − 3` con función de Hilbert `H_N`, para **todos** `a_1, a_2 ≥ 1`.

*Prueba.* Por (1), el Teorema W1 aplicado a `p_2` en `N'` (permutando ejes `z → x, x → y, y → z`) muestra que `Γ'` es un ideal puro de grado `m' − 3` con `H_{Γ'} = H_{N'}`. Su pared `z = 0` es la unión de dos piezas:
- `[0, a_2) × [0, M_{d_2 − 1})`, que cabe dentro del último rectángulo `[0, a_2 + a(K_0)) × [0, m'' − a(K_0))` de `E_{p_1}` porque `M_{d_2 − 1} ≤ m'' − a(K_0)`;
- `{(x + a_2, y) : (x, y, 0) ∈ Γ''}`: por (2), existe `r` con `y < L_r` y `x + a_2 < m'' + a_2 − L_r = m' − L_r`, luego `(x + a_2, y) ∈ E_{p_1}`.
Aplicá el Teorema W1 a `p_1` en `N` (intercambiando `x` e `y` en `E_{p_1}`). Los pesos `a_1` y `a_2` se cancelan por completo. ∎

Cuando `N''` es simple sin pesos y `Γ''` es la pila virtual de `D'` (`C27` §4) apilada por el eje `y` con escaleras `E_s'' = ⋃ [0, m'' − s − l) × [0, l)` en `(z, x)` (pisos `s = 1, …, k''`):
- `Wall_{x=0}(Γ'')` tiene en `y = s − 1` altura `z < m'' − s − p_{s,1}` (primera parte de `π_s`);
- `Wall_{z=0}(Γ'')` tiene en `y = s − 1` ancho `x < m'' − s − p_{s,t_s}` (última parte de `π_s`).

En la construcción de `C27` §4, si colocamos `ch_1` en el extremo izquierdo y `ch_2` (si existe) en el extremo derecho de `π_1`, ambos extremos se preservan en cada transición `s → s + 1`: a la izquierda `(w − 1, 1)` deja `w − 1` primero; a la derecha, por ser el último ladrillo afectado, `w` pasa a `w − 1` sin agregar unidad a su derecha (y si ningún ladrillo baja, borramos arena interior).

**Corolario W2-PG.** Sea `Π_q` un plano proyectivo **cualquiera** de orden `q ≥ 2` (desarguesiano o no) y sean `p_1, p_2 ∈ Π_q` dos puntos distintos con pesos arbitrarios `(a_1, a_2) ∈ Z_{≥1}^2` (peso 1 en el resto). Entonces `h(Π_q(a_1, a_2)^*)` es una O-sucesión pura, **sin computadora**.

*Prueba.*
- Si `q = 2` (plano de Fano): `|K_0| = 1`, `m'' = 5`, `K'' = 3`, `k'' = 2 ≤ 4 = m'' − |K_0|`. Todos los rayos `A_t, B_r` tienen tamaño `2`. Para todo `s ∈ {1, 2}`, las brechas `M_t − s` y `L_r − s` valen `≤ 1 ≤ p_{s,1}, p_{s,t_s}`. El Teorema W2 concluye.
- Sea `q ≥ 3`. En `N'' = Π_q ∖ {p_1, p_2}` valen `m'' = q² + q − 1`, `K'' = q + 1`, `k'' = q² − 2`, `J'' = q − 1`.
  Las rectas secundarias de `N''` son `q² − q − 1` rectas de `q + 1` puntos, `2q` rayos de `q` puntos y `K_0` de `q − 1` puntos. Por tanto:
  - `R_{q−1}'' = q² − q − 1 < q² − 2 = k''`;
  - `R_{q−2}'' = 2(q² − q − 1) + 2q = 2q² − 2`.
- *Ronda 1 de `D'` en `N''`.* Hay `K'' = q + 1` filas de largo `k''`. Las ofertas son todas `k''`. Los niveles `1, …, q − 2` pagan `k''` (retiran `q − 1` filas `k''`, dejando 2 filas `k''`), y el nivel `q − 1` sale con `q² − q − 1` (retira la fila de escalera `q² − q − 1 < q² − q + 1 = k'' − (q − 3)`). Así `ch_1` tiene `λ_i^{(1)} = q² − 2` para todo `1 ≤ i ≤ q − 2`.
- *Ronda 2 de `D'` en `N''`.* Quedan `p = q − 2` niveles. Como la salida de la ronda 1 quedó debajo de `q² − q + 1`, las `q − 1` filas mayores son `k'', k'', k'' − 1, …, k'' − (q − 3) = q² − q + 1`. Sus ofertas son `u_1^{(2)} = q² − 2` y `u_i^{(2)} = q² − 1 − i` para `2 ≤ i ≤ q − 2`.
  El resto en el nivel `q − 2` es `R_{q−2}'' − k'' = q² ≥ u_{q−2}^{(2)}` (y en `i = 1` para `q = 3`, `16 − 7 = 9 ≥ 7`). Como `R_i'' − k''` decrece al menos en `q² − q − 1 ≥ 1` por nivel y `u_i^{(2)}` en `≤ 1`, todos los niveles `1, …, q − 2` pagan sus ofertas: `ch_2` cumple `λ_1^{(2)} = q² − 2` y `λ_i^{(2)} = q² − 1 − i` (`2 ≤ i ≤ q − 2`).
- *Verificación de las dos paredes.* Los cortes son `L_r = M_r = rq` (`1 ≤ r ≤ q`), con `L_q = q² > k''`. Fijemos `s = (r − 1)q + j ∈ [1, q² − 2]` (`1 ≤ r ≤ q`, `1 ≤ j ≤ q`). La brecha es `L_r − s = q − j`. Si `q − j ≤ 1`, vale `p_{s,1}, p_{s,t_s} ≥ 1`. Si `q − j ≥ 2` (`1 ≤ j ≤ q − 2`), pongamos `i = q − 1 − j ∈ [1, q − 2]`:
  - `λ_i^{(1)} = q² − 2 ≥ s`, luego `p_{s,1} ≥ i + 1 = q − j`;
  - si `i = 1`, `λ_1^{(2)} = q² − 2 ≥ s`; si `i ≥ 2`, `λ_i^{(2)} = q² − 1 − (q − 1 − j) = q² − q + j ≥ (r − 1)q + j = s`, luego `p_{s,t_s} ≥ i + 1 = q − j`.
  Ambos extremos siguen activos (`λ_1^{(1)} = λ_1^{(2)} = k''`). El Teorema W2 concluye. ∎

**Corolario W2-C.** Sea `N` una matroide simple de rango 3 y sean `p_1, p_2 ∈ N` distintos tales que toda recta por `p_1` o por `p_2` distinta de `L_{12}` tiene a lo sumo 3 puntos (`|B_r| ≤ 2` y `|A_t| ≤ 2`). Entonces `h(N(a_1, a_2)^*)` es una O-sucesión pura para todos `a_1, a_2 ≥ 1`, sin computadora.

*Prueba.* Si `N''` es colineal, vale el Teorema W2 con `Γ'' = ∅`. Si `N''` tiene rango 3, como `K'' ≥ |K_0|` (y `K'' ≥ máx |A_t|` si `K_0 = ∅`), vale `k'' ≤ M_{d_2 − 1} ≤ L_{d_1 − 1}`. Todas las brechas `M_t − s` y `L_r − s` son `≤ 2 − 1 = 1 ≤ p_{s,1}, p_{s,t_s}` en toda composición `π_s` de `D'` en `N''`. Aplicá el Teorema W2. ∎

---

## 5. Tres puntos pesados no colineales en planos proyectivos y afines (`W1` + `MT`)

Combinando el Teorema W1 (quitar un vértice `p` por `z`) con el Teorema MT (sobre `N' = N ∖ p` con los otros dos vértices `{v_1, v_2}` en `L_0' = \overline{v_1 v_2}`), atacamos el problema abierto de tres puntos pesados no colineales en planos proyectivos y afines (`MT` §0).

**Teorema W1-MT-Tri.** Sea `{p, v_1, v_2}` un triángulo (tres puntos no colineales) con pesos `(a_p, a_1, a_2) ∈ Z_{≥1}^3` (peso 1 en el resto).
1. En todo plano proyectivo `Π_q` de orden `q ≥ 4` (desarguesiano o no), si `máx(a_p, a_1, a_2) ≥ q − 1` o `mín(a_p, a_1, a_2) ≤ 2`, entonces `h(Π_q(a_p, a_1, a_2)^*)` es una O-sucesión pura.
2. En todo plano afín `A_q` de orden `q ≥ 4` (desarguesiano o no), si `máx(a_p, a_1, a_2) ≥ q − 2` o `mín(a_p, a_1, a_2) ≤ 2`, entonces `h(A_q(a_p, a_1, a_2)^*)` es una O-sucesión pura.

**Corolario Tri-45.** Para **todo** vector de pesos `(a_p, a_1, a_2) ∈ Z_{≥1}^3` sobre tres puntos no colineales de `PG(2,4)`, `AG(2,4)` o `AG(2,5)`, la Conjetura de Stanley vale.

*Prueba del Corolario.* En `PG(2,4)` vale `q − 1 = 3`; en `AG(2,4)` y `AG(2,5)` vale `q − 2 ≤ 3`. Todo triple de enteros positivos cumple `máx ≥ 3` o `mín ≤ 2`. ∎

*Prueba del Teorema W1-MT-Tri.*

*(1) Planos proyectivos `Π_q` (`q ≥ 4`).* Reetiquetamos el triángulo para que `v_2` reciba el mayor peso si `máx ≥ q − 1`, o el menor si `mín ≤ 2`. Quitamos `p` por el eje `z` (`Teorema W1`); su peso `a_p` se cancela por completo.
Sobre `N' = Π_q ∖ p`, tomamos `L_0' = \overline{v_1 v_2}` (`u_0 = q − 1`, `k' = q² − 1`) y `H_0 = {v_1, v_2}` en el Teorema MT (`MT` §1).
- Cada `v ∈ {v_1, v_2}` tiene `q − 1` rayos de tamaño `q` y el rayo `vp ∖ {v, p}` de tamaño `q − 1`. Sus saltos son `z_c(v) = q(q − c) − 1` (`1 ≤ c ≤ q − 1`).
- Con `φ` enviando las dos copias de `cq − 1` a `cq − 1` y `cq`, obtenemos `Z* = {cq − 1, cq : 1 ≤ c ≤ q − 1}` (`h = 2(q − 1)`), `e_rem = q(q − 1)`, `e** = (q − 1)²`, `J = q − 1` y `ν_i = (q − 1)²(q − i) + (q − 1)(q − 1 − i)`.
- *Cadenas en `B**`.* En la ronda 1 de `D`, `f_0 = … = f_{q−2} = k'` y `f_{q−1} = k' − 1`. Vale `ν_{q−1} = (q − 1)² < k' − 1` y `ν_{q−2} = 2q² − 3q + 1 ≥ k'`. Así `q_1 = q − 2`, la salida `(q − 2)q + 1 ∉ Z*` da `W_1 = 0`, y `ch_1 = ((q² − 1)^{q−2}, q² − 2q + 1)` tiene ancho `q` para `s ≤ q² − 2q + 1` y `q − 1` para todo `s ≤ k'`.
  - Para `q ≥ 15`: `h_2 = 2q − 1`, `h_2^{low} = 0` y `c_2(s) = 3` (pues `s − 1 ≤ q − 4 < q − 3`). El margen de `(OD-1)` en `p = 1` pide `κ_2 < (q² − 9q + 18)/2`. Como `ν_1^{(1)} = q³ − 3q² + 2`, con `t = q − 15 ≥ 0` vale `(q² − 9q + 18)² − 4(q³ − 3q² + 1) = t⁴ + 38t³ + 489t² + 2406t + 860 > 0`. En el Lema OD-2, `d_i^{(1)} = q(q − 1)` y `c* = (q − 2)² + 1` cumple `3/2·c*(c* − 1) > 3/8·q⁴ > q³ > ν_i^{(1)} − 1`. Vale el Teorema OD sin computadora.
  - Para `4 ≤ q ≤ 14`: `B**` solo depende del entero `q`. `control_resultado8.py` ejecuta `D` y verifica `(C1)+(C2)` para los 11 enteros `4 ≤ q ≤ 14`.
- *Pared `Wall_{z=0}(Γ') ⊆ E_p`.* En `E_p` ponemos `B_{v_2}` (peso `a_2 + q − 1`) primero, los `q − 1` rayos de peso `q` en el medio, y `B_{v_1}` (peso `a_1 + q − 1`) último (`a_1` libre). Cortes: `L_1 = a_2 + q − 1`, `L_r = a_2 + rq − 1` (`2 ≤ r ≤ q`), con `L_q = a_2 + q² − 1 > k'`.
  - Si `a_2 ≥ q − 1`: ponemos la torre de `v_2` en la primera posición de `π_s`, de ancho `w_s(v_2) = a_2 + j_s(v_2)`. Para `1 ≤ s ≤ L_1`, `L_1 − s = a_2 + q − 1 − s ≤ a_2 + j_s(v_2)` (pues `j_s(v_2) = q − 1` si `s ≤ q − 1`, y `q − 1 − s < 0` si `s ≥ q`). Para `L_1 < s ≤ k'`, la brecha vale `≤ q − 1 ≤ a_2 ≤ w_s(v_2)`.
  - Si `a_2 ≤ 2`: ponemos `ch_1` en la primera posición de `π_s`. Para `s = 1`, `L_1 − 1 = a_2 + q − 2 ≤ q = w(ch_1, 1)`. Para `2 ≤ s ≤ L_1` y para `L_1 < s ≤ k'`, la brecha vale `≤ q − 1 ≤ w(ch_1, s)`.
  El Teorema W1 concluye.

*(2) Planos afines `A_q` (`q ≥ 4`).* Análogo con `k' = q² − q − 1`, `u_0 = q − 2`, `z_c(v) = q(q − 1 − c) − 1` (`1 ≤ c ≤ q − 2`), `Z* = {cq − 1, cq : 1 ≤ c ≤ q − 2}`, `e_rem = q² − q − 1`, `e** = (q − 1)²`, `J = q − 2` y `ν_i = (q² − 2q)(q − 1 − i) + (q − 1)(q − 2 − i)`.
En la ronda 1 sale `ν_{q−2} = (q − 2)q ∈ Z*` con `W_1 = 1`, `q_1 = q − 3`, `h_2 = 2q − 3`, `h_2^{low} = 0` y `c_2(s) = 3`.
- Para `q ≥ 10`: `(OD-1)` en `p = 1` pide `κ_2 < (q² − 7q + 20)/2`; como `ν_1^{(1)} = q³ − 4q² + 2q + 4`, con `t = q − 10 ≥ 0` vale `(q² − 7q + 20)² − 4(q³ − 4q² + 2q + 3) = t⁴ + 22t³ + 165t² + 412t + 8 > 0`, y `(D-gen)` vale trivialmente (`c* = q² − 4q + 7`). Teorema OD sin computadora.
- Para `4 ≤ q ≤ 9`: `control_resultado8.py` verifica `(C1)+(C2)` para los 6 enteros `4 ≤ q ≤ 9`.
- En `E_p`, `B_{v_2}` tiene peso `a_2 + q − 2`, los `q − 1` rayos intermedios tienen peso `q − 1` (brecha `≤ q − 2`), y `B_{v_1}` va último. Si `a_2 ≥ q − 2` cubre la torre de `v_2` (`j_s = q − 2` para `s ≤ q − 1`); si `a_2 ≤ 2` cubre `ch_1` (ancho `q − 1` en `s = 1`, `≥ q − 2` en todo `s ≤ k'`). ∎

---

## 6. Controles

`control_resultado8.py` (registro `control_resultado8.log`) verifica independientemente:
1. Ideales de orden 3D explícitos (cierre de orden, pureza de grado `n − 3`, serie de Hilbert exacta contra `h(N(a)^*)`) para:
   - `PG(2,3)` menos `m ≤ 5` puntos (Corolario W-U2);
   - grillas `G(q, P)` sin (HM), `q ∈ {4, 5, 6}` (Corolario W-U1, caso abierto `Q2` de `R3`);
   - restricciones de `PG(2,4)` (con y sin (HM), Corolario W-U1b);
   - `PG(2,2)`, `PG(2,3)` y `PG(2,4)` con dos puntos pesados asimétricos `(a_1, a_2)` (Corolario W2-PG);
   - espacios con `L_{12}` larga y rayos `≤ 2` (Corolario W2-C);
   - `PG(2,4)` y `AG(2,4)` con tres puntos pesados no colineales en ambas ramas (Teorema W1-MT-Tri / Corolario Tri-45).
2. Comprobación algebraica y simulación exacta de `D'` / `D` con verificación independiente de `(C1)+(C2)` para:
   - Corolario W-U2 en restricciones aleatorias de `PG(2,q)` con `m ≤ q + 2` (`q ∈ {5, 7, 11, 13}`);
   - Corolario W2-PG (`3 ≤ q ≤ 23`);
   - Teorema W1-MT-Tri en `Π_q` (`4 ≤ q ≤ 23`, incluidos los 11 enteros `4 ≤ q ≤ 14`) y en `A_q` (`4 ≤ q ≤ 19`, incluidos los 6 enteros `4 ≤ q ≤ 9`).
