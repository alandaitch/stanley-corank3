# Rectas largas por el Teorema del Nervio: familias generales y cierre hasta 8 puntos

Fecha: 29 de noviembre de 2026. Trabajo de una IA, sin revisión humana.
Rutas relativas a `avances-2026-11-29/rectas-largas/`.
Controles: `control_nl.py`, registro `control_nl.log`.
Dependencias ya probadas en el repositorio (revisadas por IA, sin revisión humana):
- Teorema A y Teorema B′ (sin posición general): `../arreglos/RESULTADO.md`, secciones 2 y 3.
- Lema N (Lema del nervio): `../fano-teoria/RESULTADO.md`, sección 1.
- Lema R (restricción): `RESULTADO.md`, sección 2.
- Proposición NF (no-Fano) y Criterio de coloreos: `../arreglos/RESULTADO.md`, sección 9.

## Tabla de estados

| # | Afirmación | Estado |
|---|---|---|
| NL | **Teorema NL (criterio exacto de concurrencia sin PG).** Para todo arreglo `A` y todo espacio lineal `N` de rango 3: `Φ_A = Φ_N` (realización universal) ⟺ cada recta `L` de `N` concurre (`⋂_{p∈L} L_p ≠ ∅`) y ninguna terna no colineal concurre (`L_p ∩ L_q ∩ L_r = ∅`). | **probado**, sin computadora (usa Lema N y Teorema B′) |
| RL | **Lema del Rayo Limpio y Lema de Bundles Paralelos.** Caracterización lineal exacta de `L_u ∩ L_{u'} ∩ L_w = ∅` cuando `L_u, L_{u'}` comparten un rayo `ρ̄_d`, y de la mutua evitación de dos haces paralelos. | **probado**, sin computadora |
| F3 | **Teorema F3-Largo (triángulo `Δ_M`).** Todo bosque de rectas de tamaños arbitrarios `|L| ≥ 3` donde cada punto está en a lo sumo 3 rectas largas (más puntos aislados arbitrarios) es realizable universalmente (`Φ_A = Φ_N`). Stanley vale para todo peso. | **probado**, sin computadora (condicional a A, B′, N). Controlado en árboles prof. 3 y bosques disconexos |
| E | **Teorema E-Largo (haces arbitrarios).** Todo haz de `t ≥ 2` rectas de tamaños arbitrarios `k_1, …, k_t ≥ 3` por un punto, más `g ≥ 0` genéricos, es realizable universalmente. Cierra la familia abierta `(e)` (incl. `t = 3, k = 4`). | **probado**, sin computadora (condicional a A, B′, N) |
| D | **Corolario D-Largo (rectas disjuntas).** Toda unión de `t ≥ 2` rectas disjuntas de tamaños arbitrarios `k_1, …, k_t ≥ 3`, más `g ≥ 0` genéricos, es realizable universalmente. Cierra la familia `(d)`. | **probado**, sin computadora (borrado del centro en E-Largo, o caso especial de F3-Largo) |
| DS | **Teorema DS-Largo (estrellas dobles).** Recta puente de tamaño `k_0 ≥ 3` con `t_0` rectas largas por un punto y `t_1` rectas largas por otro punto, tamaños arbitrarios. | **probado**, sin computadora (condicional a A, B′, N) |
| G3 | **Teorema G3 (grillas `3 × b`).** Toda grilla `3 × b` (`b ≥ 3`) es realizable universalmente. Cierra el caso abierto `3 × 4` de la familia `(f)`. | **probado**, sin computadora (corolario de Teorema H + Teorema NL) |
| PPL | **Teorema PP-Largo.** Todo espacio lineal con un bosque lineal de rectas largas (`|L| ≥ 4`, cada una con `|L| − 2` puntos privados) más ternas arbitrarias con punto privado sobre las bases es realizable universalmente. | **probado**, sin computadora (condicional a A, B′, N) |
| C8 | **Cierre del catálogo hasta 8 puntos (`4 ≤ m ≤ 8`, 106 geometrías).** Realizadas las 4 geometrías abiertas `8_36`, `8_45`, `8_53`, `8_61` con ápices enteros exactos. Con esto, de las 68 geometrías de 8 puntos: **61** realizadas universalmente y **7** probadas no realizables (`8_51, 8_54` contienen Fano; `8_28, 8_44, 8_52, 8_59` contienen no-Fano; `8_60` falla coloreos en grado 3). **Cero casos abiertos hasta 8 puntos.** | **probado / verificado por cómputo** (`control_nl.py`, `control_nl.log`; la parte negativa usa Lema R, Prop. NF, Prop. 4.2 y `arreglos` §9) |
| Ab | Bosques de rectas largas con puntos de grado `≥ 4` en general (más allá de haces y estrellas dobles), grillas `4 × 4`, y Conjetura AR general. | **abierto** |

## 1. Teorema NL: criterio exacto de concurrencia sin posición general

