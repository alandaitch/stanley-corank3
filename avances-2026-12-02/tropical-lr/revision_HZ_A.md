# Revisión adversarial acotada de `RESULTADO.md`: §1 (estructura de celdas), §2 (Lema CR), §3.1–3.3 (Teorema HZ)

Fecha: 3 de diciembre de 2026.
Revisión hecha por una IA. Ningún humano revisó este texto.
Alcance: solo los ítems pedidos. No reviso §3.4 en adelante.
Método: lectura y cuentas a mano. No corrí programas.

---

## Pregunta 1. Lema CR

**Veredicto: correcto.**

Cobertura de casos. Supongo `a_p < a_q`.
- Si `b_p > b_q`: `β_p = b_p − a_p > b_q − a_q = β_q`. Es el caso (i).
- Si `b_p < b_q`: o `β_p > β_q` (caso ii) o `β_p < β_q` (caso iii). PG excluye `β_p = β_q`.
- Si `β_p < β_q`: `b_p = a_p + β_p < a_q + β_q = b_q`. El caso (iii) no se solapa con (i).
- `b_p = b_q` está excluido por PG. Los tres casos son disjuntos y cubren todo.

Punto y rayos.
- (i) `(a_p, b_q) = c_p − (b_p − b_q) e_2`: rayo sur de `p`. `(a_p, b_q) = c_q − (a_q − a_p) e_1`: rayo oeste de `q`. Correcto.
- (ii) `c_p + t(1,1)`, `t = b_q − b_p > 0`: rayo noreste de `p`. Abscisa `a_p + b_q − b_p < a_q` equivale a `β_q < β_p`: rayo oeste de `q`. Correcto.
- (iii) `c_p + (a_q − a_p)(1,1) = (a_q, a_q + β_p)`: rayo noreste de `p`. Altura menor que `b_q` equivale a `β_p < β_q`: rayo sur de `q`. Correcto.

Fórmulas cerradas.
- (i) `y = a_q + β_q = b_q`. `x = b_p − β_p = a_p`. Coinciden.
- (ii) `y = a_q + β_q = b_q`. `x = b_q − β_p = a_p + b_q − b_p`. Coinciden.
- (iii) `y = a_q + β_p`. `x = b_q − β_q = a_q`. Coinciden.

Ejemplos a mano.
- E1. `c_p = (0,3)`, `c_q = (2,1)`. `β = 3, −1`. Caso (i). `v = (0,1)`. Fórmulas: `y = 2 − 1 = 1`, `x = 3 − 3 = 0`. `(0,1)` está en `{x = 0, y < 3}` y en `{y = 1, x < 2}`. Correcto.
- E2. `c_p = (0,0)`, `c_q = (3,1)`. `β = 0, −2`. Caso (ii). `v = (1,1)`. Fórmulas: `y = 3 − 2 = 1`, `x = 1 − 0 = 1`. `(1,1)` está en la diagonal de `p` y en `{y = 1, x < 3}`. Revisé los otros pares de rayos: no hay otro punto común. Correcto.
- E3. `c_p = (0,0)`, `c_q = (1,3)`. `β = 0, 2`. Caso (iii). `v = (1,1)`. Fórmulas: `y = 1 + 0 = 1`, `x = 3 − 2 = 1`. `(1,1)` está en la diagonal de `p` y en `{x = 1, y < 3}`. Correcto.

La "Lectura" posterior al lema también es correcta: `y(v) = máx a + mín β`, y en (i) y (ii) el cruce está a la altura `b_q`.

---

## Pregunta 2. Estructura de las celdas (sin PG)

**Veredicto: correcto salvo detalles de redacción.**

Vértices.
- Un ápice es una celda 0 de su abanico. Entonces es una celda 0 de `𝒞`.
- Solo hay tres direcciones de rayo: oeste, sur, noreste. No hay dos opuestas.
  Dos rayos de direcciones distintas por un punto están en rectas afines distintas. Se cortan de forma transversal. El punto es una celda 0.
