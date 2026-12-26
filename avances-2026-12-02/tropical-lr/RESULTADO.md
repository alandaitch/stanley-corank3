# Arreglos tropicales con un haz: `N = L ∪ R` con todos los pesos y todo `|L|`

Fecha: 3 de diciembre de 2026. Autor: Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.
Carpeta: `avances-2026-12-02/tropical-lr/`.
Referencias:
- `ARR`: `avances-2026-11-29/arreglos/RESULTADO.md` (Teoremas A y B′, Hecho 1, regla del haz).
- `H4R`: `avances-2026-11-30/herramientas/RESULTADO_4.md` (modelo de fichas y lista de clases abiertas de `|N ∖ L| = 5`).
- `CZ3`: `avances-2026-12-02/cubrimiento-z3/RESULTADO.md` (clases de patrones `gp5`, `c3a`, `c3b`).

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| CR | **Lema de cruce**: dos rectas tropicales en posición general se cortan en `(máx b − máx β, máx a + mín β)`, con `β = b − a` | **Probado sin computadora** (tres casos) |
| HZ | **Teorema HZ**: un arreglo de rectas tropicales en posición general más un haz de rectas horizontales cumple `Φ_A = Φ_N`. Vale Stanley para `(N, a)` con todo peso | **Probado sin computadora**, condicional a los Teoremas A y B′ de `ARR` (probados allí) |
| HZ⁺ | **Teorema HZ⁺**: lo mismo sobre un arreglo de base cualquiera con `Φ_{A_0} = Φ_{N_0}`, con alturas que no pasan por ápices | **Probado sin computadora**, condicional a los Teoremas A y B′ de `ARR` |
| ESC | **Corolario escalera**: si `a` y `β` crecen juntos, la condición `(W)` vale para todo conjunto de alturas | **Probado sin computadora** |
| CON | **Corolario cónica**: todo subconjunto finito de una cónica real más una de sus rectas tangentes, con todo peso | **Probado sin computadora** (vía ESC) |
| DR | **Corolario DR**: `N = L_1 ∪ L_2 ∪ {z}`, dos rectas de cualquier tamaño más un punto, con o sin `L_1 ∩ L_2`. Todo peso | **Probado sin computadora** (HZ⁺ en espejo y con cabeza). Sin el punto de intersección ya salía de `ARR` §7 |
| L5T | **Siete clases de `|N ∖ L| = 5`** que estaban abiertas: `gp5` 6; `c3a` 0, 1, 2 y 5; `c3b` 0 y 1. Todo peso, todo `|L|`, con o sin anfitriones | **Probado** (HZ más una realización entera por clase; `chequeo_tabla.py` comprueba en cada fila la posición general, las alturas por CR y la condición `(W)`) |
| NR | Las otras 13 clases abiertas, con todos sus anfitriones presentes, no tienen realización con `R` en posición general y `L` como haz | **Probado por cómputo** (z3 responde `unsat` en el modelo de CR). Con ápices degenerados: solo evidencia (búsqueda en grilla) |
| H3 | Proposición: lo mismo con tres haces (horizontal, vertical y diagonal) | **Evidencia por cómputo** (800 arreglos al azar, 0 fallas). Sin prueba escrita |

**Advertencia sobre "probado sin computadora".** En esta tabla significa: hay una prueba escrita en este texto.
Ningún humano revisó esas pruebas. Revisión por otra IA, al 3 de diciembre:
- Secciones 1, 2 y 3.1 a 3.3 (Lema CR y Teorema HZ): revisadas en [`revision_HZ_A.md`](revision_HZ_A.md). Sin errores matemáticos. Un hueco en la definición de `𝒱`, ya reparado en 3.2, y detalles de redacción, ya aplicados.
- Secciones 3.4, 3.5 y 4 (HZ⁺ y corolarios): revisadas en [`revision_HZ_B.md`](revision_HZ_B.md). Sin errores ni huecos matemáticos. Sus correcciones de redacción están aplicadas. Dos de ellas cambiaban lo afirmado: en L5T faltaba comprobar la posición general de cada fila, y una nota de CON no tenía prueba.
- Las dos revisiones son de lectura y cuentas a mano. Ninguna corrió programas.
El control independiente de §7 comprueba las conclusiones en `4.332` casos concretos. No comprueba las pruebas ni el paso a todo `|L|`.

Lectura corta.
- Un arreglo de rectas tropicales da un ideal de orden puro para **todos** los pesos a la vez (`ARR`).
- El certificado no depende de los pesos. Es un "tipo universal".
- Acá la recta larga `L` es un haz de rectas horizontales. Cada punto de `R` es una recta tropical común.
- El resultado es Stanley en 3 ejes. No es la Conjetura A literal.
- El método no alcanza las geometrías con estructura cíclica. Fano es el primer ejemplo.

---

## 1. Marco

Uso las definiciones de `ARR` §1. Las repito en coordenadas afines `(x, y)`.

- La recta tropical de ápice `c = (a, b)` es `L_c`: el ápice y tres rayos abiertos.
  - Rayo oeste: `{(a − t, b) : t > 0}`.
  - Rayo sur: `{(a, b − t) : t > 0}`.
  - Rayo noreste: `{(a + t, b + t) : t > 0}`.
- Para un ápice `c = (a, b)` escribo `β = b − a`.
- Un arreglo `A` es un conjunto finito `E` con un ápice `c_p` por cada `p ∈ E`.
- `𝒞` es el refinamiento común de los abanicos de las rectas. `X` es el complejo de sus celdas acotadas.
- El soporte de una celda `σ` es `P_σ = {p : σ ⊆ L_p}`.
- `Φ_A = Σ_v [P_v] − Σ_e [P_e]`, sobre los vértices `v` y las aristas `e` de `X`.
- Para un espacio lineal `N`: `Φ_N = Σ_ℓ [ℓ] − Σ_p (d_p − 1)[{p}]`. Las rectas de dos puntos cuentan.
- Dos ápices están en **posición general** (PG) si sus `a` son distintos, sus `b` son distintos y sus `β` son distintos.