En `../arreglos/RESULTADO.md` §5.3 se mostró que, para un arreglo degenerado arbitrario, las concurrencias pueden no formar un espacio lineal (ejemplo E2: `{p, q, r}` y `{p, q, r'}` concurren sin que concurra `{p, q, r, r'}`). Sin embargo, cuando el objetivo **ya es** un espacio lineal `N`, el Lema del Nervio (`../fano-teoria/RESULTADO.md`, Lema N) reduce `Φ_A = Φ_N` exactamente a la concurrencia de rectas y no concurrencia de ternas no colineales, **sin necesidad de posición general ni de conteos de aristas/vértices ni de las condiciones (C1)–(C3)**.

**Lema de acotamiento (*).** Para todo arreglo `A` sobre `E` y todo subconjunto no vacío `S ⊆ E`:
`⋂_{p ∈ S} L_p ≠ ∅` ⟺ `X ∩ ⋂_{p ∈ S} L_p ≠ ∅`,
donde `X` es el complejo de celdas acotadas de `A`.

*Prueba.* El sentido `⇐` es inmediato. Para `⇒`, sea `v ∈ ⋂_{p ∈ S} L_p`. Si `v ∈ X`, terminamos. Si `v ∉ X`, por el Lema 1 de `../arreglos/RESULTADO.md` existe un índice `i ∈ {1, 2, 3}` tal que `i ∉ T_q(v)` para todo `q ∈ E`. Como `v ∈ L_p` (`|T_p(v)| ≥ 2`) para cada `p ∈ S`, resulta `T_p(v) = {1, 2, 3} ∖ {i}` para todo `p ∈ S`, es decir, `v ∈ ρ_i(c_p)` para todo `p ∈ S`. Luego `c_p = v + t_p e_i` con `t_p > 0` para todo `p ∈ S`. Elegí `p* ∈ S` con `t_{p*}` mínimo. Entonces `c_{p*} = c_p − (t_p − t_{p*}) e_i ∈ ρ̄_i(c_p) ⊆ L_p` para todo `p ∈ S`, y `c_{p*} ∈ X` porque `T_{p*}(c_{p*}) = {1, 2, 3}`. Luego `c_{p*} ∈ X ∩ ⋂_{p ∈ S} L_p`. ∎

**Teorema NL.** Sea `A` un arreglo cualquiera de rectas tropicales sobre `E` y sea `N` un espacio lineal simple de rango 3 sobre `E`. Son equivalentes:
1. `Γ_A` certifica `(N, a)` para todo vector de pesos enteros positivos `a ∈ Z_{≥1}^E`.
2. `Φ_A = Φ_N`.
3. Se cumplen dos condiciones geométricas:
   - (i) Para toda recta `L` de `N` con `|L| ≥ 3`, `⋂_{p ∈ L} L_p ≠ ∅`.
   - (ii) Para toda terna no colineal `{p, q, r}` de `N`, `L_p ∩ L_q ∩ L_r = ∅`.

*Prueba.* `(1) ⟺ (2)` es el Teorema B′ y su recíproca (`../arreglos/RESULTADO.md` §3).
Por el Lema N (ii) (`../fano-teoria/RESULTADO.md` §1) y el Lema (*), para todo `∅ ≠ S ⊆ E`:
`Σ_{Q ⊇ S} Φ_A(Q) = [X ∩ ⋂_{p ∈ S} L_p ≠ ∅] = [⋂_{p ∈ S} L_p ≠ ∅]`.
Del lado de `N`, con `Φ_N = Σ_{L recta} [L] − Σ_p (d_p − 1)[{p}]`:
- para `S = {p}`: `Σ_{Q ⊇ {p}} Φ_N(Q) = d_p − (d_p − 1) = 1 = [L_p ≠ ∅]`;
- para `|S| = 2`: todo par está en una única recta de `N`, luego `Σ_{Q ⊇ S} Φ_N(Q) = 1 = [L_p ∩ L_q ≠ ∅]` (Lema N (iv));
- para `|S| ≥ 3`: `Σ_{Q ⊇ S} Φ_N(Q) = 1` si `S` está contenido en una recta de `N` (única pues `|S| ≥ 2`), y `0` en caso contrario.
Por inversión de Möbius en el retículo booleano `2^E ∖ {∅}`, `Φ_A = Φ_N` equivale a que, para todo `|S| ≥ 3`, `⋂_{p ∈ S} L_p ≠ ∅` si y solo si `S` está contenido en una recta de `N`. Esto equivale a (i) y (ii): si `S ⊆ L` entonces `⋂_{p∈S} L_p ⊇ ⋂_{p∈L} L_p ≠ ∅`, y si `S` no está contenido en ninguna recta de `N` entonces `S` contiene una terna no colineal `{p, q, r}` (si toda terna de `S` fuera colineal, fijando `a, b ∈ S`, todo `c ∈ S` estaría en la única recta `ab`), de modo que `⋂_{p∈S} L_p ⊆ L_p ∩ L_q ∩ L_r = ∅`. ∎

## 2. Lema del Rayo Limpio y Lema de Bundles Paralelos

En coordenadas tropicales `P = R^3 / R(1, 1, 1)` (afines `(x, y) = (q_1 − q_3, q_2 − q_3)`), los tres vectores dirección son `e_1 = (1, 0)`, `e_2 = (0, 1)`, `e_3 = (−1, −1)`, y el rayo `ρ_d(c)` sale de `c` en la dirección `−e_d`.

