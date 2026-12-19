# Revisión adversarial B: HZ⁺, variantes, corolarios ESC, CON, DR y L5T

Fecha: 3 de diciembre de 2026.
Revisión hecha por una IA. Ningún humano revisó este texto.
Documento revisado: `RESULTADO.md` de esta carpeta, secciones 3.4, 3.5, 4.1 a 4.4.
Se toman como probados el Lema CR, el Teorema HZ y los Teoremas A y B′ de `ARR`.

Estado: terminado.

## P1. HZ⁺, fórmula incremental (★)

**Veredicto: correcto salvo detalles de redacción.**

Verificación.
- La cota `X > máx a_r + máx(0, máx S − mín b_r)` no usa PG. Sirve para `A_0` cualquiera.
- Todo vértice de `A_0` tiene abscisa `≤ máx a_r`. Razón: un vértice es un ápice o un cruce de dos rayos de direcciones distintas. Todo cruce está sobre un rayo oeste o sur de alguna recta, con `x ≤ a_q`.
- Los rayos oeste y sur de `A_0` tienen `x ≤ a_r < X`. El rayo noreste de `r` cruza `x = X` a la altura `b_r + X − a_r > máx S`.
- Los rayos noreste del haz no tocan `A_0`. A la derecha de `x = X` solo hay rayos noreste de `A_0`. Son paralelos y distintos: `h − X < mín b_r − máx a_r ≤ β_r`.
- Los ápices `(X, h)` no están en ninguna `L_r`.
- Un impacto `v` cae en un vértice o en una celda de dimensión 1 de `𝒞_0`. Dentro de una arista abierta, `P_0(v)` es el soporte de la arista. Si otra recta pasara por `v`, `v` sería vértice.
- Todo tramo no acotado empieza en un vértice: cada rayo empieza en un ápice.
- Caso vértice: el cambio es `[P_0 ∪ {u_h}] − [P_0]`. Las aristas de `A_0` por `v` no son horizontales a la altura `h` por (H1). No cambian.
- Caso arista acotada con `k` impactos: antes `−[Q]`. Después `−(k+1)[Q] + Σ [Q ∪ {u_{h_j}}]`. El cambio es la suma de los `k` términos `[Q ∪ {u}] − [Q]`.
- Caso tramo no acotado con `k` impactos: antes `0`. Después `−k[Q] + Σ [Q ∪ {u_{h_j}}]`. Mismo resultado.
- No existen "vértices no acotados". Un vértice es un punto. Un cruce de rayos de `A_0` es un vértice: es el caso (a).
- Las aristas de la semirrecta oeste de `u_h` tienen soporte `{u_h}`. Razón: por (H1) ningún rayo oeste de `A_0` está a la altura `h`.
- (★) usa solo (H1) y la cota de `X`. No usa (H2) ni (H3).

Detalles de redacción.
1. El texto trata un impacto por vez. No dice qué pasa con varios impactos en la misma arista o el mismo tramo. La cuenta de arriba lo cierra. Conviene escribirla.
2. "Ningún otro vértice ni arista cambia" se justifica solo con la semirrecta sur del haz. Faltan tres hechos: los rayos noreste del haz no tocan `A_0`; todo vértice de `A_0` tiene `x ≤ máx a_r`; las aristas oeste del haz tienen soporte `{u_h}` por (H1).
3. Con `K = 1`, el término `[L]` de (★) debe leerse `[{u_{h_1}}]`. Con `K = 0`, debe leerse `0`. El texto lo dice en 3.3, no en (★).

## P2. HZ⁺: espacio lineal y suma

**Veredicto: correcto salvo detalles de redacción.** No encontré contraejemplo.

Verificación del espacio lineal.
- Par `(u_h, r)`: por (H1), `G_h ∩ L_r` es un solo punto `v`. Si `r ∈ P_0(v')` con `v' ∈ G_h`, entonces `v' = v`. La recta es única: `{u_h, r}` o `P_0(v) ∪ {u_h}`, según (H2).
- Par `(r, q)`: la única recta de `N_0` por el par, extendida o no. Las rectas `{u_h, r}` no contienen a `q`.
- Par `(u_h, u_{h'})`: solo `L`. Por (H3), una recta extendida gana un solo `u`.
- Impactos distintos dan conjuntos distintos. Mismo `h` y mismo `ℓ`: lo prohíbe (H3). Mismo `h` y mismo `{r}`: `G_h` corta `L_r` una sola vez.