- Recíproco. Sea `v` un punto que no es ápice. Cerca de `v`, cada abanico es el plano entero o una recta afín por `v`.
  Si todos los rayos por `v` tienen la misma dirección, están en una sola recta afín. Entonces `v` está en el interior de una arista. No es vértice.
- La afirmación vale sin PG.

Semirrecta de rayos.
- Una recta horizontal solo contiene rayos oeste. Una vertical solo rayos sur. Una diagonal solo rayos noreste.
- Todo ápice sobre la recta afín aporta un rayo de esa dirección. Entonces todos los ápices de la recta están sobre `λ` cerrada.
- La unión de los rayos abiertos empieza en el ápice de mayor `x` (oeste), de mayor `y` (sur) o de menor `x` (noreste).

Aristas y acotación.
- Por el Hecho 0, toda celda 1 está dentro de un rayo. Entonces está dentro de alguna `λ`.
- Un punto interior de un tramo entre vértices consecutivos está solo sobre rayos de `λ`. Está en una celda 1. Sus extremos son celdas 0.
- El último tramo llega al infinito. Los demás son segmentos acotados. Son aristas de `X`.

Soporte.
- Sea `ℓ` la recta afín de `λ`. Si `c_p ∈ ℓ`, entonces `L_p ∩ ℓ` es el rayo cerrado desde `c_p` en la dirección de `λ`.
  Contiene el tramo que empieza en `w` si y solo si `c_p` está en `w` o antes (entre la cabeza y `w`).
- Si `c_p ∉ ℓ`, entonces `L_p ∩ ℓ` es finito. No contiene ningún tramo.
- La afirmación es correcta.

Contraejemplo buscado, sin éxito. Ápices `(0,0)`, `(2,0)` y `(1,5)`.
- `λ` = `{y = 0, x < 2}` cerrada en `(2,0)`. Vértices sobre `λ`: `(2,0)`, `(1,0)` (cruce con el rayo sur de `(1,5)`), `(0,0)`.
- Tramo `(2,0)–(1,0)`: soporte `{(2,0)}`. Tramo `(1,0)–(0,0)`: soporte `{(2,0)}`. Tramo tras `(0,0)`: soporte `{(2,0), (0,0)}`, no acotado.
- Las tres cosas coinciden con la regla. Probé también con un tercer ápice `(−1,0)`: mismo resultado.

Detalles de redacción.
1. "La cabeza es el ápice más adelantado" es ambiguo. "Adelantado" en la dirección del rayo daría el ápice equivocado.
   Corrección: "la cabeza es el ápice de `λ` desde donde salen todos los rayos: el último en la dirección de los rayos (mayor `x` para oeste, mayor `y` para sur, menor `x` para noreste)".
2. "Antes de `w`" debe decir "entre la cabeza y `w`, inclusive".
3. Conviene citar el Hecho 0 de `ARR` para "toda arista de `𝒞` está en alguna `λ`". El texto no lo dice.

---

## Pregunta 3. Sección 3.1

**Veredicto: correcto salvo detalles de redacción.**

Cota. Sea `M = máx_r a_r + máx(0, máx S − mín_r b_r)`. Vale `X > M`. De ahí, para todo `r` y todo `h ∈ S`:
- (C1) `X > a_r`.
- (C2) `X − a_r > h − b_r`. Equivale a `h − X < b_r − a_r`, es decir `β(u_h) < β_r` siempre, con desigualdad estricta.

Par `(u_h, r)` con `h ≠ b_r`.
- PG: `a` distintos por (C1). `b` distintos por hipótesis. `β` distintos por (C2). Correcto.
- Por CR con `p = r`, `q = u_h`: como `β_r > β(u_h)`, el caso (iii) no ocurre.
  `h < b_r` da (i): `(a_r, h)`, rayo sur de `r`. `h > b_r` da (ii): `(a_r + h − b_r, h)`, rayo noreste de `r`. Abscisa `< X` por (C2).
