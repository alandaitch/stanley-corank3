# Arreglos de rectas tropicales: certificados con todos los pesos

Fecha: 29 de noviembre de 2026. Autor: un sistema de IA (agente "arreglos"). Ningún humano revisó este texto.
"Probado" significa: prueba escrita aquí, sin revisión independiente.
Las rutas son relativas a esta carpeta. Los registros están en `registros/`.

## 0. Tabla de estados

| # | Enunciado | Estado |
|---|---|---|
| A | Teorema A. Vale para todo arreglo, sin posición general. El complejo acotado soporta una resolución celular de `R/I_A`. `Γ_A` es puro de grado `n−3`. El numerador sale del conteo de celdas. | **probado** |
| B | Teorema B. En posición general, `Γ_A` certifica `(N_A, a)` para todo `a`. Los coloreos de las regiones son un tipo universal. | **probado** (dos pruebas: la del coordinador y la de aquí) |
| B′ | Teorema B′. Sin posición general: si `Φ_A = Φ_N`, entonces `Γ_A` certifica `(N, a)` para todo `a`. | **probado** |
| P | Control de `PRUEBA_COORDINADOR.md`. | Versión 2 (leída a las 06:07 UTC): no hallé errores en ningún paso. Versión 1: el Paso 5 era impreciso. El Lema 3 de aquí es una segunda prueba, sin PG. |
| C | Teorema C. Las redes de tres direcciones `N(X,Y,G)` son realizables en posición general. Corolario: Stanley con todos los pesos. | **probado** |
| U | La matroide uniforme `U_{3,m}` con todos los pesos. | **probado** |
| F | Teorema F. Todo bosque de ternas (hipergrafo de ternas acíclico de Berge) es realizable en posición general. Corolario: Stanley con todos los pesos. | **probado** |
| H | Redes con haces: realizan tres rectas de cualquier tamaño. | **probado salvo detalles** (ver sección 7) |
| D | "Colineal ⟺ concurrente" sin posición general. | **falso** (contraejemplo en la sección 5) |
| R | Realizabilidad. En PG: censo exacto por programas lineales, 4 a 9 puntos. Sin PG: búsqueda, 4 a 8 puntos. | **evidencia** (cómputo; cada hallazgo está verificado) |
| NF | El plano no-Fano no tiene tipo universal. Luego ningún arreglo lo realiza. | **probado** (usa la Proposición 4.2 de `general`) |
| Fa | El plano de Fano no es realizable, con o sin posición general. | **probado**, condicional a la Proposición 4.2 de `general` |
| O | Caracterizar las geometrías realizables. Censo exacto sin PG. | **abierto** |

## 1. Marco

- Plano tropical: `P = R^3 / R(1,1,1)`. Coordenadas afines: `(x, y) = (q_1 − q_3, q_2 − q_3)`.
  En ellas `e_1 = (1,0)`, `e_2 = (0,1)`, `e_3 = (−1,−1)`.
- Arreglo `A`: un conjunto finito `E` no vacío, un ápice `c_p ∈ P` y un peso entero `a_p ≥ 1` para cada `p ∈ E`.
  No se supone nada más. La masa es `n = Σ a_p`. Para `Q ⊆ E`, `a(Q) = Σ_{p∈Q} a_p`.
- Tipo fino: `T_p(q) = { j : q_j − c_{p,j} es máximo }`. Es un subconjunto no vacío de `{1,2,3}`.
- Recta tropical: `L_p = { q : |T_p(q)| ≥ 2 }`. Es el ápice y tres rayos abiertos `ρ_j(c_p) = { c_p − t e_j : t > 0 }`.
  En `ρ_j(c_p)` vale `T_p = {1,2,3} − {j}`.
- Sector abierto: `S_i(c) = { q : T(q) = {i} }`. Sector cerrado: `S̄_i(c) = { q : i ∈ T(q) }`.
  El borde de `S̄_i(c)` es `ρ̄_j(c) ∪ ρ̄_k(c)`, con `{i,j,k} = {1,2,3}`.
- Cono: `C̄_i = S̄_i(0) = { u : u_i ≥ u_j, u_i ≥ u_k }`. Vale `S̄_i(c) + C̄_i ⊆ S̄_i(c)` y `S_i(c) + C̄_i ⊆ S_i(c)`.
- Abanico `Σ_p`: el ápice, los tres rayos cerrados y los tres sectores cerrados. Es un complejo poliedral que cubre `P`.
- Celdas: el refinamiento común `𝒞` de los `Σ_p`. Sus celdas son las intersecciones no vacías `∩_p τ_p`, con `τ_p ∈ Σ_p`.
  `𝒞` es un complejo poliedral. El tipo fino `T(q) = (T_p(q))_p` es constante en el interior relativo de cada celda.
  La celda cerrada de tipo `T` es `{ q : T_p(q) ⊇ T_p para todo p }`. Si `τ` es cara de `σ`, entonces `T_p(τ) ⊇ T_p(σ)`.
- Toda celda cerrada se define con desigualdades `q_i − q_j ≥ const`. Es un polígono convexo.
- **Hecho 0.** Toda celda de dimensión 1 está dentro de un rayo de algún `L_p`. Su dirección es `±e_j`.
  Prueba: si todos los `T_p` son unitarios, la celda es abierta y tiene dimensión 2.
  Entonces algún `T_p` tiene dos elementos en el interior relativo de la celda. Ese interior está en un rayo abierto de `L_p`. ∎
- `X`: el complejo de las celdas acotadas. Es un complejo poliedral finito.
- Tipo estricto: `s(q)_i = a({ p : T_p(q) = {i} })`. Es constante en cada celda abierta. Se escribe `s(σ)`.
- Soporte de una celda: `P_σ = { p : σ ⊆ L_p } = { p : |T_p(σ)| ≥ 2 }`. Vale `|s(σ)| = n − a(P_σ)`.
- Ideal: `I_A = ⟨ x^{s(v)} : v vértice de X ⟩ ⊆ R = k[x_1,x_2,x_3]`. `Γ_A` es el conjunto de monomios fuera de `I_A`.
- Suma formal: `Φ_A = Σ_{v} [P_v] − Σ_{e} [P_e]`, sobre los vértices `v` y las aristas `e` de `X`.
  Es un elemento del grupo abeliano libre sobre los subconjuntos de `E`.
- Para un espacio lineal `N` sobre `E`: `Φ_N = Σ_L [L] − Σ_p (d_p − 1)[{p}]`. Las rectas de dos puntos cuentan.
  El numerador de `H_{(N,a)}` es `1 − Σ_Q Φ_N(Q) y^{n−a(Q)} − β y^n`, con `β = 1 − #rectas + Σ_p (d_p−1)`.
  Fuente: `../../WEIGHTED_RESULTS.md`, sección 0, y `../general/RESULTADO.md`, sección 1.
- **Posición general (PG):** para `p ≠ q`, los tres números `c_{q,j} − c_{p,j}` son distintos dos a dos.
  En coordenadas afines: los `x`, los `y` y los `x − y` de los ápices son distintos.

## 2. Teorema A (todo arreglo)

**Teorema A (probado).** Sea `A` un arreglo cualquiera. Entonces:

(a) El complejo `X`, con las etiquetas `x^{s(σ)}`, soporta una resolución libre celular de `R/I_A`.

(b) `(1−y)^3 · Hilb(R/I_A; y) = K_A(y)`, con `K_A(y) = 1 − Σ_Q Φ_A(Q) y^{n−a(Q)} − β_A y^n`.
Aquí `β_A` es la cantidad de regiones acotadas, y `β_A = 1 − #vértices(X) + #aristas(X)`.

(c) `R/I_A` es artiniana. Su zócalo tiene por base los monomios `x^{s(F) − (1,1,1)}`, con `F` región acotada.
Esos `β_A` monomios son distintos y tienen grado `n − 3`. `Γ_A` es el ideal de orden que generan. `Γ_A` es puro.

Consecuencia: para todo arreglo, los coeficientes de `K_A(y)/(1−y)^3` forman una O-sucesión pura.

### 2.1 Lema 1 (celdas acotadas)

**Lema 1.** Una celda de tipo `T` es acotada si y solo si `∪_p T_p = {1,2,3}`.
Entonces `|X| = K_1 ∩ K_2 ∩ K_3`, con `K_i = ∪_p S̄_i(c_p)`.