Resultados de `ARR` que uso.
- **Teorema A** (`ARR` §2): para todo arreglo, `Γ_A` es un ideal de orden puro de grado `n − 3`. Su numerador sale de `Φ_A`.
- **Teorema B′** (`ARR` §5): si `Φ_A = Φ_N` para un espacio lineal `N`, entonces `Γ_A` certifica `(N, a)` para todo `a`.
- **Hecho 1** (`ARR` §3): dos rectas con ápices en PG se cortan en un solo punto. Ese punto no es un ápice.

**Estructura de las celdas (sin PG).** Sale de la definición de `𝒞`.
- Un punto es un vértice de `𝒞` si es un ápice, o si está sobre dos rayos de direcciones distintas.
- Sea `λ` una **semirrecta de rayos**: la unión de todos los rayos de una misma dirección contenidos en una misma recta afín.
  `λ` empieza en la **cabeza**: el ápice de mayor `x` si los rayos son oeste, el de mayor `y` si son sur, y el de menor `x` si son noreste. Los demás ápices de esa recta afín están sobre `λ`.
  Toda arista de `𝒞` está dentro de alguna semirrecta de rayos (Hecho 0 de `ARR`).
- Las aristas de `𝒞` dentro de `λ` son los tramos abiertos entre vértices consecutivos de `λ`.
  El tramo que sigue al último vértice no es acotado. Los demás tramos son aristas de `X`.
- El soporte del tramo que empieza en el vértice `w` es el conjunto de las rectas con ápice en `λ`, entre la cabeza y `w`, inclusive.

---

## 2. Lema de cruce

**Lema CR.** Sean `c_p = (a_p, b_p)` y `c_q = (a_q, b_q)` en PG, con `a_p < a_q`. El único punto común `v` de `L_p` y `L_q` es:

| Caso | Condición | Punto `v` | Rayo de `p` | Rayo de `q` |
|---|---|---|---|---|
| (i) | `b_p > b_q` | `(a_p, b_q)` | sur | oeste |
| (ii) | `b_p < b_q` y `β_p > β_q` | `(a_p + b_q − b_p, b_q)` | noreste | oeste |
| (iii) | `β_p < β_q` | `(a_q, a_q + β_p)` | noreste | sur |

En los tres casos
$$y(v) = \max(a_p, a_q) + \min(β_p, β_q), \qquad x(v) = \max(b_p, b_q) − \max(β_p, β_q).$$

*Prueba.* Los tres casos cubren todo: si `b_p > b_q`, entonces `β_p > β_q`. Si `β_p < β_q`, entonces `b_p < b_q`.
Caso (i): el punto `(a_p, b_q)` está en el rayo sur de `p` porque `b_q < b_p`. Está en el rayo oeste de `q` porque `a_p < a_q`.
Caso (ii): el punto es `c_p + t(1,1)` con `t = b_q − b_p > 0`. Su abscisa es menor que `a_q` porque `β_p > β_q`. Su altura es `b_q`.
Caso (iii): el punto es `c_p + t(1,1)` con `t = a_q − a_p > 0`. Su altura `a_q + β_p` es menor que `b_q = a_q + β_q`.
Por el Hecho 1 no hay otro punto común. Las dos fórmulas se comprueban caso por caso. ∎

Lectura: una recta horizontal de altura `h` pasa por el cruce de `p` y `q` si y solo si `h = máx a + mín β`.
En los casos (i) y (ii) el cruce está sobre el rayo oeste de `q`, a la altura `b_q` de su ápice.

---

## 3. Teorema HZ

**Datos.**
- `R` es un conjunto finito con ápices `c_r = (a_r, b_r)`, dos a dos en PG.
- `S ⊂ ℝ` es un conjunto finito de alturas. Cada `h ∈ S` da un punto nuevo `u_h`.
- `G_h` es la recta horizontal `y = h`.
- `X` es un número con `X > máx_r a_r + máx(0, máx S − mín_r b_r)`.
- El arreglo `A` tiene los ápices `c_r` y los ápices `(X, h)` para `h ∈ S`. Las rectas de `S` forman un **haz**: sus rayos sur se superponen.

**Condición (W).** Para cada `r ∈ R` con `b_r ∈ S`: a lo sumo un punto del rayo oeste abierto de `r` está en otra recta de `R`.

**El espacio `N`.** Para un punto `v` del plano sea `P(v) = {r ∈ R : v ∈ L_r} ∪ {u_h : h ∈ S, v ∈ G_h}`.
Los puntos de `N` son `R ⊔ {u_h}`. Las rectas de `N` son:
- el conjunto `L = {u_h : h ∈ S}`, si `|S| ≥ 2`;
- los conjuntos `P(v)` con dos elementos o más, que son maximales por inclusión.

**Teorema HZ.** Con los datos de arriba y la condición `(W)`:
1. `N` es un espacio lineal: cada par de puntos está en exactamente una recta.
2. `Φ_A = Φ_N`.
3. Si ninguna recta de `N` contiene todos los puntos, la conjetura de Stanley vale para `(N, a)` con **todo** vector de pesos `a`.
   El ideal puro es `Γ_A`. No depende de la geometría fuera del arreglo.

El punto 3 sale de 1, 2 y del Teorema B′ de `ARR`. Pruebo 1 y 2.

### 3.1 Pares de rectas del arreglo