- `G_h ∩ L_r` es un solo punto: el rayo oeste de `r` está a altura `b_r ≠ h`, y los otros dos rayos cortan `G_h` a lo sumo una vez entre los dos. Correcto.

Par `(u_h, r)` con `h = b_r`. Revisé los nueve pares de piezas (ápice y tres rayos de cada recta).
- Rayo oeste de `u_h` ∩ `L_r` = `{y = b_r, x ≤ a_r}`. Usa `a_r < X`.
- Ápice `(X, b_r)`: no está en `L_r` porque `X > a_r`.
- Rayo sur de `u_h` (`x = X`, `y < b_r`): `L_r` corta `x = X` solo en `(X, b_r + X − a_r)`, con altura mayor que `b_r`.
- Rayo noreste de `u_h`: para `x > X` solo está el rayo noreste de `r`. Son paralelos. Son distintos porque `X ≠ a_r`.
- El conjunto común es exactamente el rayo oeste cerrado de `r`. Correcto. Aquí no hay PG (`b` iguales), y el texto lo trata aparte. Bien.

Par `(u_h, u_{h'})`. Con `h > h'`: los rayos sur se solapan en `{x = X, y < h'}`. El ápice `(X, h')` está en el rayo sur de `u_h`.
Los rayos oeste son paralelos y distintos. Los noreste también. El rayo oeste de `u_h` corta `L_{u_{h'}}` solo en `x > X`. Correcto.

Semirrecta `{(X, y) : y ≤ máx S}`.
- Rayos oeste y sur de `r` y el ápice: `x ≤ a_r < X`.
- Rayo noreste en `x = X`: altura `b_r + X − a_r > b_r + máx S − mín b ≥ máx S` por (C2). Correcto.

Lo que se usa después, contra la cota.
- Cruces de `G_h` con rayos noreste de `R` a abscisa `< X`: sale de (C2). Suficiente.
- Rayos noreste de `R` por `x = X` encima de `máx S`: sale de (C2). Suficiente.
- PG entre `(X, h)` y `c_r`: sale de (C1), (C2). Suficiente.
- Rayos noreste del haz sin vértices (usado en 3.3): la diagonal de `u_h` es `y − x = h − X`. La de `r` es `y − x = β_r`. Por (C2) nunca coinciden. Los rayos oeste y sur de `R` tienen `x < X`. Suficiente.
- Ningún cruce de `R` bajo `mín S` sobre `x = X` (usado para la semirrecta sur del haz): mismo argumento. Suficiente.
- El término `máx(0, ·)` solo garantiza (C1) cuando `máx S < mín b`. Correcto.

Consecuencia de 3.1. Todo `v` con `|P(v)| ≥ 2` tiene abscisa `< X`. Verifiqué los tres tipos de par:
- dos `u`: imposible (alturas distintas);
- `u_h` y `r`: los puntos de `G_h ∩ L_r` tienen `x ≤ máx(a_r, a_r + h − b_r) < X`;
- `r` y `q`: por CR, `x(v) ∈ {a_p, a_p + b_q − b_p, a_q}`, siempre `≤ máx(a_p, a_q) < X`.
En `x < X`, `L_{u_h}` coincide con `G_h`. Entonces `P(v)` es el soporte. Correcto.

Detalles de redacción.
1. La consecuencia no justifica el caso `r, q`. Falta la frase: "por CR, el cruce de `r` y `q` tiene `x ≤ máx(a_r, a_q) < X`".
2. Conviene enunciar (C2) como `β(u_h) < β_r` para todo par. Se usa tres veces de forma implícita (cruce a `x < X`, rayos noreste del haz sin vértices, caso (iii) imposible).

---

## Pregunta 4. Sección 3.2

**Veredicto: hueco.** El punto 1 del teorema (`N` es un espacio lineal) es correcto. El párrafo "Además…" es falso tal como está escrito. La definición de `𝒱` queda incoherente. Se repara en pocas líneas.