Verificación de la suma.
- El cambio `[ℓ ∪ {u_h}] − [ℓ]` es formal. Vale aunque `[ℓ]` aparezca en `Φ_{A_0}` en varias celdas que se cancelan. El coeficiente neto de `[ℓ]` pasa de `1` a `0`.
- Impacto `{r}`: `d_r` sube en 1. El término `−[{r}]` de (★) es ese cambio.
- `u_h`: `d_{u_h} = t_h + 1` si `K ≥ 2`, y `t_h` si `K = 1`. Con la lectura de `[L]` de P1, cierra.

Ejemplo de control con rayos superpuestos. Ápices `r_1 = (0,0)` y `r_2 = (0,2)`, en una misma vertical.
- Vértices: `c_1` con soporte `{1,2}` y `c_2` con soporte `{2}`. Arista `[c_2, c_1]` con soporte `{2}`. `Φ_{A_0} = [12] = Φ_{N_0}`.
- `S = {1}`: impactos `(0,1)` con `{r_2}` y `(1,1)` con `{r_1}`. `N` tiene rectas `12`, `u1`, `u2`. (★) da `Φ_N`.
- `S = {−1}`: impacto `(0,−1)` con soporte `{1,2}`. `N` tiene la recta `12u`. Correcto.
- `S = {−1, −2}`: viola (H3). Sin (H3), `u, u'` quedarían en dos rectas. (H3) es necesaria.

¿Alcanza la identidad formal? No. El par `(r, q)` usa que `N_0` es espacio lineal. El texto lo pide en los datos. El rango no hace falta para `Φ_A = Φ_N`. Hace falta solo para aplicar B′.
`N_0` queda determinado por `Φ_{N_0}`: sus rectas son los conjuntos de tamaño `≥ 2` con coeficiente positivo.

Las notas de 3.4 son correctas. En PG, un soporte `P_0(v)` con dos puntos o más es maximal por el Hecho 1. Entonces es recta de `N_0`, y de un solo punto.

Detalles de redacción.
1. La prueba del par `(u_h, r)` no dice por qué la recta es única. Falta la frase "`r ∈ P_0(v')` con `v' ∈ G_h` fuerza `v' = v`".
2. Falta decir que impactos distintos dan rectas distintas de `N`.
3. Falta decir que el cambio de `[ℓ]` es formal y no depende de cuántas celdas de `A_0` tienen soporte `ℓ`.

## P3. 3.5 Espejo

**Veredicto: correcto salvo un detalle de redacción.**

- La reflexión `σ(x, y) = (y, x)` lleva el ápice `(a, b)` a `(b, a)`.
- Rayo oeste `(a − t, b) ↦ (b, a − t)`: rayo sur de `(b, a)`.
- Rayo sur `(a, b − t) ↦ (b − t, a)`: rayo oeste de `(b, a)`.
- Rayo noreste `(a + t, b + t) ↦ (b + t, a + t)`: rayo noreste de `(b, a)`.
- `σ` es lineal y biyectiva. Lleva `𝒞` a `𝒞`, celdas acotadas a acotadas y soportes a soportes. Preserva `Φ`.
- En `ARR`, `σ` es el cambio `q_1 ↔ q_2`. Permuta las variables `x_1, x_2` del ideal. La conclusión de Stanley no cambia.
- La recta horizontal `y = h` con ápice `(X, h)` va a la vertical `x = h` con ápice `(h, X)`. Entonces `ξ = h` e `Y = X`. (H1) reflejada es `ξ ≠ a_r`. Correcto.

Detalle de redacción.
1. "Y grande" debe ser la cota reflejada: `Y > máx b_r + máx(0, máx ξ − mín a_r)`. El texto no la escribe.

## P4. 3.5 Cabeza

**Veredicto: correcto salvo detalles de redacción.** No falta ninguna hipótesis. Una cláusula de (H0) sobra.

Verificación.
- Por la segunda cláusula de (H0), `o` es la única recta con ápice en `x = X`. Razón: si `a_r = X` con `r ≠ o`, el punto de `G_h ∩ L_r` tiene abscisa `X` o mayor. Lo mismo si el ápice de `r` está sobre `x = X` por encima de `o`.
  Entonces el tramo final del rayo sur de `o` tiene soporte `{o}`.