Prueba. La celda cerrada es `{ q : q_i − c_{p,i} ≥ q_j − c_{p,j} para todo p, todo i ∈ T_p, todo j }`.
Su cono de recesión es `{ u : u_i ≥ u_j para todo i ∈ ∪_p T_p y todo j }`.
Si `∪_p T_p = {1,2,3}`, el cono es `{ u_1 = u_2 = u_3 }`, que es cero en `P`. La celda es acotada.
Si falta un índice `i_0`, el vector `−e_{i_0}` está en el cono. La celda no es acotada.
Un punto `q` está en `|X|` si y solo si su celda es acotada. Eso equivale a: para cada `i` hay un `p` con `i ∈ T_p(q)`. ∎

Fuente de la idea: Develin y Sturmfels, "Tropical convexity".

### 2.2 Lema 2 (las etiquetas son mínimos comunes múltiplos)

**Lema 2.** (i) Si `τ` es cara de `σ`, entonces `s(τ) ≤ s(σ)` coordenada a coordenada.
(ii) Para cada celda `σ` de `X` y cada `i`, hay un vértice `w` de `σ` con `s(w)_i = s(σ)_i`.
Entonces `x^{s(σ)}` es el mínimo común múltiplo de las etiquetas de los vértices de `σ`.

Prueba de (i). Si `T_p(τ) = {i}`, entonces `T_p(σ) ⊆ {i}` y `T_p(σ)` no es vacío. Luego `T_p(σ) = {i}`. ∎

Prueba de (ii). Sea `Q = { p : T_p(σ) = {i} }`. Si `Q` es vacío, `s(σ)_i = 0` y sirve cualquier vértice.
Si no, sea `D = ∩_{p∈Q} S̄_i(c_p)`. Sean `j, k` los otros dos índices.
`D = { q : q_i − q_j ≥ m_j, q_i − q_k ≥ m_k }`, con `m_j = max_{p∈Q}(c_{p,i} − c_{p,j})` y `m_k` análogo.
Entonces `D = S̄_i(c*)` para el punto `c*` con `c*_i − c*_j = m_j` y `c*_i − c*_k = m_k`.
El interior de `D` es `S_i(c*) = ∩_{p∈Q} S_i(c_p)`. El borde de `D` es `ρ̄_j(c*) ∪ ρ̄_k(c*)`.
Vale `σ ⊆ D` y el interior relativo de `σ` está en `S_i(c*)`.
Afirmación: algún vértice `w` de `σ` está en `S_i(c*)`.
Con la afirmación: `T_p(w) = {i}` para todo `p ∈ Q`. Luego `s(w)_i ≥ s(σ)_i`. La parte (i) da la igualdad.

Prueba de la afirmación. Suponé que todos los vértices de `σ` están en el borde de `D`.
Paso previo: sean `w = c* − t e_j` y `w' = c* − t' e_k` con `t, t' > 0`. Entonces `w − w' = −t e_j + t' e_k`.
Los vectores `e_j, e_k` son una base del plano y `e_i = −e_j − e_k`.
El vector `(−t, t')` no es múltiplo de `(1,0)`, de `(0,1)` ni de `(1,1)`. Luego `w − w'` no es paralelo a ningún `e_l`.
Por el Hecho 0, `w` y `w'` no son los extremos de una celda de dimensión 1.
Conclusión del paso previo: los dos extremos de una arista con extremos en el borde de `D` están en un mismo rayo cerrado de `c*`.
Como el rayo cerrado es convexo, la arista entera está en el borde de `D`.
- Caso `dim σ = 0`: `σ` es su interior relativo y está en `S_i(c*)`. Absurdo.
- Caso `dim σ = 1`: la arista `σ` está en el borde de `D`. Pero su interior está en `S_i(c*)`. Absurdo.
- Caso `dim σ = 2`: `σ` es un polígono convexo acotado. Cada lado de `σ` es una arista con extremos en el borde de `D`.
  Luego el borde de `σ` es una curva cerrada simple dentro de `ρ̄_j(c*) ∪ ρ̄_k(c*)`.
  Ese conjunto es homeomorfo a una recta. No contiene curvas cerradas simples. Absurdo. ∎

Este lema no usa posición general.

### 2.3 Lema 3 (aciclicidad)

Para `b ∈ N^3`, `X_{≤b}` es el subcomplejo de las celdas `σ` de `X` con `s(σ) ≤ b`.

**Lema 3.** `|X_{≤b}| = { q ∈ |X| : s(q) ≤ b }`. Si no es vacío, es conexo y tiene `H_1 = H_2 = 0` sobre todo cuerpo.

Prueba. La igualdad sale del Lema 2 (i): si `q` está en una celda `σ` con `s(σ) ≤ b`, la celda de `q` es cara de `σ`.
Sea `E_i = { q : s(q)_i ≤ b_i }` e `Y = |X_{≤b}|`. Por el Lema 1: `Y = E_1 ∩ E_2 ∩ E_3 ∩ K_1 ∩ K_2 ∩ K_3`.

*Paso 1: cierres.* `K_i` es cerrado y `K_i + C̄_i ⊆ K_i`. Sale de `S̄_i(c) + C̄_i ⊆ S̄_i(c)`.
`E_i` es cerrado, porque los sectores abiertos son abiertos. Además `E_i − C̄_i ⊆ E_i`.
Razón: si `q ∈ E_i` y `u ∈ C̄_i`, todo sector abierto `S_i(c_p)` que contiene a `q − u` contiene a `q`.
Luego `s(q−u)_i ≤ s(q)_i ≤ b_i`.
En coordenadas afines: `C̄_1` está generado por `(0,−1)` y `(1,1)`; `C̄_2` por `(−1,0)` y `(1,1)`; `C̄_3` por `(−1,0)` y `(0,−1)`.
Además `(0,1) ∈ C̄_2`, `(1,0) ∈ C̄_1` y `(−1,−1) ∈ C̄_3`.

*Paso 2: fibras verticales.* Los conjuntos `E_1`, `K_2`, `E_3` son cerrados por sumar `(0,1)`. Se llaman **altos**.
Los conjuntos `K_1`, `E_2`, `K_3` son cerrados por sumar `(0,−1)`. Se llaman **bajos**.
Para un conjunto alto `D`: `λ_D(x) = inf { y : (x,y) ∈ D }`, con valores en `[−∞, +∞]`. La fibra sobre `x` es `[λ_D(x), ∞)`.
Para un conjunto bajo `D`: `υ_D(x) = sup { y : (x,y) ∈ D }`. La fibra sobre `x` es `(−∞, υ_D(x)]`.
Del Paso 1 salen estas reglas, para todo `x` y todo `t ≥ 0` (con `±∞ + t = ±∞`):

| Conjunto | Cerrado por sumar | Regla |
|---|---|---|
| `E_1` (alto) | `(−1,−1)` | `λ(x−t) ≤ λ(x) − t` |
| `E_3` (alto) | `(1,0)` | `λ(x+t) ≤ λ(x)` |
| `K_2` (alto) | `(−1,0)` y `(1,1)` | `λ(x−t) ≤ λ(x)` y `λ(x+t) ≤ λ(x) + t` |
| `K_1` (bajo) | `(1,1)` | `υ(x+t) ≥ υ(x) + t` |
| `E_2` (bajo) | `(1,0)` y `(−1,−1)` | `υ(x+t) ≥ υ(x)` y `υ(x−t) ≥ υ(x) − t` |
| `K_3` (bajo) | `(−1,0)` | `υ(x−t) ≥ υ(x)` |

Valores finitos: la fibra de `K_2` es una unión finita no vacía de semirrectas `[·, ∞)`. Luego `λ_{K_2}` es finito.
La fibra de `{ s_1 > b_1 }` es una unión finita de semirrectas abiertas `(−∞, ·)`. Luego `λ_{E_1} < +∞`. Igual `λ_{E_3} < +∞`.
La fibra de `K_1` es una unión finita de semirrectas `(−∞, ·]`. Luego `υ_{K_1} < +∞`.
Sean `Λ = max(λ_{E_1}, λ_{K_2}, λ_{E_3})` y `Υ = min(υ_{K_1}, υ_{E_2}, υ_{K_3})`. Entonces `Λ` es finito y `Υ < +∞`.
La fibra de `Y` sobre `x` es `[Λ(x), Υ(x)]`. No es vacía si y solo si `Λ(x) ≤ Υ(x)`. Es un intervalo compacto.

*Paso 3: la proyección es un intervalo.* La proyección de `Y` es `∩ J(D,D')`, con `J(D,D') = { x : λ_D(x) ≤ υ_{D'}(x) }`.
Hay nueve pares (`D` alto, `D'` bajo). Cada `J(D,D')` es un intervalo:

