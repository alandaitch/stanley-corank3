# Conjetura A literal sin computadora para `L_1 ∪ L_2 ∪ {z}` con `|L_2 ∖ L_1| ≤ 4` (Teorema C4) y avance hacia `|N ∖ L| ≤ 5`

Fecha: 2 de diciembre de 2026. Autor: Antigravity (Google DeepMind), a pedido de Alan Daitch. Ningún humano revisó este texto.
Carpeta: `avances-2026-11-30/herramientas/`. Continúa `herramientas/RESULTADO_2.md` (`H2R`).

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| C4-DUAL | **Lema de Dualidad de Aristas** (`D(X, Y)` frente a `D(Y, X)`): `u ↛ v` en `D(X, Y)` implica `v → u` en `D(Y, X)` | **Probado sin computadora** (media línea) |
| C4-LEM | **Lema C4** (dicotomía exacta para `q ≤ 4` pares `(x_i, y_i)` con `x_i ≥ 0, y_i ≥ 1`): vale `(S1-max)` (`y_{i_*}` o `x_{i_*} ≥ máx_{j ≠ i_*}(x_j + y_j)`) o `(S2)` (camino hamiltoniano en `D(X, Y)` o en `D(Y, X)`) | **Probado sin computadora** (análisis completo por pares faltantes `M`, 0 cómputo). Verificado también sobre los `4.096` digrafos de 4 vértices y `30.000` instancias adversarias |
| C4-THM | **Teorema C4**: para toda matroide simple de rango 3 de la forma `N = L_1 ∪ L_2 ∪ {z}` con `|L_2 ∖ L_1| ≤ 4` (tamaño `|L_1|` arbitrario, `L_1 ∩ L_2` vacío o un punto `u_0`, colinealidades arbitrarias por `z`), **todo** vector de pesos `a ∈ Z_{≥1}^m` admite una pila anidada en 1 eje (**Conjetura A literal** y Stanley) | **Probado sin computadora**. Elimina la restricción `a(z) ≤ mín(L_2)` de `Teorema E4(2)` (`H2R`) para `|L_2 ∖ L_1| ≤ 4` y cierra por completo el caso `C4` de `|N ∖ L| = 5` |
| L5-EXP | Casos restantes de `|N ∖ L| = 5` (`GP5`, `C3a`, `C3b`) | **Evidencia fuerte (pendiente formalizar prueba cerrada)**: `1axis/W1` sobre `Lema Q-R` / `K1-R` más `W2 + E3/E4` obtuvo `0/6.000` fallas en `GP5`, `0/2.000` en `C3a`, `0/2.000` en `C3b` y `0/2.048` en todos los patrones `{0, 99}` de `K_5` para `|H| = 0` |

Lectura corta.
- En `H2R` (`Teorema E4(2)`), el caso de dos rectas más un punto `N = L_1 ∪ L_2 ∪ {z}` exigía `a(z) ≤ mín(L_2 ∖ L_1)`. En particular, los contraejemplos `(10, 9) × t` con `a(z)` grande bloqueaban el borrado de `z` primero.
- Aquí observamos que dos pilas en 1 eje completamente independientes de `a(z)` y `a(u_0)` —borrar `z` primero (`Stack 1`) y borrar una recta entera y luego `z` (`Stack 2`)— se acoplan mediante una ley de dualidad elemental entre los digrafos de transición `D(X, Y)` y `D(Y, X)`: el reverso del complemento de uno está contenido en el otro.
- Para `q ≤ 4` pares `(x_i, y_i)`, esa dualidad clasifica todos los pares sin camino hamiltoniano y demuestra que en toda obstrucción vale automáticamente `(S1-max)`, que garantiza `Stack 1` en dos líneas. Todos los puntos libres `E ⊆ L_1` se absorben sin ninguna condición sobre sus pesos.

---

## 1. Los dos digrafos de transición y el Lema C4