Lo que está bien.
- Las rectas son conjuntos. Dos puntos `v ≠ v'` con el mismo `P(v)` dan una sola recta. La definición por conjuntos maximales es coherente.
- Clave: si `P(v) ⊊ P(w)` con `|P(v)| ≥ 2`, dos elementos de `P(v)` comparten los puntos `v` y `w`.
  Por 3.1, el único par con dos puntos comunes es `(u_h, r)` con `h = b_r`. Entonces los únicos `P(v)` no maximales son `{u_h, r}` sobre el rayo oeste cerrado de `r` cuando hay cruce `v*`.
- Pares `(u_h, r)` con `h ≠ b_r` y pares `(r, q)`: un solo `v`. `P(v)` es maximal (otro `P(w) ⊇ P(v)` daría un segundo punto común). Exactamente una recta.
- Par `(u_h, r)` con `h = b_r`. En `c_r`: `P(c_r) = {u_h, r}`, porque ningún `q ∈ R` pasa por un ápice (Hecho 1) y ningún otro `u` tiene altura `b_r`. Fuera de cruces, `P(v) = {u_h, r}`. Con `(W)` hay a lo sumo un `v*`. Exactamente una recta.
- Par `(u_h, u_{h'})`: solo `L`. Correcto.

Cruce triple sobre el rayo oeste. Sea `v*` en el rayo oeste abierto de `r`, con `q, q' ∈ R` también por `v*`.
- `(W)` cuenta puntos, no rectas. Vale.
- `P(v*) = {u_h, r, q, q'}`. Es la única recta por `{u_h, r}`, por `{r, q}`, por `{q, q'}`, etc.
- No falla. Solo exige leer `(W)` como "a lo sumo un punto", que es lo que dice.

`|S| ≤ 1`.
- `|S| = 1`: no hay pares de `u`. `L` se omite. `u_h` está en las rectas con cada `r`. Correcto.
- `|S| = 0`: `N = R` con las rectas de los cruces. Correcto.
- Caso trivial `R = ∅`: `N` tiene un solo punto o es solo `L`. Queda fuera del punto 3 del teorema por la hipótesis "ninguna recta contiene todos los puntos". Sin problema.

El hueco.
- El texto dice: "dos puntos distintos `v ≠ v'` dan conjuntos maximales distintos: si no, dos rectas del arreglo compartirían dos puntos".
- Es falso. Contraejemplo: `R = {r}` con `c_r = (0,0)`, `S = {0}`, `X = 1`. Todo punto `v` del rayo oeste cerrado de `r` tiene `P(v) = {u_0, r}`, maximal.
  Hay infinitos `v` con el mismo conjunto. El argumento falla justo en el par `(u_h, r)` con `h = b_r`, cuyo conjunto común es un rayo entero.
- Consecuencia: `𝒱` ("los puntos `v` con `P(v)` maximal y `|P(v)| ≥ 2`") es infinito si algún `r` tiene `ε_r = 1`, `ω_r = 0`.
  La biyección "rectas de `N` distintas de `L` ↔ `𝒱`" es falsa. La suma `Σ_{v ∈ 𝒱} [P(v)]` de 3.3 no tiene sentido literal.

Reparación propuesta.
- Definí `𝒱` como el conjunto de los **vértices** `v` de `𝒞` con `|P(v)| ≥ 2` y `P(v)` maximal.
- Probá la biyección así. Sea `ℓ` una recta de `N` distinta de `L`.
  - Si `ℓ` contiene un par con un solo punto común `v`, ese `v` es único y es vértice (dos rayos de direcciones distintas).
  - Si no, `ℓ = {u_h, r}` con `h = b_r` y `ω_r = 0`. En el rayo oeste cerrado de `r` el único vértice es `c_r`: no hay cruces con `R`, las otras horizontales son paralelas, y `x = X` queda fuera.