1. `(E_1,E_2)`: si `x ∈ J`, entonces `λ(x−t) ≤ λ(x) − t ≤ υ(x) − t ≤ υ(x−t)`. `J` es cerrado hacia abajo.
2. `(E_1,K_3)`: `λ(x−t) ≤ λ(x) ≤ υ(x) ≤ υ(x−t)`. Cerrado hacia abajo.
3. `(E_3,E_2)`: `λ(x+t) ≤ λ(x) ≤ υ(x) ≤ υ(x+t)`. Cerrado hacia arriba.
4. `(E_3,K_1)`: `λ(x+t) ≤ λ(x) ≤ υ(x) ≤ υ(x+t)`. Cerrado hacia arriba.
5. `(K_2,K_1)`: `λ(x+t) ≤ λ(x) + t ≤ υ(x) + t ≤ υ(x+t)`. Cerrado hacia arriba.
6. `(K_2,K_3)`: `λ(x−t) ≤ λ(x) ≤ υ(x) ≤ υ(x−t)`. Cerrado hacia abajo.
7. `(E_1,K_1)`: `J = R`. Si la fibra de `K_1` es vacía, ningún sector 1 toca la vertical. Entonces `λ_{E_1} = −∞ = υ_{K_1}`.
   Si no, sea `q* = (x, υ_{K_1}(x))`. Si `q*` estuviera en un sector abierto `S_1(c_p)`, un punto más alto estaría en `K_1`.
   Luego `s(q*)_1 = 0 ≤ b_1`, y `q* ∈ E_1`. Entonces `λ_{E_1}(x) ≤ υ_{K_1}(x)`.
8. `(E_3,K_3)`: `J = R`, con el mismo argumento y el índice 3.
9. `(K_2,E_2)`: `J = R`. Sea `q* = (x, λ_{K_2}(x))`. Si `q*` estuviera en un `S_2(c_p)`, un punto más bajo estaría en `K_2`.
   Luego `s(q*)_2 = 0` y `q* ∈ E_2`.

Una intersección de intervalos es un intervalo. La proyección de `Y` es un intervalo.

*Paso 4: topología.* `Y` es un poliedro compacto. Sus fibras verticales son intervalos. Su proyección es un intervalo.
Conexo: suponé `Y = Y' ⊔ Y''` con dos cerrados no vacíos. Cada fibra es conexa y cae en uno solo.
Las proyecciones de `Y'` e `Y''` serían compactos disjuntos no vacíos que cubren un intervalo. Absurdo.
Complemento conexo: sea `q = (x,y) ∉ Y`. La fibra de `Y` sobre `x` es un intervalo compacto, o vacía, y no contiene a `y`.
Una de las dos semirrectas verticales desde `q` no toca `Y`. Une `q` con el exterior de un disco que contiene a `Y`.
Ese exterior es conexo. Luego `R^2 − Y` es conexo, y `S^2 − Y` también.
Dualidad de Alexander en `S^2` (para un poliedro compacto): `H̃^i(Y; Z) ≅ H̃_{1−i}(S^2 − Y; Z)`. Luego `H^1(Y; Z) = H^2(Y; Z) = 0`.
`Y` es un complejo finito de dimensión a lo sumo 2. Por coeficientes universales, `H_1(Y; Z) = H_2(Y; Z) = 0`.
Entonces `H_1(Y; k) = H_2(Y; k) = 0` para todo cuerpo `k`. ∎

Este lema no usa posición general.

### 2.4 Prueba del Teorema A

(a) `X` es un complejo poliedral finito, luego un complejo celular regular.
Por el Lema 2, la etiqueta de cada celda es el mínimo común múltiplo de las etiquetas de sus vértices.
Por el Lema 3, cada `X_{≤b}` es vacío o acíclico sobre `k`.
El criterio de Bayer y Sturmfels (Miller y Sturmfels, *Combinatorial Commutative Algebra*, Proposición 4.5) da la resolución. ∎

(b) La serie de Hilbert multigraduada de `R/I_A` tiene numerador `1 − Σ_v x^{s(v)} + Σ_e x^{s(e)} − Σ_F x^{s(F)}`.
Especializá `x_i = y` y usá `|s(σ)| = n − a(P_σ)`. Para una región, `P_F` es vacío.
`X = X_{≤(n,n,n)}` no es vacío (contiene los ápices) y es acíclico. Su característica de Euler es 1. ∎

(c) *Artiniana.* Fijá `i`. Sea `q^{(i)}` el punto con `q_i − q_j = max_p (c_{p,i} − c_{p,j})` para los dos `j ≠ i`.
Entonces `i ∈ T_p(q^{(i)})` para todo `p`. Luego `s(q^{(i)})_j = 0` para `j ≠ i`.
Para cada `j ≠ i`, un `p` que alcanza el máximo cumple `j ∈ T_p(q^{(i)})`. Por el Lema 1, `q^{(i)} ∈ |X|`.
Por el Lema 2 (i), un vértice `w` de su celda cumple `s(w) ≤ s(q^{(i)})`. Luego `I_A` contiene una potencia pura de `x_i`.
*Zócalo.* En la resolución celular, el último módulo es `⊕_F R(−s(F))` y el anterior es `⊕_e R(−s(e))`.
Vale `|s(F)| = n` y `|s(e)| = n − a(P_e) < n`, porque `P_e` no es vacío (Hecho 0).
Al tensorizar con `k`, la última diferencial se anula. Luego `Tor_3(R/I_A, k) ≅ ⊕_F k(−s(F))`.
Por el complejo de Koszul, `Tor_3(R/I_A,k)_b` es el zócalo de `R/I_A` en multigrado `b − (1,1,1)`.
El zócalo de un cociente monomial tiene dimensión a lo sumo 1 en cada multigrado.
Luego los `s(F)` son distintos y los monomios del zócalo son los `x^{s(F)−(1,1,1)}`.
En un álgebra monomial artiniana, todo monomio no nulo divide a un monomio del zócalo. Luego `Γ_A` es puro. ∎

**Caso vacío (probado).** Son equivalentes: `β_A = 0`; `I_A = R`; todas las rectas del arreglo pasan por un punto.
Prueba. `I_A = R` equivale a `Tor_3 = 0`, o sea `β_A = 0`. `I_A = R` equivale a que un vértice `w` de `X` tenga `s(w) = 0`.
`s(w) = 0` dice que `w` está en todas las rectas. Falta: si `v` está en todas las rectas, algún punto de `|X|` también.
Si `v ∉ |X|`, falta un índice `i` en `∪_p T_p(v)`. Entonces `T_p(v) = {j,k}` para todo `p`: `v` está en el rayo `ρ_i(c_p)` de cada recta.
Los ápices están en la recta `v + R e_i`. El ápice más cercano a `v` está en todos los rayos cerrados `ρ̄_i(c_p)`. Es un punto de `|X|`. ∎
Entonces, para todo arreglo cuyas rectas no pasan todas por un punto, `Γ_A` es un ideal de orden puro no vacío de grado `n − 3`.
Esto confirma la lectura del coordinador sobre el caso sin posición general. Las matroides con rectas largas que salen están en las secciones 5, 7 y 8.2.

## 3. Teoremas B y B′ (cuándo `Γ_A` certifica una matroide)

**Teorema B′ (probado).** Sea `A` un arreglo sobre `E` y `N` un espacio lineal sobre `E` (matroide simple de rango 3).
Si `Φ_A = Φ_N`, entonces para todo vector de pesos `a`:
`Hilb(R/I_A) = H_{(N,a)}`, `β_A = β(N)` y los monomios `t_F = s(F) − (1,1,1)` certifican `(N,a)`.
Los coloreos `φ_F(p) = i` si `F ⊆ S_i(c_p)` forman un tipo universal de `N`.

Prueba. Por el Teorema A (b), `K_A(y) = 1 − Σ_Q Φ_A(Q) y^{n−a(Q)} − β_A y^n`.
El numerador de `H_{(N,a)}` es `K_N(y) = 1 − Σ_Q Φ_N(Q) y^{n−a(Q)} − β y^n`.
`K_A(1) = 1 − χ(X) = 0`. `K_N(1) = 0` por la definición de `β`. Luego `β_A = β` y `K_A = K_N`.
El Teorema A (c) da el ideal de orden puro. El arreglo no depende de `a`. Luego el tipo es universal. ∎

Recíproca (probado): si `Hilb(R/I_A) = H_{(N,a)}` para todo `a`, entonces `Φ_A = Φ_N`.
Razón: con `a_p = 2^p`, las masas `a(Q)` son distintas para subconjuntos distintos.

**Hecho 1 (PG, probado).** Sean `p ≠ q` y `u = c_q − c_p`. Por PG, `u_i > u_j > u_k` para un orden `(i,j,k)` de los índices.
Entonces `L_p ∩ L_q` es un solo punto: `v_{pq} = c_p − (u_j − u_k) e_k = c_q − (u_i − u_j) e_i`.
Ese punto está en `ρ_k(c_p)` y en `ρ_i(c_q)`. No es un ápice.