- **Par `(r, q)` de `R`.** Un solo punto común (Hecho 1). Lo da el Lema CR. Su abscisa es a lo sumo `máx(a_r, a_q)`, que es menor que `X`.
- **Par `(u_h, r)` con `h ≠ b_r`.** Los ápices `(X, h)` y `c_r` están en PG: `X > a_r`, `h ≠ b_r` y `X − h > a_r − b_r` por la elección de `X`.
  Hay un solo punto común. Es el único punto de `G_h ∩ L_r`:
  - si `h < b_r`, es `(a_r, h)`, sobre el rayo sur de `r`;
  - si `h > b_r`, es `(a_r + h − b_r, h)`, sobre el rayo noreste de `r`. Su abscisa es menor que `X`.
- **Par `(u_h, r)` con `h = b_r`.** El conjunto común es el rayo oeste cerrado de `r`: el ápice `c_r` y su rayo oeste.
  Razón: el rayo oeste de `u_h` es `{y = b_r, x < X}` y contiene ese rayo. El rayo sur de `u_h` está en `x = X`; ahí `L_r` solo tiene el punto `(X, b_r + X − a_r)`, que está más arriba. Los rayos noreste son paralelos y distintos.
- **Par `(u_h, u_{h'})`.** El conjunto común es `{(X, y) : y ≤ mín(h, h')}`.
- **Ningún rayo de `R` toca la semirrecta `{(X, y) : y ≤ máx S}`.** Los rayos oeste y sur de `r` tienen `x ≤ a_r < X`. El rayo noreste pasa por `x = X` a la altura `b_r + X − a_r > máx S`.

Consecuencia: todo punto `v` con `|P(v)| ≥ 2` tiene abscisa menor que `X`, y ahí `L_{u_h}` coincide con `G_h`.
Entonces `P(v)` es el soporte de `v` en el arreglo `A`.

### 3.2 `N` es un espacio lineal

- `u_h, u_{h'}`: están en `L`. Dos rectas horizontales distintas no se cortan. Ningún `P(v)` contiene a los dos.
- `u_h, r` con `h ≠ b_r`: el único `v` con `u_h, r ∈ P(v)` es su punto común.
- `u_h, r` con `h = b_r`: los `v` con `u_h, r ∈ P(v)` son los puntos del rayo oeste cerrado de `r`.
  Fuera de los cruces con otras rectas de `R`, `P(v) = {u_h, r}`.
  Por `(W)` hay a lo sumo un cruce `v*`. Si existe, `P(v*)` contiene a `{u_h, r}` y es el único maximal. Si no existe, el único maximal es `{u_h, r}`.
- `r, q`: el único `v` con `r, q ∈ P(v)` es su cruce.

En todos los casos hay exactamente una recta de `N` por el par. ∎

Llamo `𝒱` al conjunto de los **vértices** `v` de `𝒞` con `P(v)` maximal y `|P(v)| ≥ 2`.
Cada recta de `N` distinta de `L` es `P(v)` para exactamente un `v ∈ 𝒱`:
- si la recta contiene dos rectas del arreglo con un solo punto común, ese punto es un vértice y es el único posible;
- si la recta es `{u_h, r}` con `h = b_r` y sin cruces sobre el rayo oeste de `r`, su único vértice es el ápice `c_r`. Los demás puntos de ese rayo no son vértices.

Corrección del 3 de diciembre. La primera versión definía `𝒱` con puntos del plano y decía que dos puntos distintos dan conjuntos maximales distintos.
Eso es falso: en el segundo caso, todos los puntos del rayo oeste de `r` tienen `P(v) = {u_h, r}`. La revisión de `revision_HZ_A.md` lo detectó.

### 3.3 Cuenta de `Φ_A`

Para `r ∈ R` sea `ε_r = 1` si `b_r ∈ S`, y `ε_r = 0` si no.
Si `ε_r = 1`, sea `ω_r ∈ {0, 1}` la cantidad de cruces sobre el rayo oeste abierto de `r` (condición `(W)`), y sea `u(r) = u_{b_r}`.

**Vértices de `X`.**
- Ápices del haz. Ordená `S` como `h_1 > h_2 > … > h_K`. El ápice `(X, h_i)` tiene soporte `{u_{h_1}, …, u_{h_i}}`.
- Ápices de `R`. El soporte de `c_r` es `{r}` si `ε_r = 0`, y `{u(r), r}` si `ε_r = 1`.
- Los demás vértices son puntos `v` con `|P(v)| ≥ 2` que no son ápices. Todos están en `𝒱`.
- El ápice `c_r` con `ε_r = 1` está en `𝒱` si y solo si `ω_r = 0`.

**Aristas de `X`.**
- Semirrecta sur del haz, sobre `x = X`: sus vértices son los ápices del haz. Los tramos `[(X, h_i), (X, h_{i+1})]` tienen soporte `{u_{h_1}, …, u_{h_i}}`, para `1 ≤ i ≤ K − 1`.
- Rayos noreste del haz: no tienen vértices. No aportan aristas.
- Semirrecta oeste de `u_h`, con `h ∉ {b_r}`: tiene `t_h` vértices además del ápice, uno por cada recta de `N` por `u_h` distinta de `L`. Aporta `t_h` aristas de soporte `{u_h}`.
- Semirrecta oeste de `u_h`, con `h = b_r`: contiene el ápice `c_r`. Sean `i − 1` los vértices anteriores a `c_r`.
  Aporta `i` aristas de soporte `{u_h}` y `ω_r` aristas de soporte `{u_h, r}`.
  Las rectas de `N` por `u_h` distintas de `L` son: una por cada vértice anterior a `c_r`, y la recta por `u_h` y `r`. Son `i`.