- La inyectividad sale de lo mismo: dos vértices con el mismo `P` maximal solo pueden estar en un rayo oeste de `r` con `ε_r = 1`, y ahí hay un solo vértice con ese conjunto.

---

## Pregunta 5. Sección 3.3

**Veredicto: correcto salvo detalles de redacción**, una vez reparada la definición de `𝒱` (pregunta 4). Hay un doble conteo aparente en la "Suma" que es de redacción. El total es correcto.

(a) Ápice `c_r` con `ε_r = 1`.
- `c_r` está en el rayo oeste de `u(r)` (`a_r < X`). Ningún `q ∈ R` pasa por `c_r` (Hecho 1). Ningún otro `u` tiene altura `b_r`. Soporte `{u(r), r}`. Correcto.
- `P(c_r)` es maximal si y solo si no hay `v*`. Entonces `c_r ∈ 𝒱` si y solo si `ω_r = 0`. Correcto (con `𝒱` reparado).

(b) Semirrecta oeste de `u_h` con `h = b_r`.
- La recta `y = h` tiene dos ápices: `(X, h)` (cabeza) y `c_r`. PG impide otro `r'` con `b_{r'} = h`.
- Vértices, de este a oeste: la cabeza, `i − 1` cruces `w_j` con `a_r < x(w_j) < X`, `c_r`, y `v*` si `ω_r = 1`.
- Tramos: `i` tramos desde la cabeza hasta `c_r`, soporte `{u_h}`. Si `ω_r = 1`, el tramo `c_r–v*`, soporte `{u_h, r}`. El último tramo no es acotado. Correcto.
- Rectas de `N` por `u_h` distintas de `L`. Toda recta así contiene algún `q ∈ R`.
  Si `q = r` o `q` corta `G_h` en el rayo oeste de `r`, la recta es la de `{u_h, r}`.
  Si no, `q` corta `G_h` en un solo punto con `a_r < x < X` (no en `c_r`, por Hecho 1). Es un `w_j`.
  Los `w_j` dan rectas distintas: cada `q` corta `G_h` una sola vez (`b_q ≠ h`). Total `(i − 1) + 1 = i`. Correcto.

(c) Punto `r` con `ε_r = 1`.
- Los rayos sur y noreste de `r` son semirrectas con un solo ápice: PG en `R`, `X ≠ a_r` y (C2) excluyen otro ápice sobre esas rectas afines.
- Cada uno con `m` vértices además de `c_r` aporta `m` aristas de soporte `{r}`.
- Todo punto de `L_r` con `|P| ≥ 2` fuera del rayo oeste cerrado está en esos rayos y es vértice. Puntos distintos dan rectas distintas (solo `u(r)` comparte dos puntos con `r`, y lo hace en el rayo oeste).
- Toda recta por `r` distinta de la de `{u(r), r}` aparece así: un `u_{h'}` con `h' ≠ b_r` corta en sur o noreste; un `q` que corta en el rayo oeste de `r` está en la recta de `{u(r), r}`.
- Entonces hay `d_r − 1` aristas de soporte `{r}`. Correcto. El texto solo da la frase "la recta por `u(r)` y `r` no usa esos rayos". Falta la justificación de la biyección (detalle 2).

(d) `K = 1` y `K = 0`.
- `K = 1`: el haz da `+[{u}]`. No hay `L`. `d_u = t` (o `i`). Total `1 − t = −(d_u − 1)`. Correcto.
- `K = 0`: no hay haz. Todos los `ε_r = 0`. Queda `Φ_A = Σ_{cruces}[P(v)] − Σ_r (d_r − 1)[{r}] = Φ_N`. Correcto.
- `K ≥ 2`: el vértice `(X, h_1)` y la arista `[(X,h_1),(X,h_2)]` tienen soporte `{u_{h_1}}` y se cancelan dentro del telescopio. Las aristas "de soporte `{u_h}`" del ítem "Punto `u_h`" son solo las de la semirrecta oeste. Correcto, pero conviene decirlo.