Prueba. Sea `z = c_p + w` en `L_p ∩ L_q`. El máximo de `w` se alcanza dos veces. El máximo de `w − u` se alcanza dos veces.
Si `w_1 = w_2 = w_3`, entonces `w − u = −u` módulo constante, y su máximo se alcanza una vez. Absurdo. Igual si `w − u` es constante.
Luego un par `{α,β}` alcanza el máximo de `w` y un par `{α',β'}` alcanza el de `w − u`.
Si los pares coinciden: `w_α = w_β` y `w_α − u_α = w_β − u_β` dan `u_α = u_β`. Absurdo.
Luego los pares son `{α,β}` y `{α,γ}`: `w_α = w_β > w_γ` y `w_α − u_α = w_γ − u_γ > w_β − u_β`.
De ahí `u_β > u_α` y `u_γ < u_α`. Entonces `β = i`, `α = j`, `γ = k`.
Normalizá `w_i = w_j = 0`. Queda `w_k = u_k − u_j`. El punto es único. Cumple las dos condiciones. ∎

**Hecho 2 (PG, probado).** Por un punto pasan a lo sumo tres rectas del arreglo.
Prueba: es el Hecho 2 de `PRUEBA_COORDINADOR.md`. Dos rayos de igual dirección por un punto dan ápices que difieren en un múltiplo de `e_j`. ∎

**Espacio lineal `N_A` (PG).** Los bloques son los conjuntos `P_v`, con `v` un punto de cruce.
Por el Hecho 1, cada par está en un solo bloque. Por el Hecho 2, cada bloque tiene 2 o 3 puntos.
Si `|E| ≥ 4`, ningún bloque contiene todo. Entonces `N_A` es un espacio lineal con rectas de 2 o 3 puntos.
Con `|E| = 3` hace falta pedir que las tres rectas no sean concurrentes.

**Teorema B (probado).** Sea `A` un arreglo en posición general con `|E| ≥ 4`. Entonces `Φ_A = Φ_{N_A}`.
Luego `Γ_A` certifica `(N_A, a)` para todo `a`, y los coloreos de las regiones acotadas son un tipo universal.

Prueba. Los vértices de `𝒞` son acotados. Son los ápices, con `P = {p}`, y los cruces, con `P_v` un bloque.
Una arista de `X` está en un rayo `ρ_j(c_p)`. Si estuviera en dos rectas, `L_p ∩ L_q` sería infinito. Luego `P_e = {p}`.
Un rayo con `r` cruces lleva `r` aristas acotadas: los tramos entre vértices consecutivos, desde el ápice.
Sobre `L_p` hay `d_p` cruces y entonces `d_p` aristas acotadas.
`Φ_A = Σ_{cruces} [P_v] + Σ_p [{p}] − Σ_p d_p [{p}] = Φ_{N_A}`. Aplicá el Teorema B′. ∎

**Corolario (probado).** Sea `M` una matroide cuyo dual tiene rango 3 y cuya simplificación `S` cumple `Φ_A = Φ_S` para algún arreglo `A`.
Entonces el vector `h` de `M` es una O-sucesión pura. Los lazos del dual no cambian `h` (`WEIGHTED_RESULTS.md`, sección 0).

## 4. Control de `PRUEBA_COORDINADOR.md`

Rehice cada paso. Resultado:

- Hecho 1: el enunciado es correcto. La frase final ("se cortan una vez") no tiene prueba allí. El Hecho 1 de aquí la da.
- Hecho 2, Paso 1, lema de cruce, Paso 2, Paso 3: correctos. El Lema 2 de aquí da lo mismo sin PG.
- Paso 4 (convexidad tropical de `R_b`): correcto. No usa PG.
  La cita cubre politopos tropicales. Para un cerrado tropicalmente convexo general sirve esta homotopía.
  Fijá `u ∈ R_b`. Sea `H(q,τ) = max(q, u + θ)`, con `θ = (1−τ) min_i(q_i − u_i) + τ max_i(q_i − u_i)`.
  `H` es continua, queda en `R_b`, vale `q` en `τ = 0` y vale `u` (módulo constante) en `τ = 1`.
- Paso 5, versión 1 (colapso): la frase "fuera de un disco grande el arreglo es un cono" era imprecisa.
  Los rayos de igual dirección son paralelos; no salen de un punto.
- Paso 5, versión 2 (leída a las 06:07 UTC): correcto. Controlé estos puntos.
  El hexágono `W` es tropicalmente convexo, luego `K = R_b ∩ W` también. La homotopía `max(q, p_0 + t)` queda en `K`.
  El arreglo no contiene rectas completas: las direcciones `−e_1, −e_2, −e_3` no son opuestas. Luego el borde de una región no acotada es un solo camino.
  El arco `α_F` es cara libre. Tras colapsar las regiones no acotadas, cada rayo truncado tiene un extremo libre.
  Los puntos de `R_b` sobre el borde de `W` están en celdas no acotadas. Luego queda `B_b`.
- Hecho 1, versión 2: correcto. Es el mismo argumento que el Hecho 1 de aquí.
- Pasos 6, 7 y 8: correctos.
- Cómputo: ver la sección 8.1. Ninguna falla.

Conclusión: el teorema del coordinador vale. Hay dos pruebas de la aciclicidad: la suya (convexidad tropical y colapso) y el Lema 3 (fibras verticales).
Las dos sirven sin PG, porque el Paso 4 y el Paso 5 no usan PG.
Su conjetura final ("(a) vale para todo arreglo, sin PG") es el Teorema A de aquí: **probado**. La pieza nueva es el Lema 2, que no usa PG.

**Lema de la pista (b), rehecho (probado).** Sean `F, F'` regiones con cajas `t, t'`. Sea `F ⊆ S_i(c_p)`, `t'_i ≥ t_i` y `t'_j ≤ t_j` para `j ≠ i`.
Entonces `F' ⊆ S_i(c_p)`.
Prueba. Sean `f ∈ F`, `f' ∈ F'` y `d = f' − f`. Si una recta `q` tiene a `f` en el sector `α` y a `f'` en el sector `β ≠ α`, entonces `d_β > d_α`.
Suponé `F'` en el sector `j ≠ i` de `p`. Entonces `d_j > d_i`. Sea `k` el tercer índice.
Como `t'_i ≥ t_i` y `p` salió del sector `i`, otra recta entró al sector `i`. No viene de `j`, porque daría `d_i > d_j`. Viene de `k`: `d_i > d_k`.
Como `t'_j ≤ t_j` y `p` entró al sector `j`, otra recta salió del sector `j`. No va a `i`. Va a `k`: `d_k > d_j`.
Queda `d_k > d_j > d_i > d_k`. Absurdo. ∎

## 5. Sin posición general: enunciado exacto

**5.1 Qué vale siempre.** El Teorema A no pide nada. `Γ_A` es puro y su numerador es `K_A`.
Lo que puede fallar es la lectura matroidal: `Φ_A` puede no ser `Φ_N` para ningún espacio lineal `N`.
El enunciado correcto es el Teorema B′: la hipótesis es `Φ_A = Φ_N`. Es una condición finita sobre el complejo.

**5.2 Ápice sobre otra recta y rayos superpuestos.** Son el mismo fenómeno.
`c_q ∈ ρ_j(c_p)` equivale a `ρ_j(c_q) ⊂ ρ_j(c_p)`. Pasa si y solo si `c_q − c_p` es un múltiplo negativo de `e_j`.

**Regla del haz (probado salvo detalles).** Sean `c_1, …, c_k` sobre una recta de dirección `e_j`, con `c_{l+1} ∈ ρ_j(c_l)`.
Sobre el rayo común: el vértice `c_l` tiene `P ⊇ {1,…,l}` y la arista `[c_l, c_{l+1}]` tiene `P ⊇ {1,…,l}`.
Si ninguna otra recta toca la semirrecta cerrada `c_2 − t e_j` (`t ≥ 0`), los soportes son esos conjuntos exactos.
La suma alternada es telescópica: `[1] − [1] + [12] − [12] + … + [1…k] = [1…k]`.
Entonces el haz aporta **una recta de `k` puntos** a `N`. Así salen rectas de 4 puntos o más.
Las otras rectas pueden cruzar `ρ_j(c_1)` entre `c_1` y `c_2`. Cada cruce así es una recta común de `N` por el punto 1.
Detalle pendiente: escribir el caso general con varios haces y cruces en los otros rayos. Ver el caso escrito en la sección 7.