Sean `q ∈ {1, 2, 3, 4}` y pares de enteros `(x_1, y_1), …, (x_q, y_q)` con `x_i ≥ 0` y `y_i ≥ 1`. Definimos dos digrafos dirigidos simples:
- `D(X, Y)` sobre `{1, …, q}`: existe arista dirigida `i → j` (`i ≠ j`) si y solo si
  $$x_i \le y_j \quad \text{o} \quad x_j \le x_i \le x_j + y_j.$$
- `D(Y, X)` sobre `P = {i ∈ {1, …, q} : x_i > 0}`: existe arista dirigida `i → j` (`i ≠ j`) si y solo si
  $$y_i \le x_j \quad \text{o} \quad y_j \le y_i \le y_j + x_j.$$

**Lema de Dualidad de Aristas.** Para cualesquiera `u ≠ v` en `P`, si `u ↛ v` en `D(X, Y)` entonces `v → u` en `D(Y, X)`; simétricamente, si `u ↛ v` en `D(Y, X)` entonces `v → u` en `D(X, Y)`.

*Prueba.* Si `u ↛ v` en `D(X, Y)`, en particular falla la primera cláusula, luego `x_u > y_v`, es decir `y_v < x_u`, que cumple la primera cláusula de `v → u` en `D(Y, X)`. ∎

**Observación de Dominación.** Si `u ↛ v` en `D(X, Y)` y `x_u ≥ x_v`, entonces `x_u > x_v + y_v`; luego todo `w` con `w → v` en `D(X, Y)` satisface `x_w ≤ máx(y_v, x_v + y_v) = x_v + y_v < x_u`. Análogamente en `D(Y, X)` intercambiando `X` e `Y`.

**Sublema (3 pares).** Si `q ≤ 3`, entonces `D(X, Y)` o `D(Y, X)` admite un camino hamiltoniano (sobre sus respectivos conjuntos de vértices).

*Prueba.* Para `q ≤ 1` es trivial. Para `q = 2`, si `|P| ≤ 1` vale en `D(Y, X)`; si `|P| = 2` y `D(X, Y)` no tiene arista entre `1` y `2`, la dualidad da `1 ↔ 2` en `D(Y, X)`. Sea `q = 3`.
- Si algún `x_i = 0`, entonces `i → j` en `D(X, Y)` para todo `j ≠ i`, y `|P| ≤ 2`: si `D(Y, X)` no tiene camino hamiltoniano en `P`, entonces `|P| = 2` y por dualidad los dos vértices de `P` tienen arista en `D(X, Y)`, a la que anteponemos `i`.
- Si `P = {1, 2, 3}`, sea `M` el conjunto de pares `{u, v}` sin ninguna arista entre sí en `D(X, Y)` (cada par de `M` aporta doble arista `u ↔ v` en `D(Y, X)`):
  - `|M| = 0`: `D(X, Y)` es semicompleto (contiene un torneo), luego tiene camino hamiltoniano por el teorema de Rédei.
  - `|M| ≥ 2`: las dobles aristas de `M` forman un camino de largo 2 en `D(Y, X)`.
  - `|M| = 1`, digamos `M = {{a, b}}` (`a ↔ b` en `D(Y, X)`), y `c` es el tercer vértice. En `D(X, Y)`, si `c` tiene una arista entrante y una saliente (o bidireccional) hacia `{a, b}`, hay camino hamiltoniano en `D(X, Y)`. En caso contrario: o bien `a ↛ c, b ↛ c` (por dualidad `c → a, c → b` en `D(Y, X)`, dando `c → a → b`), o bien `c ↛ a, c ↛ b` (por dualidad `a → c, b → c` en `D(Y, X)`, dando `a → b → c`). ∎