(e) Vértices o aristas faltantes.
- Rayos noreste del haz: sin vértices por (C2). Ninguna arista. Correcto.
- Semirrecta sur del haz: ningún rayo de `R` la toca (3.1). Solo los ápices del haz. Correcto.
- Cruce de dos rectas `q, q'` de `R` sobre una horizontal `G_h`: es un solo vértice `v` con `P(v) = {q, q', u_h}`. Cuenta una vez en `𝒱`, una vez como vértice sobre cada rayo de `q` y `q'`, y una vez como vértice de la semirrecta oeste de `u_h`. En `t_h` (o `i`) cuenta como una recta por `u_h`, no como dos. Correcto.
- Cruce `q, q'` sobre el rayo oeste de `r` con `ε_r = 1`: es `v*`. Cubierto.
- Rayo de `R` que solapa un rayo del haz: solo el oeste de `r` con `ε_r = 1`. Cubierto.
- No encontré vértices ni aristas sin contar.

Detalles de redacción.
1. **Doble conteo aparente.** El ítem "Punto `r` con `ε_r = 1`" ya suma `+[{u(r), r}]` del ápice. Si `ω_r = 0`, ese `c_r` también está en `𝒱`. El ítem "Vértices de `𝒱`: `Σ_{v ∈ 𝒱}[P(v)]`" lo vuelve a sumar.
   Corrección: escribir "Vértices de `𝒱` que no son ápices: `Σ [P(v)]`", y en el total decir que el ápice `c_r` con `ω_r = 0` completa `Σ_{v ∈ 𝒱}`.
2. Falta la biyección "vértices sobre los rayos sur y noreste de `r` ↔ rectas por `r` distintas de la de `{u(r), r}`". Lo mismo para `ε_r = 0` ("igual"). Es la cuenta de (c). Dos líneas.
3. "Tiene `t_h` vértices" debe decir "tiene `t_h` vértices además de su ápice".
4. Decir que la arista sur `[(X,h_1),(X,h_2)]` de soporte `{u_{h_1}}` va en el telescopio del haz, no en "Punto `u_h`".

### Ejemplo completo a mano

Datos: `r_1 = (0,0)`, `r_2 = (2,1)`, `S = {1, −1}`.
- PG: `a = 0, 2`; `b = 0, 1`; `β = 0, −1`. Vale.
- `ε_{r_1} = 0`, `ε_{r_2} = 1`.
- Cota: `X > 2 + máx(0, 1 − 0) = 3`. Tomo `X = 4`. Ápices del haz: `(4, 1)` para `u_1` y `(4, −1)` para `u_{−1}`.
- Cruce `r_1, r_2` por CR: `b_1 < b_2`, `β_1 > β_2`, caso (ii). `v* = (1, 1)`, en el rayo oeste abierto de `r_2`. `ω_{r_2} = 1`. `(W)` vale.

`N`.
- Rectas: `L = {u_1, u_{−1}}`; `{r_1, r_2, u_1}` en `(1,1)`; `{r_1, u_{−1}}` en `(0,−1)`; `{r_2, u_{−1}}` en `(2,−1)`.
- Los seis pares están en exactamente una recta.
- Grados: `d_{r_1} = 2`, `d_{r_2} = 2`, `d_{u_1} = 2`, `d_{u_{−1}} = 3`.
- `Φ_N = [u_1 u_{−1}] + [r_1 r_2 u_1] + [r_1 u_{−1}] + [r_2 u_{−1}] − [r_1] − [r_2] − [u_1] − 2[u_{−1}]`.

