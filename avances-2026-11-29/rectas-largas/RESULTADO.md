# Rectas largas en arreglos tropicales: censo y enunciado

Fecha: 29 de noviembre de 2026. Trabajo de una IA, sin revisión humana. Rutas relativas a `avances-2026-11-29/rectas-largas/`.

> **Actualización (`TEOREMA_NL.md`, misma fecha):** Usando el Lema del Nervio (`../fano-teoria/RESULTADO.md`) se probó el **Teorema NL** (`Φ_A = Φ_N` ⟺ cada recta concurre y ninguna terna no colineal concurre, sin PG ni condiciones (C1)–(C3)) y el **Lema del Rayo Limpio**. Esto cerró:
> - las 4 geometrías abiertas de 8 puntos (`8_36`, `8_45`, `8_53`, `8_61`), completando la clasificación exacta de las 106 geometrías de 4 a 8 puntos (97 realizadas, 9 no realizables, 0 abiertas);
> - las familias abiertas `(d)` (rectas disjuntas), `(e)` (haces de `t` rectas largas por un punto, incl. `t = 3, k = 4`), `(f)` para `3 × b` (incl. `3 × 4`), estrellas dobles, bosques de rectas largas con grado `≤ 3` (Teorema F3-Largo, triángulo `Δ`), y bosques lineales de rectas largas con puntos privados + ternas arbitrarias (Teorema PP-Largo).
> Ver pruebas y controles en `TEOREMA_NL.md`, `control_nl.py` y `control_nl.log`.

## Tabla de estados

| # | Enunciado | Estado |
|---|---|---|
| A | Sin PG, `X` soporta una resolución celular de `R/I_A`; numerador = suma de celdas por conjuntos `P(σ)`; `Γ_A` puro | probado salvo detalles (falta escribir el Paso 2 con ápices sobre rayos ajenos) + evidencia (2782 arreglos degenerados, 0 fallas) |
| B | Criterio exacto: `Γ_A` certifica `(N, a)` para todo `a` ⟺ `c_A(S) = [S bloque de N]` para todo `|S| ≥ 2` ⟺ basta `a ∈ {1,2}^m` | probado (condicional a A) |
| R | Restricción: `c_{A∖q}(S) = c_A(S) + c_A(S ∪ q)`; la realización universal pasa a las restricciones | probado |
| C | Condición geométrica suficiente (estrellas + ejes limpios + resto genérico): receta corregida | probado salvo detalles (condicional a A) |
| C' | La receta del coordinador (sección 4 bis, C3) | falso como condición suficiente (le falta "resto genérico"); falso como condición necesaria |
| F(a,b) | Casi-haz y recta de `k` puntos + `g` genéricos: construcción explícita | probado salvo detalles (cond. a A); cómputo `k ≤ 9`, `g ≤ 4` |
| F(c) | Dos rectas largas secantes + genéricos: construcción explícita | probado salvo detalles en (C1), (C2); (C3) sólo cómputo (`k_i ≤ 6`, `g ≤ 2`) |
| F(d) | Dos rectas largas disjuntas | evidencia (6 casos hasta 10 puntos) |
| F(e) | Haz de `t` rectas largas por un punto | evidencia para `t = 2` y para 4 rectas de 3; abierto para 3 rectas de 4 (búsqueda larga sin éxito) |
| F(f) | Grillas `a × b` | evidencia hasta `3 × 3` y `2 × 5`; `3 × 4` abierto |
| Censo | 49 geometrías de 5 a 8 puntos con una recta de 4 o más: 42 realizadas (verificadas por cómputo), 1 no realizable (contiene Fano), 2 sin realización por estrellas (contienen no-Fano), 4 abiertas | evidencia / probado / evidencia / abierto |
| Fano | Fano y las 2 geometrías de 8 puntos que lo contienen (`8_51`, `8_54`) no se realizan | probado salvo detalles: usa la Proposición 4.2 de `general/RESULTADO.md` (no revisada), el Lema R y que una realización universal da un tipo universal también sin PG (no escrito) |
| 7 puntos | Los 23 espacios lineales de 7 puntos se realizan de forma universal, salvo Fano y no-Fano | evidencia (21 de 23; `7_0` sin rectas de 3 por el teorema en PG; los otros 20 hallados y verificados) |
| no-Fano, Möbius–Kantor | No hay realización por estrellas | evidencia (PL: 0 asignaciones factibles en 2560, 2472 y 1558 intentos) |