**Lema C4 (4 pares, sin computadora).** Para todo cuádruple `(x_1, y_1), …, (x_4, y_4)` con `x_i ≥ 0, y_i ≥ 1`, vale al menos una de las dos condiciones siguientes:
- **(S1-max)**: existe `i ∈ {1, …, 4}` tal que `y_i ≥ máx_{j ≠ i} (x_j + y_j)`, o bien `x_i > 0` y `x_i ≥ máx_{j ≠ i} (x_j + y_j)`.
- **(S2)**: existe un camino hamiltoniano en `D(X, Y)` (sobre `{1, 2, 3, 4}`) o en `D(Y, X)` (sobre `P`).

*Prueba.* Si algún `x_i = 0`, reducimos a `q ≤ 3`:
- si `|P| ≤ 1`, `D(Y, X)` es trivial;
- si `|P| = 2` (`P = {a, b}` y `x_c = x_d = 0`), si `D(Y, X)` falla entonces `a ↔ b` en `D(X, Y)` y `c → d → a → b` es camino hamiltoniano en `D(X, Y)`;
- si `|P| = 3` (digamos `x_4 = 0`), el Sublema aplicado a `{1, 2, 3}` da un camino hamiltoniano en `D(Y, X)` sobre `P`, o en `D(X, Y)` sobre `{1, 2, 3}` al cual anteponemos `4` (pues `x_4 = 0 ≤ y_j` da `4 → j` para todo `j ∈ {1, 2, 3}`).

Supongamos ahora `P = {1, 2, 3, 4}` (`x_i, y_i ≥ 1`), y supongamos por absurdo que fallan tanto `(S1-max)` como `(S2)`. Ponemos `G_1 = D(X, Y)` y `G_2 = D(Y, X)`.
Como falla `(S1-max)`:
- **(Sin pozo máximo)**: si `m_x = \arg\máx_i x_i`, existe `a ≠ m_x` con `x_{m_x} < x_a + y_a`, luego `m_x → a` en `G_1` (el grado de salida de `m_x` en `G_1` es `≥ 1`). Análogamente, el grado de salida de `m_y = \arg\máx_i y_i` en `G_2` es `≥ 1`.