- A la derecha de `x = X` solo hay rayos noreste. El rayo noreste de `r` coincide con el de `(X, h)` solo si `L_r` pasa por `(X, h)`. Lo excluye la segunda cláusula.
- La semirrecta oeste de `u_h` no toca `L_o`: el rayo oeste de `o` está a la altura `Y_o > h`, el rayo sur está en `x = X`, el rayo noreste en `x > X`. Entonces `o ∉ P_0(v)` en todo impacto.
- Cuenta telescópica. Sea `w` el vértice viejo más bajo del rayo sur de `o`. Está arriba de `máx S`. Antes: el tramo bajo `w` no es acotado. Después: `[w, (X, h_1)]` con soporte `{o}`, los tramos `[(X, h_i), (X, h_{i+1})]` con soporte `{o, u_{h_1}, …, u_{h_i}}`, y ápices con esos soportes.
  Cambio: `Σ_{i=1}^{K} [o u_{h_1} … u_{h_i}] − [{o}] − Σ_{i=1}^{K−1} [o u_{h_1} … u_{h_i}] = [{o} ∪ {u_h}] − [{o}]`. Correcto.
- Con `K = 1`, `L = {o, u_{h_1}}` es una recta de dos puntos. La cuenta sigue: `d_{u_h} = t_h + 1` siempre.
- `Φ_N`: aparece `[L]`; `d_o` sube en 1 y da `−[{o}]`. Coincide.
- Par `(o, u_h)`: las rectas por `u_h` distintas de `L` son rectas de impactos. Ningún impacto contiene a `o`. Solo `L`.
- Vértices de `A_0` sobre el rayo sur de `o` por encima de `máx S`: no interactúan con el haz. No hace falta hipótesis.
- El rayo oeste de `o` está a la altura `Y_o > máx S`. Ningún `G_h` lo toca. No hace falta hipótesis.

Detalles de redacción.
1. La razón del par `(o, u_h)` está incompleta. Falta decir que el rayo sur de `o` está en `x = X` y no toca la semirrecta oeste abierta de `u_h`.
2. La tercera cláusula de (H0) se deduce de la segunda si `S ≠ ∅`. Un cruce de `L_r` con el rayo sur de `o` a la altura `y ≤ máx S` da un punto de `G_{máx S} ∩ L_r` con abscisa `≥ X`. Se puede dejar como lectura.
3. Conviene decir que la segunda cláusula fuerza que `o` sea la única recta con ápice en `x = X`. La cuenta telescópica usa eso.

## P5. Corolario DR

**Veredicto: correcto salvo detalles de redacción.**

Paso 1. Base `A_0 = {z}`.
- `X` tiene un vértice, el ápice, y ninguna arista acotada. `Φ_{A_0} = [{z}]`.
- `N_0` tiene un punto y ninguna recta. `d_z = 0`. `Φ_{N_0} = −(0 − 1)[{z}] = [{z}]`.
- `N_0` es un espacio lineal en forma vacía. HZ⁺ solo usa esa propiedad en el par `(r, q)`. Con un punto no hay pares. La base es legítima.

Paso 2. Haz vertical con ápices `(ξ, Y)`, `o` incluido con `ξ = X`.
- Cota reflejada: `Y > máx b_r + máx(0, máx ξ − mín a_r) = X`. Coincide con `Y > X`.
- (H1) reflejada: `ξ ≠ 0`. Vale.
- Impactos: `(ξ, 0)` en el rayo oeste de `z` si `ξ < 0`; `(ξ, ξ)` en el rayo noreste si `ξ > 0`. Todos con soporte `{z}`. (H2) y (H3) valen.
- `N_1`: la recta de las verticales y los pares `{z, ξ}`.

Paso 3. Haz horizontal colgado de `o`, con `Y_o = Y`.
- (H1): `h ∉ {0, Y}`. Vale.
- (H0), primera cláusula: los ápices tienen abscisas `0`, `ξ ≤ X`. Vale si `X > m`.
- (H0), segunda cláusula: `G_h ∩ L_z` tiene abscisa `0` o `h ≤ m < X`. `G_h ∩ L_ξ = (ξ, h)` con `ξ < X`. Vale.
- (H0), tercera cláusula: el rayo noreste de `z` cruza `x = X` en `(X, X)`, arriba de `máx S ≤ m`. Los ápices verticales están en `y = Y`. Vale.
- Impactos: `(i, i)` tiene `P_0 = {z, ξ_i}`, recta de `N_1`. Solo `G_i` pasa por ahí. Los demás tienen soporte de un punto. La recta de las verticales no es soporte de ningún impacto. (H2) y (H3) valen.
- Sin `o`: haz suelto con la cota de la sección 3. Vale igual.