Corrección de la receta: el Teorema B da la condición exacta y el Corolario C una condición suficiente con la hipótesis que faltaba.

## 1. Método

Código propio (`rl.py`):
- `gamma`: `Γ_A` para arreglos arbitrarios. Vértices: ápices y cruces de pares transversales. Generadores: tipos estrictos de los vértices.
  Función de Hilbert por la escalera `c_max(a, b)`. Pureza: todos los monomios maximales en el mismo grado.
- `hvec`: `h` del dual de `(N, a)` por conteo de bases de `M = (N, a)` según actividad externa: `h_i = #{B : ext(B) = n − 3 − i}`.
- `cell_coeffs`, `cell_criterion`: coeficientes `c_A(S)` y criterio del Teorema B.
- Controles (`prueba_rl.py`): `hvec` coincide con la fórmula del numerador en 76 casos; `gamma` rápido coincide con el conteo directo en 273 casos no triviales.

Búsqueda (`censo.py`, `reintento.py`, `censo_lp.py`):
- Cada bloque `B` con `|B| ≥ 3` se realiza como estrella: centro `v_B` y ápices `v_B + t e_j`, `t > 0`, o un ápice en el centro.
- Para una asignación de direcciones, las igualdades dan un subespacio; las desigualdades estrictas, un cono.
- Primera versión: perceptrón en el cono. Versión final: programación lineal (`scipy`, HiGHS) y puntos interiores al azar.
- Cada muestra se prueba con el criterio de celdas y con Hilbert para pesos uno y 5 vectores al azar en `1..4`.
- Ascenso libre sobre la grilla (`ascenso.py`): falló en casos fáciles; no se usó en el censo.

Limitación: la búsqueda sólo explora realizaciones por estrellas con puntos de la grilla entera. "No hallada" no es "no realizable".

## 2. Enunciados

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

## 3. Censo

Catálogo `catalog3_8.pkl`. Geometrías de 5 a 8 puntos con una recta de 4 o más puntos (no hay con 4 puntos).
"Realizada": arreglo hallado y reverificado por `tabla.py` con criterio de celdas y Hilbert universal (pesos uno y 5 vectores al azar en `1..4`).

| puntos | con rectas largas | realizadas | no halladas |
|---|---|---|---|
| 5 | 1 | 1 | — |
| 6 | 3 | 3 | — |
| 7 | 9 | 9 | — |
| 8 | 36 | 29 | 7 |
| total | 49 | 42 | 7 |

No halladas (8 puntos; bloques de 3 o más puntos):
- `8_54`: `{0,5,6,7}`, `{1,2,7}`, `{1,3,6}`, `{1,4,5}`, `{2,3,5}`, `{2,4,6}`, `{3,4,7}`. Contiene a Fano. **No realizable** si vale la Proposición 4.2 (Lema R).
- `8_44`: `{0,4,7}`, `{0,5,6}`, `{1,4,6}`, `{1,5,7}`, `{2,3,6,7}`, `{3,4,5}`. Contiene al no-Fano. PL: 0 asignaciones factibles en 6705.
- `8_59`: `{0,1,7}`, `{0,3,6}`, `{0,4,5}`, `{1,3,5}`, `{1,4,6}`, `{2,3,4}`, `{2,5,6,7}`. Contiene al no-Fano. PL: 0 factibles en 7766.
- `8_36`: `{0,6,7}`, `{1,2,7}`, `{1,5,6}`, `{2,4,6}`, `{3,4,5,7}`. PL: 44 factibles, 851 muestras, ninguna universal.
- `8_45`: `{0,1,7}`, `{0,5,6}`, `{1,4,6}`, `{2,3,6,7}`, `{3,4,5}`. PL: 96 factibles, 1865 muestras.
- `8_53`: `{0,3,7}`, `{0,5,6}`, `{1,3,6}`, `{1,4,5}`, `{2,3,5}`, `{2,4,6,7}`. PL: 4 factibles, 45 muestras.
- `8_61`: `{0,3,6}`, `{0,4,5,7}`, `{1,2,6,7}`, `{1,3,5}`, `{2,3,4}`. PL: 9 factibles, 95 muestras.

Lectura:
- Todos los espacios lineales de 7 puntos salvo Fano y no-Fano se realizan (`log_lp_m7.txt`, `lp_7_1-...json`, más el censo de rectas largas).
  Entonces ninguna restricción de 7 puntos explica los casos abiertos `8_36`, `8_45`, `8_53` y `8_61`. Si alguno no se realiza, es un menor excluido mínimo.