- Rayos sur y noreste de `r`: cada vértice sobre ellos da una recta de `N` por `r`, y una arista de soporte `{r}`.
- Rayo oeste de `r` con `ε_r = 0`: igual.
- Por qué "cada vértice da una recta por `r`": un vértice `v` de esos rayos tiene `|P(v)| ≥ 2`, y es el único punto común de `r` con cada otra recta de `P(v)`. Luego `P(v)` es maximal.
  Al revés, una recta de `N` por `r` es `P(v)` con `v ∈ L_r`. Si no contiene a `u(r)`, `v` no está en el rayo oeste cerrado de `r` cuando `ε_r = 1`.
- Rayo oeste de `r` con `ε_r = 1`: está dentro de la semirrecta oeste de `u(r)`. Ya se contó.

**Suma.** Sea `d_p` la cantidad de rectas de `N` por `p`.
- Haz: `Σ_{i=1}^{K} [u_{h_1} … u_{h_i}] − Σ_{i=1}^{K−1} [u_{h_1} … u_{h_i}] = [L]`. Si `K = 1`, queda `[{u_{h_1}}]`.
- Punto `u_h`: las aristas de soporte `{u_h}` sobre su semirrecta oeste son `d_{u_h} − 1` si `K ≥ 2`, y `d_{u_h}` si `K = 1`. La arista sur de soporte `{u_{h_1}}` ya está en la cuenta del haz. En los dos casos el total es `−(d_{u_h} − 1)[{u_h}]`.
- Punto `r` con `ε_r = 0`: el ápice da `+[{r}]` y los tres rayos dan `−d_r [{r}]`.
- Punto `r` con `ε_r = 1`: los rayos sur y noreste dan `−(d_r − 1)[{r}]`, porque la recta por `u(r)` y `r` no usa esos rayos.
  El ápice da `+[{u(r), r}]`. Si `ω_r = 1`, la arista de soporte `{u(r), r}` lo cancela. Si `ω_r = 0`, ese término es la recta `{u(r), r}` de `N`.
- Vértices de `𝒱` que no son ápices: `Σ [P(v)]`. Con los ápices `c_r` de `ε_r = 1` y `ω_r = 0`, ya contados arriba, la suma completa es `Σ_{v ∈ 𝒱} [P(v)]`.

Total: `Φ_A = [L] + Σ_{v ∈ 𝒱} [P(v)] − Σ_p (d_p − 1)[{p}] = Φ_N`. Con `K ≤ 1` no hay término `[L]` y la cuenta es la misma. ∎

### 3.4 Teorema HZ⁺: base cualquiera

El Teorema HZ pide que `R` esté en PG. La versión siguiente admite cualquier arreglo de base, con rayos superpuestos.
A cambio pide alturas estrictas: ninguna recta horizontal pasa por un ápice.

**Datos.** `A_0` es un arreglo cualquiera sobre `R`, con ápices `c_r = (a_r, b_r)`. `N_0` es un espacio lineal sobre `R` (cada par de puntos en exactamente una recta) con `Φ_{A_0} = Φ_{N_0}`, y sus rectas son soportes de puntos de `A_0`.
La identidad formal sola no alcanza: la prueba usa que `N_0` es espacio lineal. El rango 3 solo hace falta al final, para aplicar B′. Un punto solo cuenta como espacio lineal.
`S` es un conjunto finito de alturas y `X` es grande, como en la sección 3. `A` es `A_0` más el haz.
Para un punto `v` sea `P_0(v) = {r : v ∈ L_r}`.
Un **impacto** es un par `(h, v)` con `h ∈ S` y `v ∈ G_h ∩ ⋃_r L_r`.

**Hipótesis.**
- (H1) `h ≠ b_r` para todo `h ∈ S` y todo `r`.
- (H2) En cada impacto, `P_0(v)` tiene un solo punto o es una recta de `N_0`.
- (H3) Cada recta `ℓ` de `N_0` es `P_0(v)` en a lo sumo un impacto.

**El espacio `N`.** Puntos: `R ⊔ {u_h}`. Rectas: `L` si `|S| ≥ 2`; `ℓ ∪ {u_h}` si `ℓ = P_0(v)` en un impacto `(h, v)`; las demás rectas de `N_0`; y `{u_h, r}` por cada impacto con `P_0(v) = {r}`.

**Teorema HZ⁺.** Con (H1), (H2) y (H3): `N` es un espacio lineal y `Φ_A = Φ_N`. Luego Stanley vale para `(N, a)` con todo peso, si `N` tiene rango 3.

*Prueba.* Por (H1), `G_h` no toca rayos oeste ni ápices de `A_0`. Corta cada `L_r` en un solo punto: sobre el rayo sur si `h < b_r`, sobre el rayo noreste si `h > b_r`.
*Fórmula incremental.* Sea `t_h` la cantidad de puntos distintos de `G_h ∩ ⋃_r L_r`. Vale
$$Φ_A = Φ_{A_0} + [L] + \sum_{(h,v)} \big([P_0(v) ∪ \{u_h\}] − [P_0(v)]\big) − \sum_h t_h [\{u_h\}]. \tag{★}$$
Razón, impacto por impacto.
- Si `v` es un vértice de `A_0`, su soporte pasa de `P_0(v)` a `P_0(v) ∪ {u_h}`.
- Si `v` está dentro de una arista acotada de `A_0`, de soporte `Q = P_0(v)`: aparece un vértice de soporte `Q ∪ {u_h}` y la arista se parte en dos. Hay una arista más de soporte `Q`.
- Si `v` está dentro de un tramo no acotado de soporte `Q`: aparece el vértice, y el tramo entre el vértice anterior y `v` pasa a ser una arista acotada de soporte `Q`.
- En los tres casos el cambio es `[P_0(v) ∪ {u_h}] − [P_0(v)]`.
- La semirrecta oeste de `u_h` tiene `t_h` vértices y aporta `t_h` aristas de soporte `{u_h}`. El haz aporta `[L]`, como en 3.3.
- Ningún otro vértice ni arista cambia. Razones: los rayos de `A_0` no tocan la semirrecta sur del haz; los rayos noreste del haz no tocan `A_0`, porque a la derecha de `x = X` solo hay rayos noreste, paralelos y distintos; todo vértice de `A_0` tiene abscisa `≤ máx a_r < X`; las aristas oeste del haz tienen soporte `{u_h}` por (H1).
- Varios impactos sobre una misma arista o un mismo tramo suman los mismos términos, uno por impacto.
- La cota de `X` de la sección 3 no usa posición general. Con `K = 1`, `[L]` se lee `[{u_{h_1}}]`.