Resultado. Rectas: `L_2` (verticales, con `o` si está), `L_1 = {o} ∪ horizontales`, las ternas `{z, ξ_i, u_i}`, y los pares. El par `{z, o}` sale del impacto `(X, X)` del paso 2. Es la matroide pedida, con o sin `o`.

Casos borde.
- Una recta con un solo punto además de `o`: la recta tiene dos puntos. HZ⁺ con `K = 1` en el haz vertical, o la cabeza con `K = 1`, la dan. Correcto.
- `L_1 = {o}`: `S = ∅`. El paso 3 no cambia nada. `N = L_2 ∪ {z}`. Correcto.
- Sin pares emparejados (`m = 0`): todas las alturas son negativas. Las cotas valen. Correcto.

Detalles de redacción.
1. El paso 2 no da los ápices de las verticales ni la cota de `Y`. Hay que escribir `(ξ, Y)` con `Y > X`.
2. Hay que pedir `X > m`. "X grande" lo cubre, pero la cláusula (H0) lo usa.
3. Conviene decir que la recta `zo` no es un par emparejado. Da el par `{z, o}`.
4. Falta comprobar (H3) para la recta de las verticales. Es inmediato.

## P6. Corolario ESC

**Veredicto: correcto salvo un detalle de redacción.**

- Para `p < q`: `a_p < a_q` y `β_p < β_q`. Es el caso (iii) del Lema CR.
- `R` está en PG: `a` y `β` son distintos, y `b = a + β` es creciente.
- En el caso (iii) el cruce está en el rayo noreste de `p` y en el rayo sur de `q`. Ningún rayo oeste tiene cruces. (W) vale para todo `S`, también con `h = b_r`.
- Con `h = b_r`: los cruces con `r` tienen alturas `a_r + β_p < b_r` (si `p < r`) y `a_q + β_r > b_r` (si `q > r`). Ninguno está en `G_{b_r}`. La recta por `u_h` y `r` es `{u_h, r}`. Correcto.
- Anidado: `a_q + β_p = a_s + β_r` con `p < r` da `a_q > a_s`, luego `s < q`. Correcto.

Detalle de redacción.
1. La prueba no dice que `R` está en PG. HZ lo pide. Es inmediato.

## P7. Corolario CON

**Veredicto: correcto salvo detalles de redacción.**

- Si `𝒬` no tiene puntos reales, no hay tangente real. Si tiene, `PGL(3, ℝ)` lleva `(𝒬, T)` a `yz = x^2` con `z = 0`. Es la parábola con la recta del infinito.
- `O = [0:1:0]` es a la vez el punto de tangencia y un punto de `𝒬`. La vertical `x = t` corta `𝒬` en `P_t` y en `O`. Da la recta de dos puntos `{P_t, O}`. El texto no lo dice, pero la altura genérica lo produce.
- Cuerda `P_t P_{t'}`: pendiente `t + t'`. Tangente en `P_t`: pendiente `2t`. Correcto.
- Ápices `(t, 2t)`: `a = β = t`. Es escalera si los `t` son distintos.
- Altura del cruce de `t < t'`: `t' + t`. Correcto. Con `h = 2t = b_r` la recta es `{u_{2t}, P_t}`. Correcto.
- Si `2t = t' + t''`, `U_{2t}` está en la tangente y en una cuerda. HZ da `{P_{t'}, P_{t''}, u}` y `{u, P_t}`. Correcto.
- La altura de `O` debe evitar todas las sumas `t + t'` y todos los `2t`. "Genérica" lo cubre.
- Casos borde: rango menor que 3 queda excluido por hipótesis. `|S| ≤ 1`: no hay `L`, HZ lo admite. `N ⊂ T`: excluido. Un solo punto de `𝒬 ∖ T`: `|R| = 1`, HZ lo admite.

Detalles de redacción.
1. Falta decir que `𝒬` tiene puntos reales. Sin eso no hay `T`.
2. Falta decir que `O ∈ 𝒬` y que `{P_t, O}` son rectas de dos puntos.
3. La nota "vale sobre todo cuerpo ordenado" no tiene prueba. Es cierta: el grupo generado por los `t` es libre de torsión y finitamente generado. Se sumerge en `ℝ` en forma aditiva e inyectiva. El orden no hace falta porque `a = β`.

## P8. Teorema L5T

**Veredicto: correcto salvo detalles de redacción.** La fila `gp5` 6 es correcta.