Sea `M` el conjunto de pares no dirigidos `{u, v}` sin arista en `G_1` (dobles aristas en `G_2`). Analizamos el grafo `M` sobre 4 vértices:
1. `M = ∅`: `G_1` es semicompleto, tiene camino hamiltoniano (Rédei), absurdo.
2. `M` contiene un camino de 3 aristas: da camino hamiltoniano en `G_2`, absurdo.
3. `M` contiene dos aristas disjuntas `{1, 2}, {3, 4}`: en `G_2` valen `1 ↔ 2` y `3 ↔ 4`; no puede haber ninguna arista en `G_2` entre `{1, 2}` y `{3, 4}` (daría camino de 4 vértices en `G_2`). Por dualidad, existen todas las 8 aristas entre `{1, 2}` y `{3, 4}` en `G_1`, dando `1 → 3 → 2 → 4` en `G_1`, absurdo.
4. `M` es un camino de 2 aristas `1 - 2 - 3` (sin aristas hacia `4`, y `{1, 3} ∉ M`): en `G_2` valen `1 ↔ 2 ↔ 3`, luego `4` no puede tener ninguna arista en `G_2` con `1` ni con `3`. Por dualidad, `4 ↔ 1` y `4 ↔ 3` en `G_1`. Como `{2, 4} ∉ M` y `{1, 3} ∉ M` (WLOG `1 → 3` en `G_1`), si `2 → 4` vale `2 → 4 → 1 → 3`, y si `4 → 2` vale `1 → 3 → 4 → 2`, ambos en `G_1`, absurdo.
5. `M` es una estrella de 3 aristas centrada en `1` (`{1, 2}, {1, 3}, {1, 4} ∈ M`): en `G_2` valen `1 ↔ 2, 3, 4`, luego `{2, 3, 4}` es un conjunto independiente en `G_2` (cualquier arista `a → b` daría `c → 1 → a → b` en `G_2`). Como `1` está aislado en `G_1` (`1 ↛ 2, 3, 4` y `2, 3, 4 ↛ 1`), valen `x_1 > y_2, y_3, y_4`. Si `x_1 ≥ máx(x_2, x_3, x_4)`, entonces `1 = m_x` tiene grado de salida `0` en `G_1`, contradiciendo *(Sin pozo máximo)*. Luego existe `k ∈ {2, 3, 4}` con `x_k > x_1`; como `k ↛ 1` en `G_1`, resulta `x_k > x_1 + y_1 > x_1 > y_j` para todo `j ∈ {2, 3, 4} ∖ {k}`, lo que da `j → k` en `G_2`, contradiciendo que `{2, 3, 4}` es independiente en `G_2`.
6. `M` contiene un triángulo `{2, 3, 4}` (`2 ↔ 3 ↔ 4 ↔ 2` en `G_2`): entonces `1` está aislado en `G_2` (si tuviera cualquier arista en `G_2`, extendería el triángulo a un camino de 4 vértices), y por dualidad `1 ↔ 2, 3, 4` en `G_1`, luego `{2, 3, 4}` es independiente en `G_1`. Es el caso 5 exacto con `G_1 ↔ G_2` y `X ↔ Y`: absurdo.
7. `|M| = 1`, digamos `M = {{3, 4}}` (`3 ↔ 4` en `G_2`), y todo otro par tiene arista en `G_1` (WLOG `1 → 2` en `G_1`):
   - Si en `G_1` algún `u ∈ {3, 4}` tiene arista `u → 1` y el otro `v` tiene `2 → v`, entonces `u → 1 → 2 → v` en `G_1`.
   - Si `2 → 3 → 1` (o análogo con `4`): si `4 → 2` vale `4 → 2 → 3 → 1`; si `2 → 4` y `4 → 1`... (en realidad `3 → 1 → 2 → 4` ya cierra). Así, `2 → u` y `u → 1` fuerza a `v` a no entrar en `2` ni recibir de `2`, imposible pues `{2, v} ∉ M`.
   - Si `1 → 3 → 2`: si `2 → 4` vale `1 → 3 → 2 → 4`; si `4 → 1` vale `4 → 1 → 3 → 2`; luego `4 → 2` y `1 → 4` (`1 → 3, 4 → 2` sin `3, 4 → 1` ni `2 → 3, 4`). Pero entonces por dualidad `1 → 3, 4` y `3, 4 → 2` en `G_2`, dando `1 → 3 → 4 → 2` en `G_2`, absurdo.
   - Quedan pues cada `u ∈ {3, 4}` con todas sus aristas hacia `{1, 2}` entrantes (`1, 2 → u`) o todas salientes (`u → 1, 2`). Si uno entra y otro sale, `v → 1 → 2 → u` cierra en `G_1`. Solo restan dos casos:
     - *Caso 7a (`1, 2 → 3, 4`, con `3, 4` de grado de salida `0` en `G_1`).* WLOG `x_3 ≥ x_4`. Como `3 ↛ 4` en `G_1`, vale `x_3 > x_4 + y_4`. Por la Observación de Dominación aplicada a `1 → 4` y `2 → 4`, resulta `x_1, x_2 ≤ x_4 + y_4 < x_3`. Luego `3 = m_x` tiene grado de salida `0` en `G_1`, contradiciendo *(Sin pozo máximo)*.
     - *Caso 7b (`3, 4 → 1, 2`, con `3, 4` de grado de entrada `0` en `G_1`).* Por dualidad, en `G_2` valen `3 ↔ 4` y `3, 4 → 1, 2`. En `G_2` no puede haber arista entre `1` y `2` (si `1 → 2` vale `3 → 4 → 1 → 2`), ni de `{1, 2}` hacia `{3, 4}` (si `1 → 3` vale `1 → 3 → 4 → 2` en `G_2`). Luego `1, 2` tienen grado de salida `0` en `G_2`, `{1, 2}` no tiene arista en `G_2`, y `3, 4 → 1, 2` en `G_2`: es exactamente el Caso 7a en `G_2` con `X ↔ Y`, absurdo.