*Espacio lineal.* El par `(u_h, r)` está en la recta del único impacto de `G_h` sobre `L_r`: si `r ∈ P_0(v')` con `v' ∈ G_h`, entonces `v'` es ese punto. Impactos distintos dan rectas distintas, por (H3) y porque `G_h` corta a cada `L_r` una sola vez. El par `(r, q)` está en la recta de `N_0`, quizás extendida. El par `(u_h, u_{h'})` está solo en `L`, por (H3).
*Suma.* En (★), un impacto con `P_0(v) = {r}` da `[{u_h, r}] − [{r}]`: una recta nueva de dos puntos por `r`. Un impacto con `P_0(v) = ℓ` cambia `[ℓ]` por `[ℓ ∪ {u_h}]`.
Las rectas por `u_h` son `L` y una por cada punto de impacto: `d_{u_h} − 1 = t_h`. Sumando: `Φ_A = Φ_N`. ∎

Notas.
- Quitar alturas de `S` conserva (H1), (H2) y (H3).
- Una altura **libre** es un `h` que cumple (H1) y cuyos impactos tienen todos `|P_0(v)| = 1`. Agregar alturas libres conserva las hipótesis.
- Si `A_0` está en PG, toda recta de `N_0` es el soporte de un solo punto. Entonces (H2) y (H3) valen siempre, y HZ⁺ es el caso de HZ sin alturas de ápices.
- Un haz de `R` en dirección sur es una recta de `N_0` cuyo soporte aparece en todo el tramo final. (H3) deja pasar una sola recta horizontal por ese tramo.

### 3.5 Dos variantes: espejo y cabeza

**Espejo.** La reflexión `(x, y) ↦ (y, x)` lleva rectas tropicales a rectas tropicales, celdas acotadas a celdas acotadas, y conserva `Φ`. Cambia el rayo oeste por el rayo sur y deja fijo el rayo noreste.
Entonces el Teorema HZ⁺ vale también para un **haz vertical**: ápices `(ξ, Y)` con `Y` grande, rectas `x = ξ`, y las hipótesis reflejadas.
La hipótesis (H1) reflejada pide `ξ ≠ a_r` para todo `r`. La cota reflejada es `Y > máx_r b_r + máx(0, máx ξ − mín_r a_r)`.

**Cabeza.** Sea `o` una recta de `A_0` con ápice `(X, Y_o)`. El haz horizontal puede colgar de `o`: sus ápices son `(X, h)` con `h < Y_o`.
Hipótesis extra:
- (H0) Todo ápice de `A_0` tiene abscisa `≤ X`. Además `X` es mayor que la abscisa de todo punto de `G_h ∩ L_r` con `r ≠ o`. Ningún vértice de `A_0` está sobre el rayo sur de `o` a una altura `≤ máx S`.

Lectura de (H0): a la derecha de `x = X` solo hay rayos noreste, todos paralelos. Los rayos noreste del haz no crean vértices.

Con (H0), (H1), (H2) y (H3) (los impactos se cuentan sobre las rectas `r ≠ o`), la recta nueva de `N` es `L = {o} ∪ {u_h}` y vale `Φ_A = Φ_N`.

*Prueba del cambio.* La semirrecta sur de `o` contiene ahora los ápices del haz, debajo de todos sus vértices viejos.
El ápice `(X, h_i)` tiene soporte `{o, u_{h_1}, …, u_{h_i}}`. El tramo que llega a `(X, h_1)` tiene soporte `{o}` y pasa a ser acotado.
El tramo entre `(X, h_i)` y `(X, h_{i+1})` tiene soporte `{o, u_{h_1}, …, u_{h_i}}`.
La suma es telescópica: da `[{o} ∪ {u_h}] − [{o}]`. En `Φ_N` aparece la recta nueva `L` y el punto `o` gana una recta: es el mismo cambio.
El resto de la cuenta es la de 3.4. El par `(o, u_h)` solo está en `L`: el rayo sur de `o` está en `x = X` y contiene al ápice de `u_h`; el rayo oeste de `o` está a la altura `Y_o`; los rayos noreste son paralelos.
Por (H0), `o` es la única recta de `A_0` con ápice en `x = X` por encima del haz. La tercera cláusula de (H0) sale de la segunda cuando `S` no es vacío. ∎

---

## 4. Corolarios

### 4.1 Escalera

**Corolario ESC.** Suponé `a_1 < … < a_k` y `β_1 < … < β_k`. Entonces los ápices están en PG (`b = a + β` también crece) y:
- todos los cruces son del caso (iii): `v_{pq} = (a_q, a_q + β_p)` para `p < q`;
- ningún rayo oeste contiene cruces. La condición `(W)` vale para todo `S`;
- `R` está en posición general como matroide: los cruces de pares distintos son puntos distintos;
- la recta `{p, q}` de `R` contiene a `u_h` si y solo si `h = a_q + β_p`;
- si `h = a_r + β_r`, la recta por `u_h` y `r` es `{u_h, r}`.