**Lema RL (Rayo Limpio).** Sean `c_u, c_{u'}` distintos con `c_{u'} = c_u − t e_d` (`t > 0`), de modo que `L_u ∩ L_{u'} = ρ̄_d(c_{u'})`. Sea `L_w` una tercera recta, sea `u = c_w − c_{u'} ∈ R^3 / R(1, 1, 1)` y `{j, k} = {1, 2, 3} ∖ {d}`. Entonces:
`L_u ∩ L_{u'} ∩ L_w = ∅` ⟺ `u_j ≠ u_k` y `u_d > min(u_j, u_k)` (es decir, `u_d > u_j` o `u_d > u_k`).

*Prueba.* Un punto `q(s) = c_{u'} − s e_d` (`s ≥ 0`) pertenece a `L_w` si y solo si el máximo de las tres coordenadas de `q(s) − c_w = −u − s e_d` no es único. Las tres coordenadas son `−u_d − s`, `−u_j` y `−u_k`. Al variar `s ∈ [0, ∞)`, `−u_d − s` recorre `(−∞, −u_d]`. No hay empate para ningún `s ≥ 0` si y solo si `−u_j ≠ −u_k` y `−u_d < max(−u_j, −u_k)`, lo que equivale a `u_j ≠ u_k` y `u_d > min(u_j, u_k)`. ∎

En coordenadas afines `(x, y)` (con `z = x − y`):
- `d = 1` (rayo oeste `ρ̄_1(c)`): `y_w ≠ y_c` y (`x_w > x_c` o `z_w > z_c`).
- `d = 2` (rayo sur `ρ̄_2(c)`): `x_w ≠ x_c` y (`y_w > y_c` o `z_w < z_c`).
- `d = 3` (rayo noreste `ρ̄_3(c)`): `z_w ≠ z_c` y (`x_w < x_c` o `y_w < y_c`).

**Corolario BP (Bundles Paralelos).** Dos haces de la misma dirección `d` con ápices extremos `c_1` y `c_2` se evitan mutuamente (`c_2` evita `ρ̄_d(c_1)` y `c_1` evita `ρ̄_d(c_2)`) si y solo si `v = c_2 − c_1` tiene a `v_d` estrictamente como mediana de `{v_1, v_2, v_3}`:
`min(v_j, v_k) < v_d < max(v_j, v_k)`.
En afines:
- `d = 1` (haces oeste): `0 < Δx / Δy < 1` (`Δy ≠ 0`).
- `d = 2` (haces sur): `0 < Δy / Δx < 1` (`Δx ≠ 0`).
- `d = 3` (haces noreste): `Δx` y `Δy` tienen signos opuestos (`Δx · Δy < 0`).

*Prueba.* Aplicar el Lema RL a `v` da `v_d > min(v_j, v_k)`; aplicarlo a `−v` da `−v_d > min(−v_j, −v_k) = −max(v_j, v_k)`, o sea `v_d < max(v_j, v_k)`. Eso fuerza `v_j ≠ v_k`. ∎

## 3. Teorema F3-Largo: bosques de rectas largas con grado ≤ 3 (el triángulo `Δ`)

**Teorema F3-Largo.** Sea `N` un espacio lineal simple de rango 3 cuyo grafo bipartito de incidencia entre puntos y rectas largas (`|L| ≥ 3`) es un **bosque** en el cual cada punto pertenece a **a lo sumo 3 rectas largas** (los tamaños `|L| ≥ 3`, la profundidad, la cantidad de componentes y los puntos aislados son arbitrarios). Entonces existe un arreglo `A` con `Φ_A = Φ_N`, y por lo tanto `h((N, a)*)` es una O-sucesión pura para todo vector de pesos `a`.

*Prueba.*

**Paso 1: el triángulo `S_3`-invariante `Δ`.** Definí
`Δ = { q ∈ P : 2 q_i − q_j − q_k ≥ −2 para todo i ∈ {1, 2, 3} }`.
En afines `(x, y)`:
`Δ = { (x, y) ∈ R^2 : 2x − y ≥ −2,  2y − x ≥ −2,  x + y ≤ 2 }`.
Sus tres vértices son `(−2, −2)`, `(0, 2)` y `(2, 0)`. Sus tres lados abiertos son:
- `E_1 = { 2x − y = −2,  −2 < x < 0 }`, vector tangente `v_1 = (1, 2)`;
- `E_2 = { 2y − x = −2,  −2 < y < 0 }`, vector tangente `v_2 = (2, 1)`;
- `E_3 = { x + y = 2,  0 < x < 2 }`, vector tangente `v_3 = (1, −1)`.

Propiedad clave del triángulo `Δ`: para todo `c ∈ E_d` y todo `q ∈ Δ ∖ {c}` con `φ_d(q) ≠ φ_d(c)`, se cumple `u_d > min(u_j, u_k)` con `u = q − c`.
*Verificación:* si `u_d ≤ u_j` y `u_d ≤ u_k`, sumando resulta `2 u_d − u_j − u_k ≤ 0`. Pero `2 q_d − q_j − q_k ≥ −2 = 2 c_d − c_j − c_k`, luego `2 u_d − u_j − u_k ≥ 0`. Así `u_d = u_j = u_k`, es decir `q = c`. Absurdo.