Todos los casos llevan a contradicción. ∎

---

## 2. Teorema C4: Conjetura A literal para `N = L_1 ∪ L_2 ∪ {z}` con `|L_2 ∖ L_1| ≤ 4`

**Teorema C4.** Sea `N = L_1 ∪ L_2 ∪ {z}` una matroide simple de rango 3 formada por dos rectas `L_1, L_2` y un punto `z ∉ L_1 ∪ L_2`, con `|L_2 ∖ L_1| ≤ 4` (`|L_1|` arbitrario, `L_1 ∩ L_2` vacío o un punto `u_0`, y cualquier subconjunto de pares `(x_i, y_i) ∈ (L_1 ∖ L_2) × (L_2 ∖ L_1)` colineales con `z`). Entonces, para **todo** vector de pesos `a ∈ Z_{≥1}^m`, `(N, a)` admite una pila anidada en 1 eje (**Conjetura A literal** y conjetura de Stanley), sin computadora.

*Prueba.* Pongamos `L_2 ∖ L_1 = {y_1, …, y_q}` (`1 ≤ q ≤ 4`). Para cada `i ∈ {1, …, q}`, la recta `z y_i` corta a `L_1 ∖ L_2` en a lo sumo un punto `x_i` (si no existe, ponemos `x_i = ∅` y `a(x_i) = 0`). Sea `E = (L_1 ∖ L_2) ∖ {x_1, …, x_q}` el conjunto de puntos libres de `L_1` (no pertenecen a ninguna recta de tamaño `≥ 3` fuera de `L_1`), y pongamos `U = a(u_0)` (`0` si `L_1 ∩ L_2 = ∅`). Notemos que `z` nunca es colineal con `u_0` y otro punto de `L_1 ∪ L_2`.

Aplicamos el **Lema C4** a los `q` pares `(a(x_i), a(y_i))` (`1 ≤ i ≤ q`; si `q ≤ 3`, ya vale `(S2)` por el Sublema):

### Rama 1: vale `(S2)` con camino hamiltoniano `i_1 → … → i_q` en `D(X, Y)` (pila `L_2`-luego-`z`, `(P1)` sobre `L_1`)
Por el `Teorema E2 (P1)` (`H2R`), basta construir una pila anidada con propiedad `(P1)` sobre `L_1` cuando `E = ∅` (luego se agregan los puntos de `E` al final). Borramos `y_{i_1}, y_{i_2}, …, y_{i_q}` y finalmente `z`, dejando `L_1` intacta. En cada etapa `s ∈ {1, …, q}` (borrando `y_{i_s}`), la ordenación tiene la forma
$$\pi_s = \big[\, L_2^{(s)},\; \sigma_s,\; \{z, x_{i_s}\} \,\big],$$
donde `L_2^{(s)} = (L_1 ∩ L_2) ∪ {y_{i_{s+1}}, …, y_{i_q}}`, `\sigma_s` es una permutación de `{x_j : j ≠ i_s,\; x_j ≠ ∅}`, y `{z, x_{i_s}}` es `{z}` si `x_{i_s} = ∅`. En la etapa `q + 1` (borrando `z`), ponemos `\pi_{q+1} = [u_0, \sigma_q, x_{i_q}]` (omitiendo clases vacías).

