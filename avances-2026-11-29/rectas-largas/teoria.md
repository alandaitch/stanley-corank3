## Enunciados

### Notación

- `A`: familia finita de rectas tropicales `L_p` (ápice `c_p`, convención max), con pesos `a_p ≥ 1`. Sin PG. Las rectas no pasan todas por un punto.
- Vértices: ápices y cruces transversales de pares. Dos rectas no transversales comparten un rayo que empieza en un ápice. Sus extremos ya son vértices.
- Aristas acotadas: tramos entre vértices consecutivos sobre una recta. Cada tramo geométrico cuenta una vez.
- `P(σ)`: conjunto de rectas que contienen la celda `σ`. Se cumple `|s(σ)| = n − a(P(σ))`.
- Coeficiente de celdas: `c_A(S) = #{vértices v : P(v) = S} − #{aristas acotadas e : P(e) = S}`.

### Teorema A (resolución sin PG)

`X` soporta una resolución celular de `R/I_A`. Entonces
`(1−y)^3 Hilb(R/I_A) = 1 − Σ_{S ≠ ∅} c_A(S) y^{n − a(S)} − β y^n`, con `β = 1 − Σ_S c_A(S)`.
`Γ_A` es un ideal de orden puro, con máximos en grado `n − 3`.

Estado: **probado salvo detalles**.
- Los Pasos 1, 4, 5 y 6 de `PRUEBA_COORDINADOR.md` no usan PG.
- Paso 2 sin PG. Sea `q` con `L_q` no transversal al rayo `ρ_j(c_p)`. Entonces `c_q` está sobre el rayo y `L_q` contiene el tramo posterior a `c_q`.
  `c_q` es vértice. Ninguna arista cruza `c_q`. Antes de `c_q` el rayo está en el sector `j` de `q`; después, `q` está en `P(e)` y no suma.
  Si otras rectas pasan por el ápice `c_p`, el lema de cruce se aplica con tramo previo vacío. La fórmula `s(e) = max(s(u), s(u'))` sigue.
- El Paso 3 usa sólo los Pasos 1 y 2.
- Paso 8: toda arista tiene `P(e) ≠ ∅`. Luego `|s(e)| < n` y el último módulo no se cancela. Eso da la pureza.
- Falta: escribir el Paso 2 con todos los casos de ápices sobre rayos ajenos.
- Evidencia: 2782 arreglos degenerados al azar (`prueba_celdas.py`; grillas `0..4` y `0..8`; 3 a 7 rectas; pesos 1 a 3).
  En todos, el numerador de `Γ_A` coincide con la suma de celdas y `Γ_A` es puro.

### Teorema B (criterio de celdas)

Sea `N` un espacio lineal de rango 3 sobre los índices de `A`. Dado el Teorema A, son equivalentes:
1. `Hilb(Γ_A; a) = H_{(N,a)}` para todo `a ∈ Z_{≥1}^m`.
2. Lo mismo para todo `a ∈ {1, 2}^m`.
3. `c_A(S) = 1` si `S` es bloque de `N`, y `c_A(S) = 0` si no, para todo `S` con `|S| ≥ 2`.

Estado: **probado** (condicional al Teorema A).
Prueba.
- Los dos numeradores son polinomios multilineales en `z_p = y^{a_p}`: el término de `S` es `Π_{p ∉ S} z_p`.
- Lado de `N`: coeficiente `−1` en cada bloque, `d_p − 1` en `{p}`, `1` en `S = E`, `−β'` en `∅`.
- Un polinomio multilineal que se anula en la grilla `{y, y²}^m` sobre `Q(y)` es nulo. Luego 2 implica igualdad de coeficientes, y eso da 3.
- 3 implica 1. Singletes: `Σ_{S ∋ p} c_A(S)` es la característica de Euler de la parte acotada de `L_p`. Esa parte es un árbol. Vale 1.
  Del lado de `N`: `Σ_{B ∋ p} 1 − (d_p − 1) = 1`. Luego coinciden en `{p}`.
- Término `∅`: los dos numeradores se anulan en `y = 1`, porque las dos álgebras son artinianas. ∎