**Paso 2: las proyecciones `π_d`.** Para cada `d ∈ {1, 2, 3}`, la proyección afín a lo largo de `−e_d` sobre la recta de `E_d` es:
- `π_1(x, y) = ((y − 2)/2, y)`,
- `π_2(x, y) = (x, (x − 2)/2)`,
- `π_3(x, y) = (1 + (x − y)/2, 1 − (x − y)/2)`.
Por simetría `S_3`, si `p ∈ int(Δ) ∪ E_j ∪ E_k` (`j, k ≠ d`), entonces `π_d(p) ∈ E_d` (estrictamente en el lado abierto: para `d = 1`, los únicos puntos de `Δ` con `y = ±2` son los vértices `(0, 2)` y `(−2, −2)`), y `π_d(p) = p − R e_d` con `R > 0`.
Además, las diferenciales satisfacen:
- `D π_d(−e_{d'}) = ±(1/2) v_d` para `d' ≠ d` (con `v_1 = (1, 2)`, `v_2 = (2, 1)`, `v_3 = (1, −1)`).
- `D π_d(v_{d'}) = ±(1/2) v_d` para `d' ≠ d` (cálculo directo: `D π_2(1, 2) = (1, 1/2) = (1/2) v_2`, `D π_3(1, 2) = (−1/2, 1/2) = −(1/2) v_3`, y por simetría `S_3`).
- Para todo `a, b ∈ {1, 2, 3}`, `φ_a(v_b) ≠ 0` (con `φ_1 = y, φ_2 = x, φ_3 = x − y`, los nueve valores están en `{±1, ±2}`).

**Paso 3: parametrización del bosque.** Como cada punto está en `≤ 3` rectas largas y el grafo de incidencia es un bosque, las rectas largas se colorean con `d : ℒ_{≥3} → {1, 2, 3}` de modo que dos rectas con un punto común tengan colores distintos. Fijá una raíz `r_c` en cada componente conexa (incluyendo puntos aislados como componentes triviales). La profundidad de una recta o un punto es su distancia en rectas desde la raíz de su componente (`r_c` tiene profundidad `0`).
Parámetros libres:
- un punto `c_{r_c} ∈ int(Δ)` por cada componente;
- para cada recta `L = {p, w_1, …, w_{k−1}}` de profundidad `h ≥ 1`, padre `p` (profundidad `h − 1`) y dirección `d = d(L)`, números reales `0 < ε_{L, 1} < … < ε_{L, k−1}`.
Posiciones por recursión en `h`:
`c_{w_j} = π_d(c_p) − ε_{L, j} e_d`.
Cada `c_u` es una función afín de los parámetros `(c_{r_c}, {ε})`. Por la regla de la cadena y el Paso 2, si `u = w_j` tiene parámetro `ε = ε_{L, j}`:
- `∂c_u / ∂ε = −e_{d(L)}`;
- para todo descendiente estricto `z` de `u` a distancia `r ≥ 1` en rectas, `∂c_z / ∂ε = ± 2^{−r} v_{d(L_z)} ≠ 0`;
- para todo no descendiente `w` de `u`, `∂c_w / ∂ε = 0`.

**Paso 4: no anulación de formas lineales.**
*(a) Coordenadas `φ_a(c_p) − φ_a(c_q)`.* Sean `p ≠ q` que no están en una misma recta de dirección `a`. Afirmación: `φ_a(c_p) − φ_a(c_q)` no es idénticamente nula.
- Si `p, q` están en componentes distintas, variar `c_{r_c}` mueve solo a `c_p` (en `R^2` o a lo largo de `v_{d_p}`) y `φ_a(v_{d_p}) ≠ 0`.
- En la misma componente, si `q` no es ancestro de `p`, sea `L_q` la recta padre de `q` (`d_q = d(L_q)`). Si `d_q ≠ a`, variar `ε_{L_q, q}` mueve solo `c_q` en `−e_{d_q}` con `φ_a(−e_{d_q}) ≠ 0`. Si `d_q = a`, sea `p'` el padre de `q` en `L_q` (`p' ≠ p` porque `p, q` no comparten una recta de dirección `a`). Si `p'` no es ancestro de `p`, variar el parámetro de `p'` mueve a `q` en `±(1/2) v_a` (`φ_a(v_a) ≠ 0`) sin mover a `p`. Si `p'` sí es ancestro de `p`, entonces `p` desciende de `p'` por una recta hija de dirección `d_1 ≠ a`: variar el parámetro del primer hijo `u` de `p'` rumbo a `p` mueve a `p` (en `−e_{d_1}` si `p = u`, o en `± 2^{−r} v_{d_p}` si `p ≠ u`) con `φ_a ≠ 0`, sin mover a `q`.