**5.3 Contraejemplo (falso: "colineal ⟺ concurrente" sin PG).** `ejemplos.py`, caso E2.
Ápices `p=(0,0)`, `q=(−2,0)`, `r=(−3,2)`, `r'=(−5,3)`. El ápice `q` está sobre el rayo oeste de `p`.
Las rectas `r` y `r'` cruzan el rayo compartido después de `q`. Los conjuntos concurrentes son `{p,q,r}`, `{p,q,r'}` y `{r,r'}`.
No forman un espacio lineal: el par `{p,q}` está en dos. `Φ_A = [pqr] + [pqr'] − [pq] + [rr'] − [r] − [r']`.
`Γ_A` sigue siendo puro (Teorema A). Con pesos `(2,1,3,2)` su función de Hilbert es `(1,3,5,5,3,1)`.
Lectura: `Φ_A` es la suma formal del triángulo con puntos `{p,q}`, `r`, `r'`. El arreglo ve a `p` y `q` como un solo punto.

**5.4 Rectas degeneradas (ápice en el infinito).** Una recta ordinaria `y = β` es el límite de `L_c` con `c = (R, β)`, `R → +∞`.
Una clase de rectas horizontales `y = β_1 < … < β_k` se realiza con los ápices `(R, β_l)` sobre una misma vertical lejana.
Es un haz: los rayos sur se superponen. La regla del haz da una recta de `k` puntos en `N`.
Esa recta es la esquina `(0 : −∞ : −∞)` del plano tropical compactificado, por donde pasan todas las horizontales.
Igual para las verticales (ápices `(α_l, R)`) y las diagonales (ápices `(γ_l − R, −R)`).
Entonces las rectas degeneradas no piden un teorema nuevo: el Teorema A y el Teorema B′ las cubren.
Si los ápices lejanos se ponen en posición general, la clase no es una recta de `N`: es un conjunto en posición libre (sección 6).

**5.5 Casos sin lectura matroidal.** Todos los ápices sobre un rayo: `I_A = R` y `Γ_A` vacío (`ejemplos.py`, E5).

## 6. Familias infinitas en posición general

### 6.1 Uniforme

**Teorema U (probado).** Los ápices `c_p = (p, −p)`, `p = 1,…,m`, con `m ≥ 4`, están en PG y `N_A = U_{3,m}`.
Luego la conjetura de Stanley vale para el dual de `U_{3,m}` con clases paralelas de tamaños arbitrarios.

Prueba. Los `x`, los `y` y los `x − y = 2p` son distintos. Para `p < q`: `u = c_q − c_p = (q−p, p−q, 0)`.
Entonces `u_1 > u_3 > u_2`. Por el Hecho 1, `v_{pq} = c_p − (u_3 − u_2) e_2 = (p, −q)`.
Los puntos `(p,−q)` son distintos para pares distintos. No hay puntos triples. ∎

Esto completa la Proposición 3.3 de `general`, que estaba "probado salvo detalles".

### 6.2 Redes de tres direcciones

Sean `X, Y, G` conjuntos finitos de enteros, con `|X| + |Y| + |G| ≥ 4`.
**Definición.** `N(X,Y,G)` es el espacio lineal con puntos `A_y` (`y ∈ Y`), `B_x` (`x ∈ X`), `C_g` (`g ∈ G`).
Sus rectas de 3 puntos son las ternas `{A_y, B_x, C_g}` con `x − y = g`. Los demás pares son rectas de 2 puntos.
Es un espacio lineal: dos puntos de una terna determinan el tercero.

Lectura: es la matroide del arreglo de rectas `y = y_i`, `x = x_j`, `x − y = g_k`, con cada clase paralela puesta en posición libre.

**Teorema C (probado).** `N(X,Y,G)` es `N_A` para un arreglo en posición general.
Escribí `Y = {y_1 < … < y_s}`, `X = {x_1 < … < x_r}`, `G = {g_1 < … < g_t}`. Sea `μ` el máximo valor absoluto de esos enteros.
Sea `R > 3μ + r + s + t`. Los ápices son:
`A_i = (R − i, y_i)`, `B_j = (x_j, R − j)`, `C_k = (g_k − R + k, −R + k)`.

**Corolario C (probado).** Para todo `X, Y, G` y todo vector de pesos, el vector `h` del dual de `(N(X,Y,G), a)` es una O-sucesión pura.

Prueba del Teorema C. *PG.* Dentro de la clase `A`: `x = R − i` decrece, `y = y_i` crece, `x − y` decrece. Son distintos.
Clase `B`: `x = x_j` crece, `y = R − j` decrece, `x − y` crece. Clase `C`: `y = −R + k` crece, `x = g_k − R + k` crece, `x − y = g_k` crece.
Entre clases: `R` grande separa los valores. Por ejemplo `R − i > μ ≥ x_j` y `R − i − y_i > μ ≥ g_k`.
*Cruces.* Uso el Hecho 1 con `u = c_q − c_p = (dx, dy, 0)`.

| Par | `u = (dx, dy, 0)` | Orden | Cruce |
|---|---|---|---|
| `A_i, A_{i'}`, `i < i'` | `(−(i'−i), y_{i'} − y_i, 0)` | `u_2 > u_3 > u_1` | `c_p − (u_3−u_1) e_1 = (R − i', y_i)` |
| `B_j, B_{j'}`, `j < j'` | `(x_{j'} − x_j, −(j'−j), 0)` | `u_1 > u_3 > u_2` | `c_p − (u_3−u_2) e_2 = (x_j, R − j')` |
| `C_k, C_l`, `k < l` | `(g_l − g_k + l − k, l − k, 0)` | `u_1 > u_2 > u_3` | `c_p − (u_2−u_3) e_3 = (g_k − R + l, −R + l)` |
| `A_i, B_j` | `(x_j − R + i, R − j − y_i, 0)` | `u_2 > u_3 > u_1` | `c_p − (u_3−u_1) e_1 = (x_j, y_i)` |
| `A_i, C_k` | `(g_k + k + i − 2R, −R + k − y_i, 0)` | `u_3 > u_2 > u_1` | `c_p − (u_2−u_1) e_1 = (g_k + y_i, y_i)` |
| `B_j, C_k` | `(g_k − R + k − x_j, −2R + k + j, 0)` | `u_3 > u_1 > u_2` | `c_p − (u_1−u_2) e_2 = (x_j, x_j − g_k)` |

En cada fila `c_p` es el primer ápice del par. Los órdenes usan `R > 3μ + r + s + t`.
*Coincidencias.* Los cruces mixtos tienen `|x| ≤ 2μ` y `|y| ≤ 2μ`.
Un cruce `A_iA_{i'}` tiene `x = R − i' > 2μ` y `|y| ≤ μ`. Un cruce `B_jB_{j'}` tiene `y = R − j' > 2μ`. Un cruce `C_kC_l` tiene `y = −R + l < −2μ`.
Luego un cruce de tipo `AA`, `BB` o `CC` no coincide con un cruce de otro tipo.
Dos cruces distintos del mismo tipo `AA` son puntos distintos: `(R − i', y_i)` determina `(i, i')`. Igual para `BB` y `CC`.
Cruces mixtos: `A_iB_j = (x_j, y_i)`, `A_iC_k = (g_k + y_i, y_i)`, `B_jC_k = (x_j, x_j − g_k)`.
Dos cruces mixtos del mismo tipo son distintos. `A_iB_j = A_{i'}C_k` pide `i = i'` y `x_j = g_k + y_i`.
`A_iB_j = B_{j'}C_k` pide `j = j'` y `y_i = x_j − g_k`. `A_iC_k = B_jC_{k'}` pide `g_k + y_i = x_j` y `y_i = x_j − g_{k'}`, luego `k = k'`.
En los tres casos la condición es `x_j − y_i = g_k`, y entonces los tres cruces coinciden.
Luego los bloques de 3 puntos son las ternas `{A_i, B_j, C_k}` con `x_j − y_i = g_k`. Aplicá el Teorema B. ∎

Control: `familias.py`, 147 de 147 ternas `(X,Y,G)` al azar (clases de 1 a 4 puntos). En 15 de ellas, además, pesos al azar.

**Novedad.** Sea `X = Y = {1,…,k}` y `G = {0}`, con `k ≥ 3`. Entonces `N(X,Y,G)` tiene `2k+1` puntos.
Tiene `k` rectas de 3 puntos por el punto `C_0`. Es la geometría 3 del catálogo de 7 puntos cuando `k = 3`.
- No es uniforme.
- No es gráfica: una matroide gráfica simple de rango 3 es una restricción de `M(K_4)` y tiene a lo sumo 6 puntos.
- No es transversal: tres rectas cíclicas `F_1,F_2,F_3` por un punto violan la desigualdad de Mason e Ingleton.
  `r(F_1∩F_2∩F_3) = 1`, pero `Σ r(F_i) − Σ r(F_i∪F_j) + r(F_1∪F_2∪F_3) = 6 − 9 + 3 = 0`.