Por el Teorema HZ, Stanley vale para `N` con todo peso y todo `S`.

*Prueba.* Para `p < q` vale `β_p < β_q`: caso (iii) del Lema CR. Dos pares distintos `(p, q)` y `(p', q')` dan puntos distintos, porque `a_q` y `β_p` determinan el par. ∎

Lectura: las fusiones son las coincidencias entre las sumas ordenadas `a_q + β_p`, con `p < q`.
Una fusión `{p,q | r,s}` con `p < r` pide `s < q`: los dos pares están **anidados**.

### 4.2 Cónica más tangente

**Corolario CON.** Sea `𝒬` una cónica no degenerada del plano proyectivo real, con puntos reales, y sea `T` una recta tangente a `𝒬`.
Sea `N` un subconjunto finito de `𝒬 ∪ T` que no está contenido en una recta, con la matroide de dependencia lineal.
Entonces la conjetura de Stanley vale para `(N, a)` con todo vector de pesos.

*Prueba.* Un cambio proyectivo lleva `(𝒬, T)` a la parábola `y = x^2` y la recta del infinito.
Los puntos de la parábola son `P_t = (t, t^2)`. Los puntos del infinito son las pendientes `U_s`, más el punto `O` del eje. `O` es el punto de tangencia: está en `𝒬` y en `T`. Las verticales dan las rectas de dos puntos `{P_t, O}`.
La cuerda `P_t P_{t'}` tiene pendiente `t + t'`. La tangente en `P_t` tiene pendiente `2t`.
Entonces las rectas de `N` son: la recta del infinito; `{P_t, P_{t'}, U_s}` si `t + t' = s`; `{P_t, P_{t'}}` si esa pendiente no está; y los pares restantes.
Tomá los ápices `c_t = (t, 2t)`, es decir `a = β = t`. Es una escalera.
Tomá `S` = las pendientes de `N`, más una altura genérica para `O` si `O ∈ N`.
El Corolario ESC da exactamente las rectas de `N`: `u_s ∈ {P_t, P_{t'}}` si y solo si `s = t' + t`, y `{u_{2t}, P_t}` es una recta de dos puntos. ∎

Notas.
- El corolario cubre geometrías con rectas largas y muchas rectas de 3 puntos por un mismo punto.
  Ejemplo: `t ∈ {1, …, k}` y todas las pendientes `3, …, 2k − 1`. Tiene `3k − 3` puntos.
- Creo que vale igual sobre todo cuerpo ordenado. No lo probé acá: no lo cuentes como probado.
- En `PG(2, p)` cubre los subconjuntos sin "vuelta": parámetros `t ∈ {0, …, (p−1)/2}`, donde las sumas no pasan de `p − 1`.
- Con una recta secante o exterior aparece una suma cíclica. El método no la cubre (sección 6).

### 4.3 Dos rectas más un punto

**Corolario DR.** Sea `N = L_1 ∪ L_2 ∪ {z}` una matroide simple de rango 3: dos rectas de cualquier tamaño y un punto `z` fuera de ellas.
El punto `o = L_1 ∩ L_2` puede estar o no en `N`. Entonces la conjetura de Stanley vale para `(N, a)` con todo vector de pesos.

*Prueba.* Las rectas por `z` cortan a `L_1` y a `L_2` en a lo sumo un punto cada una. Los pares que comparten recta con `z` se llaman emparejados.
Numerá los pares emparejados `i = 1, …, m`. Arreglo:
- `z` tiene ápice `(0, 0)`;
- el punto de `L_2` del par `i` es la recta vertical `x = i`. Los puntos sin pareja de `L_2 ∖ o` son verticales con `x = −1, −2, …`;
- el punto de `L_1` del par `i` es la recta horizontal `y = i`. Los puntos sin pareja de `L_1 ∖ o` son horizontales con `y = −1, −2, …`;
- si `o ∈ N`, su ápice es la esquina `(X, Y)`, con `X > m` e `Y > X`. Los ápices de las verticales son `(ξ, Y)`. La recta por `z` y `o` es el par `{z, o}`.

Paso 1: la base es `{z}`. Vale `Φ = [{z}]`, que es la suma formal de un punto solo.
Paso 2: agregá el haz vertical, con `o` como una vertical más de abscisa `X`. Cada vertical corta a `L_z` en un punto: `(ξ, 0)` si `ξ < 0`, `(ξ, ξ)` si `ξ > 0`. Todos los impactos tienen un solo punto. Vale HZ⁺ en espejo.
Paso 3: agregá el haz horizontal, colgado de `o` si `o ∈ N` (variante con cabeza), o suelto si no.
El único vértice viejo sobre el rayo sur de `o` es su cruce con `z`, en `(X, X)`. Está arriba de todas las alturas: vale (H0).
La horizontal `y = h` corta a `L_z` en `(0, h)` si `h < 0` y en `(h, h)` si `h > 0`. Corta a la vertical `x = ξ` en `(ξ, h)`.
El impacto en `(i, i)` tiene `P_0 = {z, x = i}`, que es una recta de dos puntos del paso 2. Solo la horizontal `y = i` pasa por ahí. Los demás impactos tienen un solo punto.
Valen (H1), (H2) y (H3). Las rectas de `N` que salen son `L_1`, `L_2`, las ternas emparejadas y los pares. Es la matroide pedida. ∎