*(b) Ternas no colineales `Ψ_ρ(c_p, c_q, c_r)`.* Sea `{p, q, r}` no colineal y `ρ : {p, q, r} → {1, 2, 3}` una biyección. Recordá que mover solo `c_z` en dirección `w` cambia `Ψ_ρ` si y solo si `φ_{ρ(z)}(w) ≠ 0`.
- Si un punto está solo en su componente, mover su raíz cambia `Ψ_ρ` (`φ_{ρ(z)}(v_b) ≠ 0`).
- En la misma componente, sea `μ` el nodo mediano en el árbol bipartito `G`. Al menos dos puntos `z_1, z_2 ∈ {p, q, r}` están estrictamente por debajo de `μ` en subárboles disjuntos. Sea `u_i` el primer nodo punto estrictamente debajo de `μ` rumbo a `z_i`. Si algún `z_i ≠ u_i`, variar `ε_{L_{u_i}, u_i}` mueve solo a `z_i` en `± 2^{−r} v_{d_{z_i}}`, cambiando `Ψ_ρ`. Queda el caso `z_1 = u_1`, `z_2 = u_2`. Variando `ε_{L_{z_i}, z_i}`, `Ψ_ρ` solo puede ser constante si `d(L_{z_1}) = ρ(z_1)` y `d(L_{z_2}) = ρ(z_2)`. Como `ρ(z_1) ≠ ρ(z_2)`, resulta `L_{z_1} ≠ L_{z_2}`, de modo que `μ` es un nodo punto y `L_{z_1}, L_{z_2}` son dos rectas hijas de `μ` de direcciones `d_1 = ρ(z_1)` y `d_2 = ρ(z_2)`.
En este caso excepcional, `c_{z_1} = c_μ − t_1 e_{d_1}` y `c_{z_2} = c_μ − t_2 e_{d_2}` con `t_1, t_2 > 0` (si los `ε` son chicos, `π_{d_i}(c_μ) − c_μ = −R_i e_{d_i}` con `R_i > 0`). Si `L_{z_1}, L_{z_2}, L_{z_3}` concurrieran en el rol `ρ`, tendrían que existir `v` y `τ_1, τ_2, τ_3 > 0` con `c_{z_i} = v + τ_i e_{ρ(z_i)}`. Pero el único punto `v` con `φ_{d_1}(v) = φ_{d_1}(c_{z_1}) = φ_{d_1}(c_μ)` y `φ_{d_2}(v) = φ_{d_2}(c_{z_2}) = φ_{d_2}(c_μ)` es `v = c_μ`, lo que fuerza `τ_1 = −t_1 < 0` y `τ_2 = −t_2 < 0`, imposible. Así, ningún rol `ρ` con `Ψ_ρ ≡ 0` puede realizar una concurrencia positiva.

**Paso 5: elección escalonada de los `ε` y verificación del Teorema NL.**
Elegí primero las raíces `c_{r_c} ∈ int(Δ)` genéricas, y luego por inducción en la profundidad `h = 1, 2, …, D`, elegí los `ε_{L, j}` de profundidad `h` genéricos en `(0, δ_h)` con `1 ≫ δ_1 ≫ δ_2 ≫ … ≫ δ_D > 0`, fuera de todos los hiperplanos `φ_a(c_p) = φ_a(c_q)` (del Paso 4a) y `Ψ_ρ = 0` (para los roles del Paso 4b donde `Ψ_ρ ≢ 0`).

Verificación de las condiciones del Teorema NL:
- *(i) Toda recta larga `L = {p, w_1, …, w_{k−1}}` concurre.* Por construcción `c_{w_j} = c_p − (R_L + ε_{L, j}) e_d` con `R_L > 0` y `0 < ε_{L, 1} < … < ε_{L, k−1}`. Luego `c_{w_{k−1}} ∈ ⋂_{u ∈ L} L_u`.
- *(ii) Ninguna terna no colineal `{a, b, q}` concurre.*
  - Si no hay dos puntos de `{a, b, q}` en una misma recta larga, los tres pares están en PG (por el Paso 4a: ningún `φ_d` coincide). Cualquier concurrencia pediría un rol `ρ` con `Ψ_ρ = 0` y `τ_1, τ_2, τ_3 > 0`, excluido por el Paso 4b.
  - Si dos puntos `a, b` están en una misma recta larga `L` de dirección `d` y profundidad `h` (con padre `p`), entonces `L_a ∩ L_b ⊆ ρ̄_d(c_{w_1})` con `c_{w_1} = π_d(c_p) − ε_{L, 1} e_d`. Hay que verificar el Lema RL para todo `q ∉ L`. Por el Paso 4a, `φ_d(c_q) ≠ φ_d(c_{w_1})`. Queda `u_d > min(u_j, u_k)` con `u = c_q − c_{w_1}`:
    - Si `q` es raíz o aislado (`c_q ∈ int(Δ)`), o está en una recta padre de dirección `d' ≠ d`, al poner `ε = 0` se tiene `c_q^{(0)} ∈ int(Δ) ∪ E_{d'}`, donde `2 q_d − q_j − q_k > −2 + Ω(1)`. Con `δ_1` suficientemente chico, `c_q` y `c_{w_1}` cumplen `u_d > min(u_j, u_k)`.
    - Si `q` pertenece a otra recta larga `L'` de la **misma** dirección `d` y profundidad `h'`, sea `m = min(h, h')`. Las proyecciones `π_d(c_p)` y `π_d(c_{p'})` sobre el lado `E_d` ya difieren en el nivel `m − 1`: si las ramas divergen antes de `m − 1`, un parámetro de profundidad `≤ m − 1` las separa; si una es descendiente de la otra (o divergen en `m − 1` con distinta dirección), los factores de contracción `±2^{−r}` (`r ≥ 1`) frente a `1` las separan ya con los parámetros de profundidad `≤ m − 1`. Así `|φ_j(π_d(c_p)) − φ_j(π_d(c_{p'}))| = Ω(δ_{m−1}) ≫ δ_m ≥ max(ε_{L, 1}, ε_{L', q})`. Como `π_d(c_p)` y `π_d(c_{p'})` están sobre `E_d`, la desigualdad estricta del Paso 1 (`u_d > min(u_j, u_k)`) tiene margen `Ω(δ_{m−1})` y sobrevive al desplazar ambos puntos en `O(δ_m)`.