- No cumple la hipótesis del Corolario B1 del proyecto: el punto `C_0` está en `k ≥ 3` rectas de 3 puntos.
Con `X = Y = {0,…,k−1}` y `G = {−(k−1),…,k−1}`: `4k−1` puntos y `k^2` rectas de 3 puntos. Cada par `A,B` está en una.
Con pesos uno y rectas de a lo sumo 3 puntos, el dual es una matroide "paving": ese caso ya era conocido (Merino y otros, 2012).
La novedad está en los pesos arbitrarios. No revisé la literatura completa. Comparé solo con los casos listados por el coordinador.

**Cierre por restricción (probado).** Si `S = N_A` en PG, toda restricción de `S` con 4 o más puntos es `N_{A'}`: borrá ápices.

### 6.3 Bosques de ternas (pedido del coordinador)

Sea `N` un espacio lineal con rectas de a lo sumo 3 puntos. Sus ternas son las rectas de 3 puntos.
El **grafo de incidencia** tiene un nodo por punto y un nodo por terna. Une cada terna con sus tres puntos.
`N` es un **bosque de ternas** si ese grafo no tiene ciclos. Equivale a: el hipergrafo de ternas es acíclico de Berge.
Equivale a: las ternas se ordenan de modo que cada una comparte a lo sumo un punto con la unión de las anteriores.

**Teorema F (probado).** Todo bosque de ternas con 4 puntos o más es `N_A` para un arreglo en posición general.
Los roles de los tres puntos de cada terna se eligen como se quiera.

**Corolario F (probado).** Para todo bosque de ternas y todo vector de pesos, el vector `h` del dual es una O-sucesión pura.
Ejemplos: estrellas de `k` ternas por un punto, cadenas de ternas, árboles de ternas, con puntos sueltos agregados.

Comparación con el Corolario B1 del proyecto (cada punto en a lo sumo dos ternas): las clases son incomparables.
Una estrella de 3 ternas es un bosque y no cumple B1. `M(K_4)` cumple B1 y sus 4 ternas forman un ciclo.
Las redes del Teorema C tampoco están contenidas: `X = Y = {0,1}`, `G = {−1,0,1}` tiene un ciclo de ternas.

Prueba del Teorema F. *Bloque con roles.* Sea `ρ` una biyección de `{p_1,p_2,p_3}` en `{1,2,3}`.
Si hay un punto `v` y números `τ_i > 0` con `c_{p_i} = v + τ_i e_{ρ(p_i)}`, las tres rectas pasan por `v`.
En ese caso las tres rectas completas `c_{p_i} + R e_{ρ(p_i)}` son concurrentes.
Eso equivale a una ecuación lineal `Ψ_ρ(c_{p_1}, c_{p_2}, c_{p_3}) = 0`. Con roles `(1,2,3)`: `Ψ = x_2 − y_1 − x_3 + y_3`.
(Es la ecuación `x_SO − y_SO = x_N − y_E` del coordinador.)
**(D)** Mover un solo punto `p_i` en la dirección `e_d` cambia `Ψ_ρ` si y solo si `d ≠ ρ(p_i)`.
Razón: la recta completa de `p_i` pasa a una paralela distinta. Las otras dos siguen cortándose en un solo punto.
*Parámetros.* Elegí una biyección `π_l : T_l → {1,2,3}` para cada terna `T_l`.
Parámetros: un número `τ_{l,u} > 0` por cada incidencia (terna `T_l`, punto `u ∈ T_l`), y un vector de `R^2` por cada componente del grafo de incidencia.
Posiciones: cada terna tiene un centro `v_l` y cada punto un ápice `c_u`, con la regla `c_u = v_l + τ_{l,u} e_{π_l(u)}` en cada incidencia.
El grafo es un bosque. La regla fija todas las posiciones de una componente a partir de la posición de un nodo, que es el vector de la componente.
El espacio de parámetros `Ω` es un abierto no vacío. Las posiciones son funciones afines de los parámetros.
**(M)** Sea `ε = (l,u)` una incidencia. Al quitarla, su componente se parte en dos lados.
Subir `τ_ε` traslada el lado de `u` por `e_{π_l(u)}` respecto del lado de `T_l`. No cambia posiciones relativas dentro de cada lado.
Razón: la diferencia de posiciones de dos nodos es la suma, sobre el camino que los une, de `± τ_ε e_{π_ε}`.
Para todo parámetro de `Ω`, las tres rectas de cada terna `T_l` pasan por `v_l`, con tres rayos de direcciones distintas.
*Funcionales malos.* (U1) `φ_j(c_p − c_q)` para `p ≠ q` y `j = 1,2,3`, con `φ_1 = y`, `φ_2 = x`, `φ_3 = x − y`. El núcleo de `φ_j` es `R e_j`.
(U2) `Ψ_ρ(c_p, c_q, c_r)` para cada trío `{p,q,r}` que no es una terna y cada biyección `ρ`.
Son finitos. Cada uno es una función afín sobre `Ω`. Afirmación: ninguno es idénticamente nulo.
Con la afirmación: elegí un parámetro de `Ω` fuera de esos hiperplanos. Entonces el arreglo está en PG, por (U1).
Cada terna es un bloque (Hecho 2). Si un trío `{p,q,r}` fuera concurrente en `v`, entonces `v` no es un ápice (Hecho 1).
Cada recta pasa por `v` con un rayo, y las tres direcciones son distintas (Hecho 2). Eso da una biyección `ρ` con `Ψ_ρ = 0`.
Por (U2), el trío es una terna. Luego los bloques de 3 puntos son las ternas, y `N_A = N`.
*Prueba de la afirmación, (U1).* Si `p` y `q` están en componentes distintas, trasladá la componente de `p`: `φ_j` cambia.
Si están en la misma: el camino de `p` a `q` empieza con dos incidencias `(l,p)` y `(l,u)` de una misma terna.
Sus direcciones `π_l(p)` y `π_l(u)` son distintas. Por (M), las derivadas de `c_p − c_q` son `± e_{π_l(p)}` y `± e_{π_l(u)}`.
`φ_j` anula una sola dirección. Una de las dos derivadas de `φ_j(c_p − c_q)` no es cero.
*Prueba de la afirmación, (U2).* Si un punto `z` del trío está solo en su componente, trasladá esa componente por `e_d` con `d ≠ ρ(z)`. Usá (D).
Si no, los tres están en una componente. Sea `μ` el nodo mediano: el único nodo común a los tres caminos entre pares.
Para `z ≠ μ` en el trío, toda incidencia del camino de `μ` a `z` separa a `z` de los otros dos.
Por (M) y (D), subir `τ_ε` en una incidencia así cambia `Ψ_ρ` si `π_ε ≠ ρ(z)`.
Suponé que `Ψ_ρ` no depende de ningún parámetro. Entonces todas las incidencias del camino de `μ` a `z` tienen dirección `ρ(z)`.
Dos incidencias consecutivas en un nodo de terna tienen direcciones distintas. Luego el camino no atraviesa ningún nodo de terna.
Un camino de `μ` a un punto `z ≠ μ` que no atraviesa ternas tiene longitud 1, y entonces `μ` es una terna que contiene a `z`.
Si `μ` es un punto, algún `z ≠ μ` da una contradicción. Si `μ` es una terna, los tres puntos están en `μ`: el trío es una terna. Absurdo. ∎

Control: los bosques de ternas de los catálogos salen realizables en el censo exacto de la sección 8.3.

## 7. Redes con haces: tres rectas de cualquier tamaño (sin PG)

**Definición.** `N^h(X,Y,G)` tiene los mismos puntos que `N(X,Y,G)`.
Sus rectas son: las tres clases `A = {A_y}`, `B = {B_x}`, `C = {C_g}` y las ternas `{A_y, B_x, C_g}` con `x − y = g`.
Los demás pares son rectas de 2 puntos. Se pide que ninguna recta contenga todos los puntos.
Lectura: es la matroide lineal del arreglo de rectas reales `y = y_i`, `x = x_j`, `x − y = g_k`.
Tres rectas son dependientes si son concurrentes o paralelas. Tres pendientes cualesquiera se llevan a estas por un cambio afín.

**Teorema H (probado salvo detalles).** Sea `R > 3μ`. El arreglo `A_i = (R, y_i)`, `B_j = (x_j, R)`, `C_k = (g_k − R, −R)` cumple `Φ_A = Φ_{N^h(X,Y,G)}`.
Por el Teorema B′, `Γ_A` certifica `(N^h(X,Y,G), a)` para todo `a`.