Antecedentes en este repositorio.
- Sin el punto `o`, el caso sale del Teorema H de `ARR` §7 (redes con haces, "probado salvo detalles"), con `G = {0}`.
- `H3R` prueba la Conjetura A literal (1 eje) cuando `|L_2 ∖ L_1| ≤ 4`. El Corolario DR no da pilas en 1 eje.
- Lo nuevo acá es el caso con `o`, para todo tamaño, y una prueba completa por HZ⁺.

Control: `prueba_dos_rectas.py`. `395` arreglos al azar con `Φ_A = Φ_N` exacto, `79` ideales puros con el vector `h` correcto, `0` fallas.

### 4.4 Siete clases de `|N ∖ L| = 5`

`H4R` §7 dejó 20 clases abiertas de `|N ∖ L| = 5`. Uso los nombres de `CZ3`: `gp5` (posición general), `c3a` (una terna colineal en `R`) y `c3b` (dos ternas con un punto común).

**Teorema L5T.** Sea `N = L ∪ R` con `|R| = 5` en una de estas clases: `gp5` 6; `c3a` 0, 1, 2, 5; `c3b` 0, 1.
Entonces Stanley vale para `(N, a)` con todo peso, todo `|L|` y cualquier subconjunto de anfitriones presentes.

*Prueba.* La tabla de la sección 5 da ápices enteros para `R`, en posición general. Las alturas de los cruces salen del Lema CR.
`chequeo_tabla.py` comprueba esto fila por fila: posición general, alturas, concurrencia de las ternas, cruces distintos y `(W)`. Registro: `chequeo_tabla.log`, 13 filas, 0 fallas.
Dos rectas de `R` tienen la misma altura si y solo si comparten anfitrión en la clase. Las alturas de grupos distintos son distintas.
Eso da `(W)`: dos cruces sobre el rayo oeste de `r` tendrían la misma altura `b_r`. Serían dos rectas distintas por `r` con el mismo anfitrión, y dos rectas por un punto no comparten anfitrión.
Acá "anfitrión" es el punto de `L` de una recta de `R`, esté o no en una fusión. Una altura genérica es una distinta de toda altura de cruce y de toda altura de ápice.
Tomá `S` = las alturas de los anfitriones presentes, más una altura genérica por cada punto libre de `L`.
Quitar alturas de `S` conserva `(W)`. El Teorema HZ da el resultado. ∎

Con el modelo de fichas (`H4R`) quedaban cubiertas las clases `gp5` 0 a 3. Las siete clases de arriba son nuevas.
Quedan abiertas 13 clases: `gp5` 4, 5, 7, 8, 9, 10; `c3a` 3, 4, 6, 7, 8, 9; `c3b` 2.

---

## 5. Tabla de realizaciones

Archivo: `tabla_realizaciones.json`. Columnas: clase, fusiones, ápices `(a, b)` de los puntos `0, 1, …` de `R`, y altura del cruce de cada recta de `R`.

| Clase | Fusiones | Ápices | Recta:altura |
|---|---|---|---|
| `gp4` 0 | ninguna | `(3,3) (2,0) (4,5) (0,2)` | `01:1 02:4 03:3 12:2 13:0 23:5` |
| `gp4` 1 | 01\|23 | `(4,4) (2,0) (3,2) (1,3)` | `01:2 02:3 03:4 12:1 13:0 23:2` |
| `k1` 0 | ninguna | `(2,3) (1,0) (3,1) (4,4)` | `012:1 03:4 13:3 23:2` |
| `gp5` 0 | ninguna | `(6,0) (8,7) (9,9) (0,1) (7,4)` | `01:2 02:3 03:0 04:1 12:8 13:7 14:5 23:9 24:6 34:4` |
| `gp5` 1 | 01\|23 | `(5,6) (3,0) (2,1) (4,2) (8,8)` | `01:2 02:4 03:3 04:8 12:0 13:1 14:5 23:2 24:7 34:6` |
| `gp5` 3 | 02\|14, 01\|23 | `(6,5) (5,2) (4,0) (7,7) (0,1)` | `01:3 02:2 03:6 04:5 12:1 13:4 14:2 23:3 24:0 34:7` |
| **`gp5` 6** | 01\|23, 02\|14, 03\|24 | `(5,4) (3,0) (4,2) (1,5) (6,6)` | `01:2 02:3 03:4 04:5 12:1 13:0 14:3 23:2 24:4 34:6` |
| **`c3a` 0** | ninguna | `(3,6) (4,4) (0,1) (2,0) (5,7)` | `012:4 03:1 04:7 13:2 14:5 23:0 24:6 34:3` |
| **`c3a` 1** | 012\|34 | `(2,5) (3,3) (0,1) (1,0) (4,6)` | `012:3 03:1 04:6 13:2 14:4 23:0 24:5 34:3` |
| **`c3a` 2** | 03\|14 | `(7,6) (6,7) (1,1) (3,0) (4,2)` | `012:6 03:4 04:5 13:3 14:4 23:0 24:2 34:1` |
| **`c3a` 5** | 03\|14, 04\|23 | `(0,0) (2,1) (1,5) (3,4) (4,6)` | `012:1 03:3 04:4 13:2 14:3 23:4 24:6 34:5` |
| **`c3b` 0** | ninguna | `(3,4) (4,1) (2,0) (7,6) (5,7)` | `012:1 034:6 13:4 14:2 23:5 24:3` |
| **`c3b` 1** | 13\|24 | `(3,3) (2,0) (4,1) (5,6) (6,5)` | `012:1 034:5 13:3 14:4 23:2 24:3` |

Las clases en negrita son las siete nuevas. Las otras ya estaban probadas; sirven de control.
En una terna de `R`, las tres rectas tropicales pasan por un mismo punto. El Lema CR da el mismo punto para los tres pares.

---