Por el Teorema NL, `Φ_A = Φ_N`. ∎

## 4. Otras familias infinitas con rectas de tamaño arbitrario

### 4.1 Teorema E-Largo: haces de `t` rectas largas por un punto + genéricos (y Corolario D-Largo)

**Teorema E-Largo.** Sean `t ≥ 2`, tamaños `k_1, …, k_t ≥ 3`, y `g ≥ 0`. Sea `N` el espacio lineal formado por `t` rectas `L_1, …, L_t` de tamaños `k_1, …, k_t` que concurren en un punto `0`, más `g` puntos genéricos `G_1, …, G_g`. Entonces `N` admite un arreglo universal `A` (`Φ_A = Φ_N`).

*Construcción.* Sea `H = max_m k_m + 2`, `S = (t + 2) H + g + 10`, y `M_m = (t + 1 − m) H` para `m = 1, …, t`.
- `c_0 = (0, 0)`.
- Para los `k_m − 1` puntos de `L_m ∖ {0}`: `c_{m, j} = (−S m, M_m + j)` (`j = 1, …, k_m − 1`).
- Para los `g` genéricos: `c_{G_r} = (r · a, Y_0 − r · b)` en una recta de pendiente negativa, con `Y_0 > (t + 2) H + b g` y `a, b > 0` genéricos (por ejemplo `a = 7, b = 3`, o perturbación genérica en el primer cuadrante `x > 0, y > M_1 + H`).

*Prueba por el Teorema NL.*
- *(i)* Para cada `m`, el punto `v_m = (−S m, 0)` está en `ρ_1(c_0)` y en `ρ_2(c_{m, j})` para todo `j`, luego `L_m` concurre.
- *(ii)* Los únicos pares que comparten un rayo son pares `c_{m, j}, c_{m, j'}` dentro de un mismo `L_m`: su intersección es el rayo sur `ρ̄_2(−S m, M_m + min(j, j'))`.
  - Entre dos rectas `L_m` y `L_{m'}` (`m < m'`): `Δx = S(m' − m) > 0` y `0 < Δy = M_m − M_{m'} + j − j' < (t + 1) H < S ≤ Δx`, luego `0 < Δy / Δx < 1`. Por el Corolario BP (`d = 2`), todos los haces sur se evitan mutuamente.
  - Todo genérico `G_r` tiene `x > 0 > −S m` y `y > M_1 + H > M_m + j`, luego evita todo rayo sur `ρ̄_2` (Lema RL, `d = 2`).
  - Par `{0, c_{m, j}}`: están en PG (`Δx = −S m < 0`, `Δy = M_m + j > 0`), su único cruce es `v_m = (−S m, 0)`. Ningún otro punto pasa por `v_m`: los `c_{m', j'}` tienen `x = −S m' ≠ −S m` y `y > 0`; los `G_r` tienen `x > 0` y `y > 0`.
  - Tres puntos en tres rectas distintas `c_{m_1, j_1}, c_{m_2, j_2}, c_{m_3, j_3}` (`m_1 < m_2 < m_3`): para `a < b` vale `x_a > x_b`, `y_a > y_b` y `x_a − y_a > x_b − y_b`, luego `L_a ∩ L_b = (x_b − y_b + y_a, y_a)`. Los tres cruces tienen coordenadas `y` o `x − y` distintas (como `S > H`, `x_b − y_b` es estrictamente decreciente con `m`). No concurren.
  - Con uno o más genéricos `G_r`: los `G_r` en el abierto `x > 0, y > M_1 + H` evitan el número finito de rectas `Ψ_ρ = 0`. ∎

**Corolario D-Largo.** Al borrar `c_0` del arreglo anterior (Lema R), toda unión de `t ≥ 2` rectas disjuntas de tamaños `k_1, …, k_t ≥ 3` más `g ≥ 0` genéricos es realizable universalmente. ∎

### 4.2 Teorema DS-Largo: estrellas dobles de rectas largas

**Teorema DS-Largo.** Sea `N` formado por una recta puente `L_0` de tamaño `k_0 ≥ 3` con dos puntos distinguidos `0, 1 ∈ L_0`, más `t_0` rectas de tamaños arbitrarios `≥ 3` por `0` y `t_1` rectas de tamaños arbitrarios `≥ 3` por `1` (sin otros puntos en común). Entonces `N` es realizable universalmente.