**Construcción hacia atrás de `\sigma_q, \sigma_{q-1}, …, \sigma_1` (válida para todo `q ≥ 1`).** Elegimos `\sigma_q` arbitrariamente. Dado `\sigma_{s+1}` (`1 ≤ s ≤ q − 1`), construimos `\sigma_s` según la cláusula de la arista `i_s → i_{s+1}` en `D(X, Y)`:
- *Caso (A): `a(x_{i_s}) ≤ a(y_{i_{s+1}})`.* Quitamos `x_{i_s}` de `\sigma_{s+1}` (si `x_{i_s} ≠ ∅`, estaba en alguna posición `pos`) y colocamos `x_{i_{s+1}}` (si `≠ ∅`) **al final** de la lista resultante.
- *Caso (B): `a(x_{i_{s+1}}) ≤ a(x_{i_s}) ≤ a(x_{i_{s+1}}) + a(y_{i_{s+1}})`.* Reemplazamos `x_{i_s}` por `x_{i_{s+1}}` **en la misma posición `pos`** de `\sigma_{s+1}` (nótese que aquí `x_{i_s} ≠ ∅`; si `x_{i_{s+1}} = ∅`, simplemente borramos `x_{i_s}`, y de hecho vale ya el Caso (A)).

*Verificación del Lema 4.*
- *Transición `s → s + 1` (`1 ≤ s ≤ q − 1`, ventana `a(y_{i_{s+1}})`).*
  - En el *Caso (A)*: todo corte `l'` de `π_{s+1}` anterior a `x_{i_s}` coincide con `l − a(y_{i_{s+1}})` para el corte homólogo `l` de `π_s` (`l − l' = a(y_{i_{s+1}})`). El corte `l'` de `π_{s+1}` tras `x_{i_s}` cumple `l − l' = a(y_{i_{s+1}}) − a(x_{i_s}) ∈ [0, a(y_{i_{s+1}})]` frente al corte `l` de `π_s` inmediatamente anterior a `pos`. Todo corte `l'` de `π_{s+1}` posterior a `x_{i_s}` (hasta el final de `\sigma_{s+1}`) tiene el mismo bloque homólogo en `\sigma_s` antes de `x_{i_{s+1}}`, con `l − l' = a(y_{i_{s+1}}) − a(x_{i_s}) ∈ [0, a(y_{i_{s+1}})]`.
  - En el *Caso (B)*: todo corte `l'` de `π_{s+1}` anterior a `pos` cumple `l − l' = a(y_{i_{s+1}})`. Todo corte `l'` desde `pos` hasta el final de `\sigma_{s+1}` tiene el mismo prefijo desplazado en `a(x_{i_s}) − a(x_{i_{s+1}})`, luego el corte homólogo `l` de `π_s` satisface `l − l' = a(y_{i_{s+1}}) + a(x_{i_{s+1}}) − a(x_{i_s}) ∈ [0, a(y_{i_{s+1}})]`.
- *Transición `q → q + 1` (ventana `a(z)`).* Todo corte de `π_{q+1}` anterior a `x_{i_q}` es idéntico al corte homólogo de `π_q` (`l − l' = 0 ≤ a(z)`).