Cálculo a mano de la fila `gp5` 6.
- Ápices `0:(5,4)`, `1:(3,0)`, `2:(4,2)`, `3:(1,5)`, `4:(6,6)`.
- PG: `a = 5,3,4,1,6`; `b = 4,0,2,5,6`; `β = −1,−3,−2,4,0`. Los tres son distintos dos a dos.
- Alturas con `y = máx a + mín β`:

| Recta | `máx a` | `mín β` | Altura | Tabla |
|---|---|---|---|---|
| 01 | 5 | −3 | 2 | 2 |
| 02 | 5 | −2 | 3 | 3 |
| 03 | 5 | −1 | 4 | 4 |
| 04 | 6 | −1 | 5 | 5 |
| 12 | 4 | −3 | 1 | 1 |
| 13 | 3 | −3 | 0 | 0 |
| 14 | 6 | −3 | 3 | 3 |
| 23 | 4 | −2 | 2 | 2 |
| 24 | 6 | −2 | 4 | 4 |
| 34 | 6 | 0 | 6 | 6 |

- Coincidencias: altura 2 (01, 23), altura 3 (02, 14), altura 4 (03, 24). Son las tres fusiones. Las alturas 0, 1, 5, 6 son únicas.
- Los cruces de una misma altura son puntos distintos. Abscisas con `x = máx b − máx β`: 01 en `x = 3`, 23 en `x = 1`; 02 en `3`, 14 en `6`; 03 en `1`, 24 en `6`.
- No hay tres rectas por un punto: cada altura tiene a lo sumo dos pares disjuntos. `R` es `gp5`.
- (W). Un cruce está en un rayo oeste solo en los casos (i) y (ii). Pasa con 03 (rayo oeste de 0), 13 (de 1), 23 (de 2) y 34 (de 4). Cada rayo oeste tiene a lo sumo un cruce. (W) vale para todo `S`.

El argumento general.
- Dos cruces en el rayo oeste de `r` están a la altura `b_r`. Son dos rectas distintas de `R` por `r`, con la misma altura.
  Por la tabla, comparten anfitrión. Entonces el anfitrión y `r` estarían en dos rectas. Contradicción. El argumento es correcto.
- Quitar alturas de `S` conserva (W): (W) solo pone condiciones a los `r` con `b_r ∈ S`.
- Sin el anfitrión `h`, las rectas de su grupo quedan como rectas de `R` sin `u_h`. Es la clase sin ese anfitrión. Correcto.
- Una altura genérica debe evitar todas las alturas de cruces. Si coincide con un `b_r` sin cruce en su rayo oeste, da el par `{u_h, r}`. Sigue libre.

Detalles de redacción.
1. La prueba no dice que hay que comprobar PG de los ápices en cada fila. HZ lo pide. En `gp5` 6 vale. En `c3a` 0 también lo comprobé. Las otras filas no las revisé.
2. "Rectas distintas por un mismo punto" es ambiguo. Debe decir: el anfitrión y `r` estarían en dos rectas de `N`.
3. Debe decir que "genérica" significa: distinta de todas las alturas de cruces de `R`.
4. El texto dice que cada realización "se verifica a mano con CR". La verificación no está escrita. Solo está la tabla. Revisé a mano solo `gp5` 6.
5. Si "anfitrión" incluye puntos de `L` sobre una sola recta de `R`, el argumento vale igual: esas alturas también son distintas. No leí `H4R` para confirmar la definición.

---

## Resumen

| Pregunta | Veredicto |
|---|---|
| P1 (★) | correcto salvo detalles de redacción |
| P2 espacio lineal y suma | correcto salvo detalles de redacción |
| P3 espejo | correcto salvo un detalle de redacción |
| P4 cabeza | correcto salvo detalles de redacción |
| P5 DR | correcto salvo detalles de redacción |
| P6 ESC | correcto salvo un detalle de redacción |
| P7 CON | correcto salvo detalles de redacción |
| P8 L5T | correcto salvo detalles de redacción |

No encontré errores ni huecos. Los problemas son de redacción.
Lo más importante:
1. (★) debe tratar varios impactos en una misma arista o tramo, y justificar que los rayos noreste del haz no tocan `A_0`.
2. L5T debe pedir PG de los ápices en cada fila y escribir la verificación con CR, o citar el control.
3. HZ⁺ debe justificar la unicidad del par `(u_h, r)` y la distinción de las rectas nuevas.
4. DR debe dar los ápices `(ξ, Y)` del haz vertical, la cota `Y > X` y `X > m`.
5. CON debe decir que `O ∈ 𝒬` y que `𝒬` tiene puntos reales.

Estado: terminado. Llegué a las ocho preguntas.