*Construcción.* Fijá `B ≫ S ≫ H` (con `H = max k_i + 2`, por ejemplo `S = (max(t_0, t_1) + 2) H`, `B = 4 S`).
- `c_0 = (B, 0)`, `c_1 = (0, B)`; los otros `k_0 − 2` puntos de `L_0` en `(−j, −j)` (`j = 1, …, k_0 − 2`).
- Recta `idx` (`1 ≤ idx ≤ t_0`) por `0`: con `M_{idx} = (t_0 + 1 − idx) H`, puntos `(B − M_{idx} − j, −S · idx − M_{idx} − j)` (`j = 1, …, k − 1`).
- Recta `idx` (`1 ≤ idx ≤ t_1`) por `1`: con `M'_{idx} = (t_1 + 1 − idx) H`, puntos `(−S · idx − M'_{idx} − j, B − M'_{idx} − j)` (`j = 1, …, k − 1`).

*Prueba por el Teorema NL.* Todos los haces son de dirección `d = 3` (rayos noreste).
- *(i)* `L_0` concurre en `(0, 0)` (rayo oeste de `0`, sur de `1`, noreste de los `(−j, −j)`). La recta `idx` por `0` concurre en `(B, −S · idx)` (rayo sur de `0`, noreste del haz). La recta `idx` por `1` concurre en `(−S · idx, B)` (rayo oeste de `1`, noreste del haz).
- *(ii)* Los extremos de los haces noreste (de los `L_{1, idx}`, `L_0`, y `L_{0, idx}`, en ese orden) tienen `x` estrictamente creciente y `y` estrictamente decreciente (`Δx · Δy < 0`): por el Corolario BP (`d = 3`), todos los haces se evitan mutuamente. Los puntos `c_0 = (B, 0)` y `c_1 = (0, B)` evitan los haces a los que no pertenecen (`y_0 = 0 < B − M' − j` para los de `1`; `x_1 = 0 < B − M − j` para los de `0`). En los pares en PG, ninguna terna no colineal concurre (para `c_0` y un punto de `L_0`, el cruce es `(0, 0)`, que no toca ningún otro haz; para tres haces noreste sobre una curva estrictamente decreciente `x_1 < x_2 < x_3, y_1 > y_2 > y_3`, los cruces son `(x_1, y_2), (x_1, y_3), (x_2, y_3)`, todos distintos; igual al reemplazar por `c_0` o `c_1`, que siguen esa misma monotonía). ∎

### 4.3 Teorema G3: grillas `3 × b`

**Teorema G3.** Para todo `b ≥ 3`, la grilla `3 × b` (3 filas de tamaño `b` y `b` columnas de tamaño 3) es realizable universalmente.

*Prueba.* En el Teorema H de `../arreglos/RESULTADO.md` §7 (haces `A_i = (R, y_i)`, `B_j = (x_j, R)`, `C_k = (g_k − R, −R)` con `R > 3 μ`), tomá `x_j = 4^j`, `y_j = −4^j` y `g_j = 2 · 4^j` para `j = 1, …, b`. Por el Lema 2 de `../puntos-privados/CLASE_C.md` (unicidad de `4^j + 4^i = 2 · 4^k`), la ecuación `x_j − y_i = g_k` tiene por únicas soluciones `i = j = k`. Luego `N^h(X, Y, G)` es exactamente la grilla `3 × b`. (El Teorema NL también verifica directamente el Teorema H sin depender del conteo de celdas de `../arreglos` §7: las tres filas son los tres haces, las `b` columnas concurren en `(x_j, y_j)`, y ningún rayo de un haz toca los otros haces porque `R > 3 μ`.) ∎

### 4.4 Teorema PP-Largo: bosque lineal de rectas largas + ternas con punto privado

**Teorema PP-Largo.** Sea `N` un espacio lineal de rango 3 con un conjunto ordenado de bases `0, 1, …, f − 1` tal que:
- cada recta `L` de tamaño `k ≥ 4` contiene exactamente dos bases **consecutivas** `{a, a + 1}` y `k − 2` puntos privados (es decir, las rectas de tamaño `≥ 4` forman un bosque lineal sobre las bases, con `k − 2` puntos privados en cada una);
- cada terna (`|L| = 3`) contiene dos bases `{a, b}` (`a < b`) y un punto privado.
Entonces `N` es realizable universalmente (`Φ_A = Φ_N`).

*Prueba.* Colocá las bases en `(S_i, −S_i)` con `S_i = 3^i`. Para cada recta `L` sobre `{a, b}` (`a < b`) de tamaño `k ≥ 3`, colocá sus `k − 2` puntos privados en `(S_a − T_{L, r}, −S_b − T_{L, r})` con todos los `T_{L, r} ∈ (0, 1)` distintos y genéricos (fuera de los hiperplanos `Ψ_ρ = 0` no nulos del Lema 5 de `../puntos-privados/RESULTADO.md`).
- *(i)* Toda recta `L` concurre en `(S_a, −S_b)`.
- *(ii)* Los únicos pares que comparten un rayo son pares de cabezas de una misma recta larga `L` sobre `{a, a + 1}`: su intersección está contenida en `ρ̄_3(S_a − T, −S_{a+1} − T)`. Para cualquier base `i ∉ {a, a + 1}`, `u = (S_i − S_a + T, S_{a+1} − S_i + T, 0)` cumple `u_1 < 0` si `i < a` y `u_2 < 0` si `i > a + 1`, luego `min(u_1, u_2) < 0` (Lema RL, `d = 3`). Para cualquier cabeza `h` de otra recta `{c, d} ≠ {a, a + 1}` (`c < d`), `u = (S_c − S_a + T − T_h, S_{a+1} − S_d + T − T_h, 0)`: como es imposible tener `a ≤ c < d ≤ a + 1` con `{c, d} ≠ {a, a + 1}`, o bien `c < a` (`u_1 ≤ −2 + 1 < 0`) o bien `d > a + 1` (`u_2 ≤ −2 + 1 < 0`), de modo que `min(u_1, u_2) < 0`. Además `u_1 − u_2 = S_c + S_d − S_a − S_{a+1} ≠ 0` por el Lema 3 de `../puntos-privados/RESULTADO.md`. Así ninguna recta externa toca `ρ̄_3`. Los demás pares están en PG (Lema 2 de `../puntos-privados/RESULTADO.md`) y el Lema 5 impide ternas no previstas. Por el Teorema NL, `Φ_A = Φ_N`. ∎