- Los 4 últimos casos son **abiertos**. La búsqueda falló antes en casos que después salieron con más tiempo (`7_16`, `8_27`, `8_34`, `8_56`).
- Restricciones de 7 puntos (`restricciones.json`): `8_54` contiene a Fano; `8_44` y `8_59` contienen al no-Fano; los otros 4 sólo contienen geometrías realizadas.
- La búsqueda halló `7_16` sólo con PL: `{0,1,6}`, `{0,4,5}`, `{1,3,5}`, `{2,3,4,6}`. Es un cuadrilátero completo con un cuarto punto sobre una de sus rectas.

Aparte, rectas de 3 puntos que la búsqueda previa no halló:

| geometría | estado | PL (asignaciones factibles / intentos) |
|---|---|---|
| `7_21` Fano | no realizable (Prop. 4.2, no revisada) | no corrida |
| `8_51` contiene Fano | no realizable (Lema R) | — |
| `7_14` no-Fano | no hallada | 0 / 2560 |
| `8_28`, `8_52` contienen no-Fano | no halladas | `8_28`: 0 / 2472 |
| `8_60` Möbius–Kantor | no hallada | 0 / 1558 |

"0 factibles" dice: ninguna asignación de direcciones probada admite estrellas con las desigualdades estrictas. Es evidencia de que no hay realización por estrellas. No cubre todas las asignaciones ni realizaciones sin estrellas.

Medición de la receta (1217 muestras del perceptrón, `censo_*.json` y `reintento_*.json`):

| receta | celdas | universal | muestras |
|---|---|---|---|
| sí | sí | sí | 9 |
| sí | no | no | 3 |
| no | sí | sí | 26 |
| no | no | no | 1179 |

- "Celdas" y "universal" coincidieron en las 1217 muestras y en todas las realizaciones finales.
- La receta falló como condición suficiente 3 veces y como condición necesaria 26 veces.
- "Receta" se midió así: cada recta de fuera de un bloque grande corta a sus rectas en puntos distintos, transversales y fuera de sus ápices.

Realizaciones: `realizaciones.json` (ápices en `(x, y)`; el punto `p` tiene ápice `(x_p, y_p, 0)`).

## 4. Familias

Coordenadas `(x, y)`. Direcciones desde el centro: este `(1, 0)`, norte `(0, 1)`, suroeste `(−1, −1)`.
Rayos de una recta desde su ápice: oeste, sur y noreste.

### (b) Una recta de `k` puntos más `g` genéricos; (a) es `g = 1`

Construcción (`familias.py`, `star_b`), con `k ≥ 3` y `g ≥ 1`:
- Centro `v = (0, 0)`. `N = (0, 1)`, `SO = (−1, −1)`, `E_i = (i, 0)` para `i = 1, …, k − 2`.
- Genéricos: `G_i = (a_i, b_i) = (k − 2 + i, k − 1 + 2i)` para `i = 1, …, g`.

Argumento (Corolario C):
- (C1) `N`, `SO` y los `E_i` están en tres direcciones desde `v`. Sólo el grupo este tiene más de un ápice.
- (C2) El conjunto con dos o más rectas de la estrella es `{y = 0, x ≤ k − 3} ∖ {v}`.
  Una recta `G_i` toca la recta `y = 0` sólo con su rayo sur, en `x = a_i ≥ k − 1`. No toca ese conjunto.
- (C3) El rayo sur de `G_i` corta a `E_j` en `(a_i, a_i − j)`, a `SO` en `(a_i, a_i)` y a `N` en `(a_i, a_i + 1)`. Son puntos distintos, porque `b_i > a_i + 1`.
- Dos genéricos `i < i'` se cortan en `(a_{i'}, b_i + a_{i'} − a_i)`, sobre el rayo sur de `G_{i'}`.
  Esa altura supera `a_{i'} + 1`. No coincide con los cortes de la estrella.
  Como `b_i − a_i` crece estrictamente, ninguna tercera recta pasa por ese punto.

Cómputo: `k = 3..9`, `g = 1..4` (28 casos). Criterio de celdas y Hilbert universal en todos. **Probado salvo detalles** (condicional al Teorema A).
`g = 0` queda fuera: todas las rectas pasan por `v` y la geometría tiene rango 2.

### (c) Dos rectas largas que se cortan en un punto, más genéricos