## 6. Límites

**Clases sin realización.** `realizar_lr.py` plantea a z3 el modelo exacto del Lema CR: ápices reales en PG, igualdades de puntos para las ternas, alturas iguales dentro de cada grupo y distintas entre grupos.
z3 responde `unsat` para las 13 clases abiertas y para estas clases ya probadas por otros métodos: `gp4` 2 y 3, `gp5` 2, y `c4`.
- `gp4` 3 es el plano de Fano más puntos libres. `ARR` ya prueba que Fano no es realizable.
- `gp4` 2 es el **paralelogramo**: dos fusiones sobre los mismos cuatro puntos. Corresponde a la suma en `Z_4`.
- `gp5` 10 es el **pentágono regular**: cinco fusiones. Corresponde a la suma en `Z_5`.
- `c4` pide cuatro rectas tropicales por un punto. En PG pasan a lo sumo tres. Haría falta un segundo haz.

**Por qué falla el paralelogramo.** Tomá el paralelogramo `{0,1,2,3}` con `A` sobre `01` y `23`, `B` sobre `02` y `13`, y `C` sobre `03`.
Los siete puntos `0, 1, 2, 3, A, B, C` tienen las rectas `01A`, `23A`, `02B`, `13B`, `03C` y `ABC`. Es el plano de Fano menos una recta: el plano **no-Fano**.
`ARR` prueba que no-Fano no tiene tipo universal. Entonces no hay certificado independiente de los pesos para esa subgeometría.
Las clases `gp5` 4, 5 y 8, `c3a` 3, 4, 6 y otras, y `c3b` 2 contienen un paralelogramo con un tercer anfitrión.
Lectura: en esas clases la dependencia de los pesos no es un defecto del método. Es obligatoria.

**Ápices degenerados.** `buscar_lr.py` recorre todos los conjuntos de ápices de `R` en una grilla, sin pedir PG, y agrega una recta horizontal por cada altura de cruce.
Con 4 puntos en la grilla de `7 × 7` salen solo `gp4` 0, `gp4` 1 y `k1`. El paralelogramo no sale.
Con 5 puntos en la grilla de `6 × 6` (`busqueda_G5_k5.log`) y en una parte de la grilla de `8 × 8` (`busqueda_G7_k5.log`, cortada a mano): ninguna de las 13 clases abiertas aparece. Sí aparece `c4`, con tres ápices alineados.
Es evidencia, no prueba.

**Haz doblado.** `realizar_doblado.py` prueba otra forma del haz: ápices sobre una pared horizontal, con puntos de `R` arriba y abajo de la pared.
Con alturas estrictas no realiza ninguna clase nueva. Las 13 clases abiertas siguen `unsat`.

**Tres haces.** `prueba_tres_haces.py` agrega a la vez rectas horizontales, verticales y diagonales a un arreglo en PG.
Condición usada: por cada ápice de `R` pasa a lo sumo una recta de clase, y un rayo superpuesto tiene a lo sumo un vértice.
En 800 arreglos al azar, `Φ_A` es la suma formal de un espacio lineal en los 400 que cumplen la condición. Los 64 ideales armados son puros y tienen el vector `h` correcto.
La prueba sería la misma cuenta de la sección 3. No la escribí.

**Qué no da este método.**
- No da pilas en 1 eje. No dice nada sobre la Conjetura A literal.
- No cubre ninguna geometría sin tipo universal. Fano y no-Fano quedan fuera (`ARR`).
- No cierra el Teorema L5: quedan 13 clases. Todas necesitan certificados que dependen de los pesos.

---

## 7. Controles

- `verificar_clases.py` (usa `arreglo.py` de `ARR`): para las 13 clases de la tabla, todos los subconjuntos de anfitriones, con 0, 1 y 2 puntos libres.
  `7.998` arreglos con `Φ_A = Φ_N` exacto. `173` ideales `Γ_A` armados: puros y con el vector `h` de `(N, a)`. `0` fallas.
- `prueba_parabola.py`: 63 casos de parábola con pendientes al azar, incluidas pendientes de tangentes. `0` fallas.
- `control_tropical_lr.py` y `control_tropical_lr.log`: control independiente. Lo escribió un agente separado, sin leer los programas de esta carpeta ni `arreglo.py`.
  Arma `Γ_A` desde los tipos estrictos de las regiones acotadas y lo compara con el vector `h` de la matroide afirmada.
  - 13 clases de la tabla: `3.380` instancias (subconjuntos de anfitriones, puntos libres y pesos al azar). `0` fallas.
  - Parábola: `420` instancias. `0` fallas. Casos chicos: `82`. `0` fallas.
  - Dos rectas más un punto: `450` instancias (276 con la esquina `o`). `0` fallas.
  - El vector `h` se calculó por la fórmula y por actividad externa: más de `2.700` comparaciones, `0` desacuerdos.
  - Controles negativos: cambió una altura o una abscisa en `118` instancias (`78` más `40`). El programa detectó las `118`.
  - Línea final: `TOTAL instancias 4332 fallas 0`.

## 8. Cómo correr

```
python3 realizar_lr.py gp5 60        # z3: clases realizables con R en posición general
python3 realizar_enteros.py          # realizaciones enteras chicas -> tabla_realizaciones.json
python3 verificar_clases.py          # control exacto de la tabla
python3 prueba_parabola.py           # familia de la parábola
python3 prueba_tres_haces.py 3 300   # experimento con tres haces
python3 prueba_dos_rectas.py         # dos rectas más un punto
python3 realizar_doblado.py gp5 40   # modelo de haz doblado
python3 buscar_lr.py 6 4             # búsqueda en grilla, 4 puntos
python3 control_tropical_lr.py       # control independiente
```