Consecuencia práctica: la universalidad es una igualdad de conteos de celdas. No depende de los pesos.
El cómputo la confirma: en todo el censo, "criterio de celdas" y "Hilbert universal con 6 vectores de pesos" coincidieron muestra a muestra.

### Lema R (restricción)

Sea `q` una recta de `A` y `S ∌ q` con `|S| ≥ 2`. Entonces `c_{A∖q}(S) = c_A(S) + c_A(S ∪ {q})`.
Estado: **probado**.
Prueba: al borrar `L_q` desaparecen los vértices `v` con `|P(v) ∖ q| ≤ 1` que no son ápices. Dos aristas se funden sólo en un vértice borrado.
Una arista con `|P(e) ∖ q| ≥ 2` no toca vértices borrados, porque esos vértices estarían en las rectas de `P(e) ∖ q`. ∎
Corolario: si `A` realiza `N` de forma universal y `N ∖ q` tiene rango 3, entonces `A ∖ q` realiza `N ∖ q` de forma universal.
Del lado de `N`: `S` es bloque de `N ∖ q` si y sólo si `S` o `S ∪ {q}` es bloque de `N`.
Consecuencia: una geometría que contiene a Fano no se realiza, si Fano no se realiza.
`avances-2026-11-29/general/RESULTADO.md`, Proposición 4.2, dice que Fano no tiene tipo universal. No la revisé.

### Corolario C (receta corregida; condición geométrica suficiente)

Sea `N` un espacio lineal de rango 3. Suponé:
- (C1) Estrellas. Para cada bloque `B` con `|B| ≥ 3` hay un centro `v_B` con `c_p = v_B + t_p e_{j(p)}`, `t_p ≥ 0`, para `p ∈ B`.
  A lo sumo un `t_p` vale 0. Hay dos direcciones distintas o un ápice en el centro. Ninguna recta fuera de `B` pasa por `v_B`.
- (C2) Ejes limpios. Ninguna recta fuera de `B` toca un punto distinto de `v_B` que esté en dos o más rectas de `B`.
- (C3) Resto genérico. Fuera de los centros y de los ápices de las estrellas, cada vértice está en exactamente dos rectas.
  Dos rectas que no están en un mismo bloque de 3 o más puntos no comparten una arista acotada.

Entonces `A` realiza `N` de forma universal.
Estado: **probado salvo detalles** (condicional al Teorema A).
Prueba.
- Grupo `G` de una dirección `j`, con `t_1 < … < t_r`. Por (C2), sobre el eje no hay más vértices que `v_B` y los ápices de `G`.
  La arista `(c_{i−1}, c_i)` y el vértice `c_i` tienen el mismo `P = {c_i, …, c_r}`. Se cancelan. Con `i = r` el conjunto es un singlete.
- Más allá de `v_B`, en la dirección `−e_j`, el rayo común no es acotado y (C2) le prohíbe vértices.
- `v_B` aporta `+1` a `B`. Ningún otro vértice tiene `P ⊇ B`: dos rectas tropicales se cortan en un conjunto conexo.
- Un par `{p, q}` fuera de todo bloque grande se corta en un punto o en un rayo desde un ápice. Por (C3) hay un solo vértice con `P = {p, q}` y ninguna arista. ∎

Relación con la receta del coordinador (C3 de `PRUEBA_COORDINADOR.md`):
- La receta es el caso de (C2) para un grupo: las rectas de fuera sólo cruzan el eje en `(c_{r−1}, c_r)` o más allá de `c_r`.
- La receta, tal como está escrita, **no alcanza**: le falta (C3). Hubo muestras con la receta cumplida y Hilbert distinto (primer censo, geometría `6_5`).
- La receta **no es necesaria**: casi todas las realizaciones halladas la violan. Ejemplo `6_8`: el ápice de `0` está sobre el rayo sur de `2`.
  El par `{0, 2}` comparte un rayo no acotado sin vértices. Eso es un bloque de 2 puntos válido.
- Corrección: reemplazar la receta por el Teorema B (condición exacta) o por el Corolario C (condición suficiente).