Construcción (`star_c`), con `k_1, k_2 ≥ 3`:
- Estrella 1: la de (b) con `k = k_1`. El punto común es `P_0 = SO = (−1, −1)`.
- Estrella 2: `h = k_1 + k_2 + 2`, centro `v_2 = (−1, −1 − h)`.
  Grupo norte: `(−1, −1 − h + s)` para `s = 1, …, k_2 − 3`, y `P_0` como ápice más lejano.
  Este: `(0, −1 − h)`. Suroeste: `(−2, −2 − h)`.
- Genéricos como en (b).

Argumento:
- El eje del grupo norte es `x = −1`, entre `v_2` y el penúltimo ápice, más la semirrecta debajo de `v_2`.
  Ninguna recta de la estrella 1 toca `x = −1` por debajo de `y = −1`, salvo `P_0`: sus rayos oeste están en `y ≥ 0` y sus rayos noreste salen de `x ≥ −1`.
- Los ápices del grupo norte tienen `y ≤ −k_1 − 6`. Sus rayos noreste cruzan `y = 0` en `x > k_1 − 3`, fuera del eje de la estrella 1.
- El este y el suroeste de la estrella 2 cruzan `y = 0` en `x = h + 1` y `x = h`. También quedan fuera.

Cómputo: `k_1, k_2 = 3..6`, `g = 0..2` (48 casos). Todos universales. **Probado salvo detalles** en (C1) y (C2); (C3) **sólo cómputo** en esos 48 casos.

### (d), (e), (f): búsqueda dirigida

Programación lineal sobre las direcciones de las estrellas (`censo_lp.py`) y control por celdas y Hilbert. **Evidencia**, sin construcción general escrita.

| familia | parámetros probados | resultado |
|---|---|---|
| (d) dos rectas disjuntas de `k_1`, `k_2` puntos + `g` | (4,3,0), (4,3,1), (4,4,0), (5,3,0), (5,4,0), (5,5,0) | todas realizadas |
| (e) haz de `t` rectas de `k` puntos + `g` | (2,4,0), (2,4,1), (3,3,0), (2,5,0), (4,3,0) | realizadas |
| (e) | (3,4,0): 459 asignaciones factibles, 10187 muestras; (3,5,0), (4,4,0): búsqueda corta | no halladas |
| (f) grilla `a × b` (filas y columnas) | 2×3, 2×4, 3×3, 2×5 | realizadas |
| (f) | 3×4 | no hallada (1396 asignaciones, 12 factibles) |

Archivos: `familias_explicitas.json`, `familias_busqueda_{d,e,f}.json`, `familias_reintento_41.json`.
`(e)` con `t = 3` y rectas de 4 puntos es el primer caso abierto de familia. Puede ser una obstrucción real o una falla de la búsqueda.

## 5. Qué queda abierto

1. Teorema A: escribir el Paso 2 completo sin PG (ápices sobre rayos ajenos, rayos superpuestos de varias rectas). Es lo único que falta para que B y C queden probados.
2. Los 4 casos de 8 puntos sin hallar: `8_36`, `8_45`, `8_53`, `8_61`. Probar con búsqueda exhaustiva de direcciones, o hallar una obstrucción por celdas.
3. No-Fano y Möbius–Kantor: probar que no hay realización. Cuidado: la búsqueda sólo cubre estrellas. El Teorema B pide `c_A(B) = 1`, que admite otras formas.
4. Haz de 3 rectas de 4 puntos y grilla 3×4.
5. Construcción general escrita para (d), (e), (f).
6. Pregunta de fondo: ¿qué espacios lineales cumplen el criterio de celdas? El Lema R dice que la clase es cerrada por restricción. Entonces se describe por menores excluidos. Fano es uno.

## 6. Archivos

- `rl.py`: biblioteca (Γ_A, Hilbert, pureza, `h` por bases, coeficientes de celdas, estrellas, perceptrón).
- `prueba_rl.py`: controles de la biblioteca. `prueba_celdas.py`: control del Teorema A en arreglos degenerados.
- `censo.py`, `reintento.py`, `censo_lp.py`: búsquedas. `ascenso.py`: ascenso libre (no usado en el censo).
- `tabla.py`: junta y reverifica; escribe `realizaciones.json`.
- `restricciones.py` → `restricciones.json`: restricciones de 7 puntos de cada geometría de 8 (índices del catálogo).
- `familias.py`, `familia_e.py`: familias. `diag.py`: describe los vértices de un arreglo.
- `teoria.md`, `familias.md`, `censo.md`: secciones de este informe.
- Registros: `log_*.txt`; resultados crudos: `censo_*.json`, `reintento_*.json`, `lp_*.json`, `familias_*.json`.