## 5. Cierre completo de la clasificación hasta 8 puntos (`4 ≤ m ≤ 8`)

En `RESULTADO.md` §3 habían quedado 4 geometrías abiertas de 8 puntos con rectas de 4 puntos: `8_36`, `8_45`, `8_53` y `8_61`. La búsqueda anterior (`censo_lp.py`) exigía estrellas con al menos dos direcciones en el centro y por eso excluía haces puros de 4 puntos en una sola dirección.

Al incorporar haces puros y las desigualdades del Lema RL directamente en el programa lineal, las 4 geometrías se realizan con ápices enteros exactos (verificadas por `control_nl.py` con `cell_criterion` y con función de Hilbert + pureza en pesos unitarios y 5 vectores de pesos al azar):

- **`8_36`** (`{0,6,7}, {1,2,7}, {1,5,6}, {2,4,6}, {3,4,5,7}`):
  `(501, 165), (169, 166), (2, 167), (−502, −2), (−168, −2), (−167, −2), (1, 501), (−166, −2)`.
  (La recta `{3, 4, 5, 7}` es un haz oeste puro sobre `y = −2`.)
- **`8_45`** (`{0,1,7}, {0,5,6}, {1,4,6}, {2,3,6,7}, {3,4,5}`):
  `(127546, 56386), (91388, 73677), (−115630, 18242), (−91388, 18242), (−18252, 74087), (−35543, 88453), (−73687, 18242), (53244, 18242)`.
  (La recta `{2, 3, 6, 7}` es un haz oeste puro sobre `y = 18242`.)
- **`8_53`** (`{0,3,7}, {0,5,6}, {1,3,6}, {1,4,5}, {2,3,5}, {2,4,6,7}`):
  `(2, −334), (335, −333), (−169, −335), (−165, −332), (−168, −335), (−166, 335), (−167, −335), (−166, −335)`.
  (La recta `{2, 4, 6, 7}` es un haz oeste puro sobre `y = −335`.)
- **`8_61`** (`{0,3,6}, {0,4,5,7}, {1,2,6,7}, {1,3,5}, {2,3,4}`):
  `(−169, −334), (169, −167), (2, −166), (0, 168), (−168, −334), (−167, −334), (2, −165), (−165, −334)`.
  (`{0, 4, 5, 7}` es un haz oeste puro sobre `y = −334`; `{1, 2, 6, 7}` usa el haz sur `{2, 6}` sobre `x = 2`.)

**Resumen exacto del catálogo `catalog3_8.pkl` (`4 ≤ m ≤ 8`, 106 espacios lineales):**

| Puntos | Total | Realizados universalmente | No realizables (probado) | Abiertos |
|---:|---:|---:|---:|---:|
| 4 | 2 | 2 | 0 | **0** |
| 5 | 4 | 4 | 0 | **0** |
| 6 | 9 | 9 | 0 | **0** |
| 7 | 23 | 21 | 2 (`7_14` no-Fano, `7_21` Fano) | **0** |
| 8 | 68 | 61 | 7 (`8_51, 8_54` ⊇ Fano; `8_28, 8_44, 8_52, 8_59` ⊇ no-Fano; `8_60` = `AG(2,3)∖pt`) | **0** |
| **Total** | **106** | **97** | **9** | **0** |

Hasta 8 puntos, un espacio lineal de rango 3 admite realización tropical universal (`Φ_A = Φ_N`) si y solo si admite tipo universal, y si y solo si no contiene a Fano, al no-Fano ni a `AG(2,3) ∖ pt` (`8_60`).

## 6. Qué queda abierto en rectas largas

1. Bosques de rectas largas con puntos de grado `≥ 4` más allá de haces (Teorema E-Largo) y estrellas dobles (Teorema DS-Largo).
2. Grillas `a × b` con `a, b ≥ 4` (primer caso: `4 × 4`).
3. Menores excluidos de 9 puntos para realizabilidad universal sin PG (en PG ya había 13 candidatos fuera de Fano/no-Fano en `../arreglos/RESULTADO.md` §8.3).
4. La Conjetura AR (en particular `(Fano, 2^p)`) y la Conjetura de Stanley para espacios sin realización universal (como Fano y no-Fano con pesos arbitrarios).