`Φ_A`, directo desde las celdas.
- Vértices y soportes: `(0,0)`: `{r_1}`. `(2,1)`: `{r_2, u_1}`. `(4,1)`: `{u_1}`. `(4,−1)`: `{u_1, u_{−1}}`. `(1,1)`: `{r_1, r_2, u_1}`. `(0,−1)`: `{r_1, u_{−1}}`. `(2,−1)`: `{r_2, u_{−1}}`.
- Revisé los otros cruces posibles: la diagonal de `r_1` no corta `x = 2` bajo `y = 1` ni `x = 4` bajo `y = 1`; la de `r_2` pasa `x = 4` a altura 3; el rayo oeste de `r_1` (`y = 0`, `x < 0`) no corta nada. No hay más vértices.
- Aristas acotadas:
  - `y = 1`: `(4,1)–(2,1)` soporte `{u_1}`; `(2,1)–(1,1)` soporte `{u_1, r_2}`.
  - `y = −1`: `(4,−1)–(2,−1)` y `(2,−1)–(0,−1)`, soporte `{u_{−1}}`.
  - `x = 0`: `(0,0)–(0,−1)` soporte `{r_1}`.
  - `x = 2`: `(2,1)–(2,−1)` soporte `{r_2}`.
  - `x = 4`: `(4,1)–(4,−1)` soporte `{u_1}`.
  - Diagonal de `r_1`: `(0,0)–(1,1)` soporte `{r_1}`.
  - Rayo oeste de `r_1`, diagonal de `r_2`, diagonales del haz: sin aristas acotadas.
- Suma: `[r_1]` y `[r_1]` dos veces en aristas: `−[r_1]`. `[r_2 u_1]` se cancela. `[u_1]` vértice menos dos aristas: `−[u_1]`. `[r_2]` arista: `−[r_2]`. `[u_{−1}]` dos aristas: `−2[u_{−1}]`.
- `Φ_A = [u_1 u_{−1}] + [r_1 r_2 u_1] + [r_1 u_{−1}] + [r_2 u_{−1}] − [r_1] − [r_2] − [u_1] − 2[u_{−1}]`.

**`Φ_A = Φ_N` en el ejemplo.**

Contraste con la contabilidad de 3.3 en el ejemplo.
- `u_1`: `h = b_{r_2}`, `i − 1 = 0`, `i = 1`. Una arista `{u_1}` en la semirrecta oeste y una arista `{u_1, r_2}`. Rectas por `u_1` distintas de `L`: una. Coincide.
- La arista `(4,1)–(4,−1)` de soporte `{u_1}` entra en el telescopio del haz, no en "Punto `u_1`". Confirma el detalle 4.
- `r_2`: una arista `{r_2}` en el rayo sur, `d_{r_2} − 1 = 1`. El ápice `[r_2 u_1]` se cancela con la arista `{u_1, r_2}`. Coincide.
- `r_1`: `+[r_1] − 2[r_1]`, `d_{r_1} = 2`. Coincide.

---

## Resumen de problemas por gravedad

1. **Hueco (§3.2, último párrafo).** "Dos puntos distintos dan conjuntos maximales distintos" es falso. `𝒱` es infinito si algún `r` tiene `ε_r = 1`, `ω_r = 0`.
   Reparación: `𝒱` = vértices de `𝒞` con `P(v)` maximal y `|P(v)| ≥ 2`; probar la biyección con el argumento de la pregunta 4.
2. **Redacción (§3.3, "Suma").** Doble conteo aparente de `c_r` con `ω_r = 0`. Reparación: el ítem de `𝒱` cubre solo vértices que no son ápices.
3. **Redacción (§3.3).** Falta la biyección entre vértices de los rayos de `r` y rectas por `r`. Reparación: dos líneas, ver pregunta 5 (c).
4. **Redacción (§3.1).** Falta justificar que los cruces `r, q` tienen `x < X`. Reparación: citar CR.
5. **Redacción (§1).** "Cabeza = ápice más adelantado" es ambiguo; "antes de `w`" debe decir "entre la cabeza y `w`, inclusive"; citar el Hecho 0.
6. **Redacción (§3.3).** "`t_h` vértices" sin contar el ápice; la arista sur `{u_{h_1}}` va en el telescopio.

No encontré errores matemáticos. Lema CR, la estructura de celdas, 3.1 y la cuenta de 3.3 son correctos.