**Corolario H (probado salvo detalles).** La conjetura de Stanley vale, con todos los pesos, para el dual de la matroide de un arreglo de rectas reales con a lo sumo tres pendientes.
Esa clase tiene rectas de cualquier tamaño (las tres clases paralelas).

Prueba (conteo de celdas). *Rayos.* `A_i`: oeste `y = y_i, x ≤ R`; sur `x = R, y ≤ y_i`; noreste.
`B_j`: sur `x = x_j, y ≤ R`; oeste `y = R, x ≤ x_j`; noreste. `C_k`: noreste `x − y = g_k`; oeste `y = −R, x ≤ g_k − R`; sur.
*Cruces en la ventana.* Oeste de `A_i` con sur de `B_j`: `(x_j, y_i)`. Oeste de `A_i` con noreste de `C_k`: `(g_k + y_i, y_i)`.
Sur de `B_j` con noreste de `C_k`: `(x_j, x_j − g_k)`. Coinciden si y solo si `x_j − y_i = g_k`.
*Haces.* Los rayos sur de los `A_i` se superponen sobre `x = R`. Los rayos oeste de los `B_j`, sobre `y = R`. Los rayos oeste de los `C_k`, sobre `y = −R`.
*No hay más cortes.* Los rayos noreste de `A_i` y de `B_j` viven en `x > R` o `y > R`. Allí solo hay rayos noreste, que son paralelos.
Los rayos sur de `C_k` viven en `y < −R`. Allí solo hay rayos sur, que son paralelos.
El rayo noreste de `C_k` corta `x = R` en `y = R − g_k > y_s` y corta `y = R` en `x = R + g_k > x_r`. No toca los haces.
El rayo oeste de `A_i` no llega a `y = −R` ni a `y = R`. El rayo sur de `B_j` corta `y = −R` en `x_j > g_k − R`. No toca el haz `C`.
*Vértices y soportes.* En la ventana: `(x_j, y_i)` con `P = {A_i, B_j}` o `{A_i, B_j, C_k}`; `{A_i, C_k}`; `{B_j, C_k}`.
En los haces: `(R, y_i)` con `P = {A_i, …, A_s}`; `(x_j, R)` con `P = {B_j, …, B_r}`; `(g_k − R, −R)` con `P = {C_k, …, C_t}`.
*Aristas acotadas.* Sobre el rayo oeste de `A_i`: una por cada vértice de ventana, con `P = {A_i}`. Igual para `B_j` y `C_k`.
Sobre `x = R`: los tramos entre ápices consecutivos, con `P = {A_{i+1}, …, A_s}`. Igual sobre `y = R` y sobre `y = −R`.
Las demás celdas de dimensión 1 no son acotadas.
*Suma.* Cada haz aporta `Σ_{i≥1} [A_i…A_s] − Σ_{i≥2} [A_i…A_s] = [A_1…A_s]`.
El coeficiente de `[{p}]` es menos la cantidad de bloques de ventana por `p`. Eso es `−(d_p − 1)` si la clase de `p` tiene 2 puntos o más.
Si la clase tiene un punto, el haz aporta `+[{p}]` y no hay recta de clase. También queda `−(d_p − 1)`.
Luego `Φ_A = Φ_{N^h(X,Y,G)}`. ∎

Detalle pendiente: la lista de celdas acotadas está afirmada a partir de la lista de cortes; no la deduje paso a paso del Lema 1.
Control: `familias.py`, 147 de 147 ternas `(X,Y,G)` dan `Φ_A = Φ_{N^h}`; 13 con pesos al azar y vector `h` por borrado-contracción.
Variante sin controlar: cada clase puede ir en haz o en posición libre, por separado.

## 8. Cómputo

### 8.1 Verificación de los teoremas

Código propio: `arreglo.py`. Las celdas salen de la triangulación de alcobas, sin suponer PG.
El vector `h` sale de `geom.hvec_recursivo` (borrado-contracción) y, para `n ≤ 14`, también de `geom.hvec_subsets` (subconjuntos generadores).

| Prueba | Programa | Casos | Fallas |
|---|---|---:|---:|
| Teorema A en PG: artiniano, puro, cajas distintas, Hilbert = conteo de celdas | `verificar.py gen` | 1.500 | 0 |
| Teorema A con coordenadas repetidas | `verificar.py deg` | 1.500 | 0 |
| Teorema A con haces forzados | `verificar.py haz` | 1.500 | 0 |
| Teorema B/B′: si `Φ_A` es matroidal, Hilbert = `h(N,a)` y `β_A = h_{n−3}` | los tres modos | 3.075 | 0 |
| Lema 2 directo (mcm), sin PG | `control_fino.py` | 4.188 celdas | 0 |
| Lema 3 directo: `χ(X_{≤b}) = 1` y `X_{≤b}` conexo, para todo `b` | `control_fino.py` | 87.323 valores de `b` | 0 |
| Teorema C y Teorema H | `familias.py` | 147 + 147 | 0 |

Parámetros: 3 a 7 rectas, pesos hasta 3, cajas de lado hasta 11. Registros: `verificar_*.txt`, `control_fino.txt`, `familias.txt`.
En PG, 717 de 1.500 casos tienen rectas de 3 puntos.

### 8.2 Realizabilidad en los catálogos

Criterio: un arreglo realiza `S` si `Φ_A = Φ_S` (Teorema B′). Con PG: `S = N_A` (Teorema B).
Búsqueda sin PG: `realizar.py` (muestreo de ápices enteros, tres modos) y `buscar.py` (recocido dirigido).
En PG: censo exacto por programas lineales (sección 8.3). Cada hallazgo se volvió a controlar.

| Puntos | Geometrías | Con rectas ≤ 3 | Realizadas en PG | Realizadas (con o sin PG) | Sin arreglo hallado |
|---:|---:|---:|---:|---:|---|
| 4 | 2 | 2 | 2 | 2 | ninguna |
| 5 | 4 | 3 | 3 | 4 | ninguna |
| 6 | 9 | 6 | 6 | 9 | ninguna |
| 7 | 23 | 14 | 12 | 21 | 14(no-Fano), 21(Fano) |
| 8 | 68 | 32 | 28 | 57 | 27, 28(no-Fano), 44(no-Fano), 51(Fano), 52(no-Fano), 53, 54(Fano), 56, 59(no-Fano), 60, 61 |

Los números entre paréntesis indican una restricción a 7 puntos isomorfa a Fano o a no-Fano.
Los números de geometría son los índices de `catalog3_8.pkl`. Registros: `real_m.txt`, `buscar_*.txt`, `censo_pg_m.txt`, `tabla.txt`.
La columna "Realizadas en PG" es exacta (sección 8.3). La columna "con o sin PG" es una cota inferior: sin PG solo hay búsqueda.

Lectura de la tabla:
- Hasta 6 puntos, las 15 geometrías se realizan. `universal.py` había hallado un tipo universal en esas 15.
- 7 puntos: se realizan 21 de 23. Las dos que faltan son el plano de Fano y el plano no-Fano. Ninguna tiene tipo universal (sección 9).
  Entonces, hasta 7 puntos: una geometría tiene tipo universal si y solo si un arreglo la realiza (**evidencia**: los 21 arreglos son cómputo).
  `universal.py` había hallado tipos para las geometrías 0 a 13. Los arreglos dan además las geometrías 15 a 20 y 22.
- `M(K_4)` (6 puntos, geometría 7) se realiza en PG: ápices `(0,0),(6,2),(1,4),(2,6),(3,1),(4,5)`.
- Rectas de 4 puntos o más: siempre piden rayos superpuestos (Hecho 2). Se realizan muchas: hasta una recta de 7 puntos en 8 puntos.
- 8 puntos: 57 de 68. De las 11 que faltan: 4 no tienen tipo universal (sección 9: 44, 54, 59, 60).
  Otras 3 tienen rectas ≤ 3 y no se realizan en PG (28, 51, 52); sin PG quedan abiertas.
  Quedan 4 sin decidir, todas con una recta de 4 puntos: 27, 53, 56, 61.

Comparación con el Corolario B1 del proyecto (cada punto en a lo sumo dos rectas de 3 puntos): los arreglos cubren además geometrías con puntos en 3 o más rectas de 3 puntos.
Ejemplos: 7 puntos, geometrías 3, 6, 11 y 15, todas realizadas en PG. No comparé la lista completa de B1 contra la tabla.

### 8.3 Censo exacto en PG (reformulación del coordinador)