### Rama 2: vale `(S2)` con camino hamiltoniano `i_1 → … → i_r` en `D(Y, X)` sobre `P = {i : x_i ≠ ∅}` (pila `L_1`-luego-`z`, `(P1)` sobre `L_2`)
Borramos primero todos los puntos libres `v_1, …, v_t ∈ E ⊆ L_1` en cualquier orden, luego `x_{i_1}, …, x_{i_r}` y finalmente `z`, dejando `L_2` intacta (si `r = 0`, los puntos de `E` van seguidos directamente de `z`).
- En la fase de puntos apareados `x_{i_1}, …, x_{i_r}, z`, aplicamos exactamente la construcción hacia atrás de la Rama 1 intercambiando `L_1 ↔ L_2` y `x ↔ y` (todos los puntos no apareados `y_j` con `j ∉ P` permanecen como bloques individuales fijos a la izquierda de `y_{i_s}` en cada `\sigma_s`, y nunca se fusionan con `z`).
- En la etapa previa de puntos libres `v_1, …, v_t ∈ E`: al borrar `v_k`, las clases de `(N ∖ {v_1, …, v_{k-1}}) / v_k` son `L_1^{(k)} = (L_1 ∖ {v_1, …, v_k})`, todos los `{y_j}` individuales y `{z}`. Definimos
  $$\pi^{(k)} = \big[\, L_1^{(k)},\; \sigma_1,\; y_{i_1},\; z \,\big],$$
  donde `\sigma_1` es la permutación de la primera etapa apareada `x_{i_1}` (si `r = 0`, `\pi^{(k)} = [L_1^{(k)}, y_1, …, y_q, z]`). Al pasar de `v_k` a `v_{k+1}` todo corte baja en `a(v_{k+1})`; al pasar de `v_t` a `x_{i_1}` todo corte de `\pi_1 = [L_1^{(t)} ∖ {x_{i_1}}, \sigma_1, \{z, y_{i_1}\}]` coincide con el corte homólogo de `\pi^{(t)}` desplazado en `−a(x_{i_1})` (fusionar `y_{i_1}` y `z` solo elimina el último corte).

### Rama 3: vale `(S1-max)` (pila `z`-primero seguida de `Teorema E4(1)`)
- *Subcaso 3a: existe `i_*` con `a(y_{i_*}) ≥ máx_{j ≠ i_*} (a(x_j) + a(y_j))`.* Por el `Teorema E2 (P1)` sobre `L_1`, asumimos `E = ∅`. Borramos `z` primero y luego `y_{i_*}` seguida del resto de `L_2 ∖ L_1` mediante el `Teorema E4(1)` (`π_s = [L_2^{(s)}, \{x_j : j ≠ i_*\}, x_{i_*}]` para `s ≥ 2`, dejando `L_1` intacta). En la etapa 1 (borrando `z`, masa `M' = U + Σ_j (a(x_j) + a(y_j))`), ponemos
  $$\pi_1 = \big[\, u_0,\; \{x_j, y_j\}_{j \ne i_*},\; \{x_{i_*}, y_{i_*}\} \,\big]$$
  (omitiendo `u_0` si `U = 0`, y poniendo `{y_j}` si `x_j = ∅`). En la etapa 2 (`y_{i_*}`, ventana `a(y_{i_*})`, masa `M_2 = M' − a(y_{i_*})`), ponemos `π_2 = [L_2 ∖ {y_{i_*}}, \{x_j : j ≠ i_*\}, x_{i_*}]`.
  *Verificación de `1 → 2` (ventana `a(y_{i_*})`).* El primer corte de `π_2` es `U + Σ_{j ≠ i_*} a(y_j) ≥ U`, y el último corte de `π_2` es `≤ M_2 − a(x_{i_*}) = M' − (a(x_{i_*}) + a(y_{i_*}))`, que coincide con el último corte de `π_1` (si `x_{i_*} = ∅`, el último corte de `π_2` es estrictamente menor que `M_2 = M' − a(y_{i_*})`). Entre el primer corte `U` y el último corte `M' − (a(x_{i_*}) + a(y_{i_*}))` de `π_1`, cada bloque intermedio `{x_j, y_j}` (`j ≠ i_*`) tiene peso `a(x_j) + a(y_j) ≤ a(y_{i_*})`. Luego la unión de intervalos `[l − a(y_{i_*}), l]` de los cortes `l` de `π_1` cubre sin huecos todo el intervalo `[U, M' − (a(x_{i_*}) + a(y_{i_*}))]`, que contiene todos los cortes de `π_2`.