**Reformulación (probado).** Tres ápices forman un bloque si y solo si, con roles (E, N, SO):
`x_SO < x_N < x_E`, `y_SO < y_E < y_N` y `x_SO − y_SO = x_N − y_E`.
Prueba: un bloque en `v` pide `c = v + τ e_j` con `τ > 0` y tres direcciones distintas (Hechos 1 y 2).
El rol E es `c = v + τ(1,0)`, el rol N es `c = v + τ(0,1)` y el rol SO es `c = v + τ(−1,−1)`. Eliminá `v`. ∎

**Método (`censo_pg.py`).** Se recorre el árbol de asignaciones de roles, 6 por terna. La primera terna se fija por la simetría `S_3` de las direcciones.
Cada nodo es un programa lineal con margen 1 en las desigualdades (inocuo por escala). Un nodo no factible se poda.
Si ninguna hoja es factible, la geometría no es realizable en PG.
Si una hoja es factible, se toma una combinación entera positiva de vértices y se verifica exacto con los Hechos 1 y 2.
Hasta 8 puntos, ninguna hoja factible quedó sin punto genérico. En 9 puntos pasó en tres geometrías (ver abajo).
Los 46 arreglos hallados se verificaron además con pesos al azar por una vía sin grilla (`verif_censo.py`): 0 fallas.
Los casos negativos se repitieron con cota de caja `10^6`: mismo resultado.

| Puntos | Con rectas ≤ 3 | Realizables en PG | No realizables en PG |
|---:|---:|---:|---|
| 4 | 2 | 2 | – |
| 5 | 3 | 3 | – |
| 6 | 6 | 6 | – |
| 7 | 14 | 12 | 14 (no-Fano), 21 (Fano) |
| 8 | 32 | 28 | 28, 51, 52 (contienen a Fano o a no-Fano), 60 |
| 9 | 163 | 140 | 23: 10 contienen a Fano o a no-Fano; 13 no (232, 258, 260, 262, 292, 293, 295, 296, 314, 315, 323, 349, 375) |

Estado: **evidencia** (cómputo exacto; la parte negativa depende del resolvedor HiGHS en coma flotante).
9 puntos (`catalog3_9.pkl`, 383 geometrías): censo completo en varias pasadas (`censo_pg_9*.txt`, `resumen9.py`).
En 20 de los 23 casos negativos ninguna asignación de roles es factible.
En 3 (260, 262, 293) hay asignaciones factibles, pero todas fuerzan dos ápices con una coordenada igual. Eso viola PG.
Esas tres son candidatas a realizarse sin PG. No lo probé.
Los arreglos de 9 puntos se verificaron solo con el criterio exacto de PG al hallarlos, no con pesos.
Las geometrías 30, 41 y 42 de 8 puntos resultaron realizables en PG. El recocido no las había hallado.
La geometría 60 es el plano afín `AG(2,3)` menos un punto (8 rectas de 3 puntos, 3 por cada punto). Tampoco tiene tipo universal (sección 9).

## 9. Obstrucciones: Fano, no-Fano y un criterio de coloreos

**Criterio (probado, condición necesaria).** Si `S` tiene tipo universal, entonces para todo `a` y todo grado `j`:
la clausura de `TT(a)` tiene al menos `h_j(S,a)` monomios de grado `j`.
`TT(a)` es el conjunto de monomios `(a(X)−1, a(Y)−1, a(Z)−1)` sobre los coloreos sin recta de tres colores.
Prueba: por el Lema 4.1 de `general`, cada cara de un tipo universal es un coloreo así. El certificado está en la clausura de `TT(a)`. ∎

**Proposición NF (probado).** El plano no-Fano no tiene tipo universal. Luego ningún arreglo lo realiza, con o sin PG.
Prueba. No-Fano es Fano menos la recta `{a,b,c}`. Tiene 7 puntos y `h = (1,3,6,10,9)`.
`h_3 = 10` pide que `xyz` divida a una cara. Hace falta una cara con clases de tamaños 3, 2, 2 en algún orden.
Por el Lema 4.1 de `general`, ninguna recta de 3 puntos de no-Fano lleva los tres colores de esa cara.
Por la Proposición 4.2 de `general`, ese coloreo tiene en Fano una recta de tres colores. Tiene que ser `{a,b,c}`.
Sean `X, Y, Z` los colores de `a, b, c`. Los otros cuatro puntos son `d, e, f, g`.
Las rectas por `a` cortan `{d,e,f,g}` en un emparejamiento perfecto. Igual por `b` y por `c`. Son los tres emparejamientos de un conjunto de 4.
Un par del emparejamiento de centro de color `κ` no puede llevar los dos colores distintos de `κ`.
Los cuatro puntos llevan tamaños 2, 1, 1: un color `W` dos veces y colores `U`, `V` una vez.
El par `{U,V}` está en un emparejamiento. Los otros dos emparejamientos tienen cada uno un par `{W,U}` y un par `{W,V}`.
Un emparejamiento así es válido solo si su centro tiene color `W`: el centro `V` prohíbe `{W,U}` y el centro `U` prohíbe `{W,V}`.
Los dos centros tienen colores distintos. Uno de los dos no es `W`. Absurdo. ∎
Control: `obstruccion.py`: con pesos uno, la clausura de `TT` tiene 9 monomios de grado 3 y `h_3 = 10`. Igual para Fano (126 coloreos).

**Fano (probado, condicional a la Proposición 4.2 de `general`).** Fano no tiene tipo universal. El Teorema B′ da un tipo universal a toda geometría realizada.
Luego ningún arreglo realiza Fano, con o sin PG. La búsqueda dirigida no bajó de costo 2.

**Más obstrucciones (evidencia: cómputo exacto y finito, sin prueba escrita).** `obstruccion.py`:
- 8 puntos, geometría 60 (8 rectas de 3 puntos): falla con pesos uno en grado 3 (9 < 10).
- 8 puntos, geometrías 44, 54, 59: fallan con pesos en `{1,2}` en grado 6 (27 < 28). Contienen a Fano o a no-Fano.
- 8 puntos, geometrías 27, 28, 30, 41, 51, 52, 53, 56, 61: sin obstrucción con pesos en `{1,2}`.

**Restricción (probado).** La realizabilidad en PG pasa a restricciones. Luego toda geometría que contiene a Fano o a no-Fano no se realiza en PG.

## 10. Qué queda abierto

1. Caracterizar las geometrías con `Φ_A = Φ_S`. En PG son las matroides de colinealidad tropical de configuraciones genéricas de puntos.
   Dato del censo: con rectas ≤ 3 y hasta 9 puntos, las no realizables en PG son 2, 4 y 23 (7, 8 y 9 puntos).
   Obstrucciones mínimas vistas: Fano, no-Fano y la geometría 60 de 8 puntos (`AG(2,3)` menos un punto). Falta la lista de 9 puntos.
2. Decidir sin PG las geometrías 27, 53, 56, 61 de 8 puntos (tienen una recta de 4 puntos) y 28, 51, 52.
   Un censo exacto sin PG pide tratar los haces en el programa lineal.
3. ¿Toda geometría con tipo universal viene de un arreglo? Vale hasta 7 puntos (sección 8.2).
4. La regla del haz en general (sección 5.2) y el Teorema H paso a paso desde el Lema 1.
5. ¿La realizabilidad sin PG pasa a restricciones? ¿El tipo universal pasa a restricciones?
6. Enlace con la Conjetura T de `general`: probar que agregar una recta tropical es un paso tropical válido (su Enunciado 5.1 bis).
   El Teorema A da el certificado de cada prefijo. Falta escribir la firma y la regla de la recta.
7. Rectas con el ápice en el borde del plano tropical compactificado, tratadas directamente y no como haces lejanos.
8. Revisión independiente de los Lemas 2 y 3. Son el corazón de la prueba.

## 11. Archivos

- `arreglo.py`: celdas, tipos estrictos, `Φ_A`, `I_A`, `Γ_A`, lectura matroidal, vector `h`.
- `verificar.py`: Teoremas A y B′ en tres modos. `control_fino.py`: Lemas 2 y 3 directos.
- `realizar.py`: muestreo sobre los catálogos. `buscar.py`: recocido dirigido. `tabla.py`: arma la tabla.
- `familias.py`: Teoremas U, C y H. `ejemplos.py`: casos sin PG (sección 5).
- `censo_pg.py`, `censo_todo.py`, `resumen9.py`: censo exacto en PG por programas lineales. `verif_censo.py`: verificación con pesos, sin grilla.
- `obstruccion.py`: criterio de coloreos. `univ_caso.py`: corre `universal.py` de `general` sobre una geometría (corte por tiempo en no-Fano).
- `PRUEBA_COORDINADOR.md`: prueba del coordinador, sin cambios.
- `INTENTOS.md`: intentos y vías descartadas.
- `registros/`: salidas. `real_m.txt` lista un arreglo por geometría realizada.