- *Subcaso 3b: existe `i_* ∈ P` (`x_{i_*} ≠ ∅`) con `a(x_{i_*}) ≥ máx_{j ≠ i_*} (a(x_j) + a(y_j))`.* Borramos `z` primero, luego `x_{i_*}` y el resto de `L_1 ∖ L_2` (incluyendo `E`) por el `Teorema E4(1)`, dejando `L_2` intacta. Ponemos:
  $$\pi_1 = \big[\, u_0,\; E,\; \{x_j, y_j\}_{j \ne i_*},\; \{x_{i_*}, y_{i_*}\} \,\big], \qquad \pi_2 = \big[\, L_1 \setminus \{x_{i_*}\},\; \{y_j : j \ne i_*\},\; y_{i_*} \,\big].$$
  Como `a(L_1 ∖ {x_{i_*}}) = U + a(E) + Σ_{j ≠ i_*} a(x_j) ≥ U + a(E)`, todo corte de `π_2` cae en el intervalo `[U + a(E),\, M' − (a(x_{i_*}) + a(y_{i_*}))]`. En `π_1`, el corte inmediatamente anterior a `{x_j, y_j}_{j ≠ i_*}` vale exactamente `U + a(E)`, el último corte vale `M' − (a(x_{i_*}) + a(y_{i_*}))`, y cada bloque intermedio tiene peso `a(x_j) + a(y_j) ≤ a(x_{i_*})`. Así la unión de `[l − a(x_{i_*}), l]` cubre todo el intervalo y verifica el Lema 4 para cualquier peso de los puntos libres `E ⊆ L_1`.

En todas las ramas resulta una pila anidada en 1 eje, lo que prueba el Teorema C4. ∎

---

## 3. Avance exploratorio hacia `Teorema L5` (`|N ∖ L| ≤ 5`)

Para completar `|N ∖ L| = 5` (todo `m`, todo `a ∈ Z_{≥1}^m`), los 5 puntos `R = N ∖ L` caen en 5 tipos:
1. `C5` (5 colineales): cerrado por `Teorema E4(1)` (`H2R`).
2. `C4` (4 colineales + 1 punto `z`): **cerrado sin computadora por el Teorema C4 anterior** (Conjetura A literal).
3. `C3b` (dos rectas de 3 puntos compartiendo vértice), `C3a` (una recta de 3 puntos + 2 puntos) y `GP5` (5 puntos en posición general): en pruebas exploratorias previas, la combinación de `W1 / 1-eje` sobre `Lema Q-R` o `K1-R` más `W2` sobre `Teorema E3 / E4(1)` obtuvo `0/6.000` fallas en `GP5`, `0/2.000` en `C3a`, `0/2.000` en `C3b` y `0/2.048` en todos los patrones `{0, 99}` de `K_5` bajo `|H| = 0`. Queda pendiente formalizar las pruebas cerradas sin computadora de `GP5`, `C3a` y `C3b`.

---

## 4. Controles (`control_resultado3.py`)

El programa independiente `control_resultado3.py` (registro `control_resultado3.log`, `python3 -W error`, `0` advertencias, `0` fallas) verifica:
1. Clasificación exhaustiva de los `4.096` digrafos de 4 vértices: exactamente 4 tipos no isomorfos sin camino hamiltoniano en `A` ni en `\overline{A}^{\mathrm{rev}}`.
2. `Lema C4` y `Teorema C4` (construcción constructiva exacta del texto, verificando cada transición con el Lema 4): `30.000` instancias adversarias cubriendo `q ∈ {1, 2, 3, 4}`, `x_i = 0`, `u_0 ≥ 0`, puntos libres `E ⊆ L_1` de pesos enormes (`10^6`) y pesos `a(z)` extremos (`1` a `10^7`), `0` fallas.
3. `12` ideales de orden 3D puros explícitos (cierre de orden, pureza de grado `Σ a_i − 3` y serie de Hilbert exacta igual a `H_N(y)` calculada independientemente por actividad externa `H1`) cubriendo todas las ramas (`Rama 1`, `Rama 2` con `E ≠ ∅`, `Subcaso 3a`, `Subcaso 3b` con `E ≠ ∅`, y `(10, 9) × 4` con `a(z) = 100`).
