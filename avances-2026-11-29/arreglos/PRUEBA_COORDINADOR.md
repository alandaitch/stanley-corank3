# Teorema de arreglos tropicales: prueba de la IA coordinadora

Fecha: 29 de noviembre de 2026.
Estado: prueba escrita por la IA coordinadora. Versión 2 (Hecho 1 y Paso 5 reforzados; alcanza `m ≥ 3`). Revisión por IA: ver `revision/continuacion/arreglos-29/`. Ningún humano la revisó.
Las rutas son relativas a la carpeta base del proyecto.

## 0. Resumen

Un arreglo de rectas tropicales en posición general define un espacio lineal `N_A` con rectas de 2 o 3 puntos.
El teorema da un certificado explícito para `(N_A, a)` con **todo** vector de pesos `a`.
La prueba usa una resolución celular (Bayer y Sturmfels) y la convexidad tropical.
Consecuencia: la conjetura de Stanley vale, con todos los pesos, para toda matroide de corrango 3 cuyo dual se simplifica a un `N_A`.

## 1. Marco

- Plano tropical: `P = R^3 / R(1,1,1)`. Un punto es `q = (q_1, q_2, q_3)` módulo sumar una constante.
- Recta tropical de ápice `c` (convención max): `L_c = { q : max_j (q_j − c_j) se alcanza al menos dos veces }`.
- Sector abierto `i` de `c`: `S_i(c) = { q : q_i − c_i > q_j − c_j para todo j ≠ i }`. Los tres sectores abiertos y `L_c` parten `P`.
- `L_c` es la unión del ápice `c` y de tres rayos abiertos `ρ_j(c) = { c − t e_j : t > 0 }`, `j = 1, 2, 3`. El rayo `ρ_j(c)` separa los otros dos sectores.
- Arreglo `A`: rectas `L_p = L_{c_p}` para `p` en un conjunto finito de `m ≥ 3` elementos, con pesos enteros `a_p ≥ 1`. Las rectas no pasan todas por un punto; con PG y `m ≥ 4` eso es automático. La masa es `n = Σ_p a_p`.
- **Posición general (PG):** para `p ≠ p'`, los tres números `c_{p',j} − c_{p,j}` (`j = 1, 2, 3`) son distintos dos a dos.
- Celdas: el arreglo parte `P` en vértices (ápices y cruces), aristas abiertas y regiones abiertas. `X` es el complejo de las celdas **acotadas**.
- Tipo estricto: `s(q)_i = Σ { a_p : q ∈ S_i(c_p) }`. Es constante en cada celda abierta `σ`. Escribimos `s(σ)`.
- Ideal: `I_A = ⟨ x^{s(v)} : v vértice de X ⟩` en `R = k[x_1, x_2, x_3]`.

**Hecho 1 (PG).** Dos rectas del arreglo se cortan en un solo punto. Ese punto no es un ápice.
Prueba (versión 2): sea `d_j = c_{p',j} − c_{p,j}`. Nombrá los índices con `d_α > d_β > d_γ`.
Sea `q` en las dos rectas y `f_j = q_j − c_{p,j}`. Entonces `q_j − c_{p',j} = f_j − d_j`.
Si el máximo de `f` se alcanzara tres veces, `f` sería constante y el máximo de `f − d` se alcanzaría una vez.
Luego el máximo de `f` se alcanza en dos índices `i, j`, y `f_k < f_i = f_j` para el tercero.
Como `d_i ≠ d_j`, los valores `f_i − d_i` y `f_j − d_j` difieren. El máximo de `f − d` se alcanza en `k` y en uno de `i, j`; sea `i`.
Entonces `f_i − d_i = f_k − d_k > f_j − d_j`. De `f_i = f_j` sale `d_i < d_j`. De `f_i > f_k` sale `d_i > d_k`.
Luego `i = β`, `j = α`, `k = γ`, con `f_α = f_β` y `f_β − f_γ = d_β − d_γ`. Esas ecuaciones fijan `q`:
`v = c_p − (d_β − d_γ) e_γ = c_{p'} − (d_α − d_β) e_α`.
Ese punto está en las dos rectas, sobre los rayos `ρ_γ(c_p)` y `ρ_α(c_{p'})`. Los rayos tienen direcciones distintas y `v` no es un ápice. ∎

**Hecho 2 (PG).** Por un punto `v` pasan a lo sumo tres rectas del arreglo.
Prueba: si `L_c` pasa por `v` y `v` no es su ápice, entonces `c = v + t e_j` con `t > 0` para un `j`. Dos rectas con el mismo `j` tienen ápices que difieren en un múltiplo de `e_j`. Eso viola PG. ∎

**Espacio lineal `N_A`.** Los puntos son los elementos `p`. Los bloques son los conjuntos de rectas que pasan por un cruce.
Por el Hecho 1, cada par de puntos está en un solo bloque. Por el Hecho 2, cada bloque tiene 2 o 3 puntos.
Suponemos que no hay un bloque con todos los puntos. Entonces `N_A` es una matroide simple de rango 3.
`w(v)` es la masa del bloque del cruce `v`. `d_p` es la cantidad de cruces sobre `L_p`, o sea la cantidad de bloques por `p`.

Por dualidad punto–recta, `N_A` es la estructura de colinealidad tropical de los ápices:
tres ápices forman un bloque si y solo si están en una recta tropical de convención min, uno en cada rayo.

## 2. Enunciado

**Teorema.** Sea `A` un arreglo en posición general. Entonces:

(a) El complejo `X`, con las etiquetas `x^{s(σ)}`, soporta una resolución libre celular de `R / I_A`.

(b) `(1−y)^3 · Hilb(R/I_A; y) = 1 − Σ_{v cruce} y^{n − w(v)} + Σ_p (d_p − 1) y^{n − a_p} − β y^n`.
Aquí `β` es la cantidad de regiones acotadas, y `β = 1 − #cruces + Σ_p (d_p − 1)`.

(c) `Hilb(R/I_A) = H_{(N_A, a)}`. El álgebra `R/I_A` es artiniana y de nivel, con zócalo en grado `n − 3`.
El conjunto `Γ_A` de monomios fuera de `I_A` es un ideal de orden puro.
Sus máximos son los monomios `x^{s(F) − (1,1,1)}`, con `F` región acotada.

**Corolario.** Para todo vector de pesos `a`, el vector `h` de la matroide dual de `(N_A, a)` es una O-sucesión pura.
Los coloreos `φ_F(p) = sector de L_p que contiene a F` forman un tipo universal de `N_A`.

## 3. Prueba

**Paso 1 (monotonía).** Si `τ` es cara de `σ`, entonces `s(τ) ≤ s(σ)` coordenada a coordenada.
Prueba: un punto de `τ` dentro de un sector abierto tiene un entorno dentro de ese sector. Ese entorno toca `σ`. ∎

**Lema de cruce.** Recorré el rayo `ρ_j(c_p)` desde el ápice: `r(t) = c_p − t e_j`. Sea `q ≠ p`.
El rayo corta `L_q` a lo sumo una vez. Antes del corte, `r(t)` está en el sector `j` de `q`. Después está en un sector `β ≠ j` de `q`.
Prueba: sea `f_i(t) = r(t)_i − c_{q,i}`. La función `f_j` decrece con pendiente `−1`. Las otras dos son constantes y, por PG, distintas.
Sea `β` el índice de la constante mayor. `r(t)` está en `L_q` solo cuando `f_j(t) = f_β`.
Antes vale `f_j > f_β`: sector `j`. Después vale `f_j < f_β`: sector `β`. ∎

**Paso 2 (aristas).** Sea `e` una arista acotada sobre `ρ_j(c_p)`, con extremos `u` (el más cercano al ápice, o el ápice) y `u'`.
Entonces `s(e) = max(s(u), s(u'))`, coordenada a coordenada.
Prueba: sea `q ≠ p`.
- Si `L_q` no pasa por `u` ni por `u'`: la clausura de `e` es conexa y no toca `L_q`. Queda en un sector de `q`. La recta `q` cuenta igual en `s(u)`, `s(u')` y `s(e)`.
- Si `L_q` pasa por `u'`: por el lema, `e` y `u` están en el sector `j` de `q`. La recta `q` cuenta en `s(e)_j` y en `s(u)_j`.
- Si `L_q` pasa por `u` (y `u` es un cruce): por el lema, `e` y `u'` están en un sector `β ≠ j` de `q`. La recta `q` cuenta en `s(e)_β` y en `s(u')_β`.
Luego `s(e)_j = s(u)_j ≥ s(u')_j`, y `s(e)_i = s(u')_i ≥ s(u)_i` para `i ≠ j`.
Si `u` es el ápice, ninguna otra recta pasa por `u`, y `s(e) = s(u) ≥ s(u')`. ∎

**Paso 3 (regiones).** Sea `F` una región acotada. Entonces `s(F)` es el máximo, coordenada a coordenada, de `s(w)` sobre los vértices `w` de `F`.
Prueba: fijá `i` y sean `j, k` los otros índices. Sea `G_i` el conjunto de rectas `q` con `F ⊂ S_i(c_q)`.
La clausura de `F` se define con desigualdades `q_a − q_b ≤ const`. Un conjunto así es cerrado por mínimos coordenada a coordenada (de representantes).
Sea `f¹` un punto de la clausura que maximiza `q_i − q_j`, y `f²` uno que maximiza `q_i − q_k`. Normalizá los dos con `q_i = 0`.
El punto `u = min(f¹, f²)` está en la clausura y maximiza las dos diferencias a la vez.
Para `q ∈ G_i` y `f ∈ F`: `u_i − u_j ≥ f_i − f_j > c_{q,i} − c_{q,j}`, e igual con `k`. Luego `u ∈ S_i(c_q)`.
Entonces `s(u)_i ≥ Σ_{q ∈ G_i} a_q = s(F)_i`. El punto `u` está en el borde de `F`, porque maximiza una función lineal.
Si `u` es un vértice, listo. Si `u` está en una arista `e`, el Paso 2 da un extremo `w` de `e` con `s(w)_i = s(e)_i = s(u)_i`.
El Paso 1 da la otra desigualdad. ∎

Los Pasos 1 a 3 dicen: la etiqueta de cada celda de `X` es el mínimo común múltiplo de las etiquetas de sus vértices.

**Paso 4 (convexidad tropical).** Para `b ∈ N^3`, el conjunto `R_b = { q ∈ P : s(q) ≤ b }` es cerrado y tropicalmente convexo (convención max).
Prueba: `{ s_i > b_i }` es abierto, porque los sectores son abiertos. Luego `R_b` es cerrado.
Sean `q, q' ∈ R_b` y `q'' = max(λ + q, μ + q')`, coordenada a coordenada. Suponé `s_i(q'') > b_i`.
Hay un conjunto `P'` de rectas, de masa mayor que `b_i`, con `q'' ∈ S_i(c_p)` para todo `p ∈ P'`.
Por simetría, suponé `q''_i = λ + q_i`. Para `j ≠ i` vale `q''_j ≥ λ + q_j`. Entonces, para `p ∈ P'` y `j ≠ i`:
`λ + q_i − c_{p,i} = q''_i − c_{p,i} > q''_j − c_{p,j} ≥ λ + q_j − c_{p,j}`.
Luego `q ∈ S_i(c_p)` para todo `p ∈ P'`, y `s_i(q) > b_i`. Contradicción. ∎

Un conjunto tropicalmente convexo es contráctil (Develin y Sturmfels, "Tropical convexity"). El Paso 5 da un argumento directo para el compacto que hace falta.
Este paso no usa PG.

**Paso 5 (colapso sobre las celdas acotadas; versión 2).** Sea `R_b` no vacío y `B_b` la unión de las celdas acotadas contenidas en `R_b`. Entonces `B_b` es contráctil.
Prueba. `s` es constante en cada celda abierta. Luego `R_b` es una unión de celdas abiertas. Por el Paso 1, las caras de una celda de `R_b` están en `R_b`.
Toda celda tiene un vértice en su clausura. Luego `R_b` contiene un vértice.
*Ventana.* Elegí `M` grande. El hexágono `W = { q : |q_i − q_j| ≤ M }` contiene todos los vértices en su interior.
`W` se define con desigualdades `q_i − q_j ≤ M`. Es convexo y tropicalmente convexo. Luego `K = R_b ∩ W` es compacto, no vacío y tropicalmente convexo.
*`K` es contráctil.* Representá los puntos de `K` con tercera coordenada 0 y fijá `p_0 ∈ K`. Sea `h_t(q) = max(q, p_0 + t·(1,1,1))`, coordenada a coordenada.
`h_t(q)` está en `K` por la convexidad tropical. Como `K` es acotado, hay `T` con `h_t = identidad` para `t ≤ −T` y `h_t = p_0` para `t ≥ T`. Eso contrae `K` a `p_0`.
*`K` colapsa sobre `B_b`.* Cada celda es convexa. Un rayo nace en un vértice interior a `W` y sale de `W` una sola vez.
Una región no acotada `F` es un convexo abierto con borde hecho de aristas acotadas y rayos. No contiene una recta completa. Su borde es un solo camino: rayo, aristas acotadas, rayo.
Luego `F ∩ W` es un polígono convexo. Lo bordean las aristas acotadas de `F`, dos rayos truncados y un arco `α_F` del borde de `W`.
El arco abierto `α_F` no está en la clausura de otra celda de `K`. Es una cara libre: colapsá `F ∩ W` sobre el resto de su borde.
Hacelo con cada región no acotada de `R_b`. Después cada rayo truncado de `R_b` tiene un extremo libre sobre el borde de `W`: colapsalo sobre su vértice.
Queda `B_b`. Los colapsos son equivalencias homotópicas. ∎

**Paso 6 (resolución).** El subcomplejo `X_{≤b}` de las celdas de `X` con etiqueta `≤ b` es `B_b`. Es contráctil o vacío.
Por el criterio de Bayer y Sturmfels (Miller y Sturmfels, Proposición 4.5), `X` soporta una resolución celular de `R/I_A`. Esto prueba (a). ∎

**Paso 7 (conteo).** El numerador es `1 − Σ_{vértices} y^{|s|} + Σ_{aristas} y^{|s|} − Σ_{regiones} y^{|s|}`.
- Un cruce `v` tiene `|s(v)| = n − w(v)`. Un ápice `c_p` tiene `|s| = n − a_p`, porque ninguna otra recta pasa por él.
- Una arista sobre `L_p` tiene `|s| = n − a_p`. Sobre `L_p` hay `d_p` aristas acotadas: un rayo con `k` cruces lleva `k` aristas acotadas.
- Una región tiene `|s| = n`.
Luego el numerador es `1 − Σ_v y^{n−w(v)} + Σ_p (d_p − 1) y^{n−a_p} − β y^n`.
`X = X_{≤(n,n,n)}` es contráctil. Su característica de Euler da `β = 1 − #cruces + Σ_p (d_p − 1)`. Esto prueba (b). ∎

**Paso 8 (certificado).** El numerador de `H_{(N,a)}` para un espacio lineal `N` es el mismo polinomio, con los bloques en lugar de los cruces (`WEIGHTED_RESULTS.md`, sección 0).
Luego `Hilb(R/I_A) = H_{(N_A,a)}`. Es un polinomio, así que `R/I_A` es artiniana.
La resolución mínima sale de la celular al cancelar pares de igual multigrado en grados homológicos vecinos.
El último módulo tiene generadores en grado `n`. El anterior los tiene en grados `n − a_p < n`. Ninguna cancelación toca el último módulo.
Entonces `Tor_3` vive en grado `n` y el zócalo vive en grado `n − 3`. Los monomios del zócalo son `x^{s(F) − (1,1,1)}`.
En un álgebra monomial artiniana, todo monomial no nulo divide a un monomial del zócalo. Luego `Γ_A` es puro. Esto prueba (c). ∎

## 4. Alcance y límites

- PG fuerza bloques de 2 o 3 puntos (Hecho 2). El teorema cubre geometrías de rectas de tres puntos realizables por ápices tropicales en posición general.
- El plano de Fano no es realizable: no tiene tipo universal (`avances-2026-11-29/general/RESULTADO.md`, Proposición 4.2).
- Rectas de 4 puntos o más piden rayos superpuestos: `c' = c − t e_j`. El Paso 4 vale igual. Los Pasos 2, 3 y 7 hay que rehacerlos.
  Con rayos superpuestos, el ápice `c'` está sobre `L_c` y se cancela con la arista compartida. Las otras rectas no deben cruzar el rayo compartido fuera del vértice de concurrencia.
- Conjetura: (a) vale para todo arreglo de rectas tropicales, sin PG. Entonces el numerador sale siempre del complejo, y `N_A` se lee del complejo.
- Lectura para la Conjetura T: el invariante candidato es "un complejo plano etiquetado cuyos subcomplejos `X_{≤b}` son todos contráctiles".

## 4 bis. Complementos de la IA coordinadora (sin revisión al escribirlos)

**C1. Realizabilidad en PG, en coordenadas.** Usá `(x, y) = (q_1 − q_3, q_2 − q_3)`. Los rayos de una recta max apuntan al oeste, al sur y al noreste.
PG equivale a: los `x` son distintos, los `y` son distintos y los `x − y` son distintos.
Tres ápices forman un bloque si y solo si, con roles (E, N, SO): `x_SO < x_N < x_E`, `y_SO < y_E < y_N` y `x_SO − y_SO = x_N − y_E`.
El vértice común es `v = (x_N, y_E)`. En cada terna, el par (N, E) es el único con órdenes opuestos en `x` y en `y`.
Entonces la realizabilidad de un sistema de ternas es un problema lineal por asignación de roles: una ecuación por terna, desigualdades estrictas y `2m − 3` grados de libertad.

**C2. Corolario (bosques de ternas). Estado: argumento breve, sin revisión.**
Sea `N` un espacio lineal con rectas de 2 o 3 puntos. Suponé que sus rectas de 3 puntos se ordenan `T_1, …, T_k` de modo que cada `T_i` comparte a lo sumo un punto con `T_1 ∪ … ∪ T_{i−1}`.
Entonces `N = N_A` para un arreglo en PG. Luego la conjetura de Stanley vale para `N` con todos los pesos.
Argumento: si un ápice `c` ya está puesto, puede tomar cualquier rol en la terna nueva.
Rol E: `v = c − (t, 0)`, `N = v + (0, t')`, `SO = v − (t'', t'')`. Rol N: `v = c − (0, t')`. Rol SO: `v = c + (t'', t'')`.
Los parámetros positivos son libres. Un punto suelto se pone en posición genérica.
Cada coincidencia no deseada (otra terna alineada, o falla de PG) es imposible o es un hiperplano propio en los parámetros nuevos. Elegí los parámetros fuera de esos hiperplanos.
Ejemplos: estrellas de ternas por un punto, cadenas de ternas, y todo sistema de ternas acíclico de Berge.
Comparación: el Corolario B1 de `avances-2026-11-28/rectas-de-tres` pide que cada punto esté en a lo sumo dos rectas de 3 puntos. Las dos clases son incomparables.

**C3. Sin posición general. Estado: observación con control por cómputo, sin prueba escrita completa.**
Los Pasos 1 a 6 no usan PG. El lema de cruce vale también cuando el rayo pasa por un ápice y sigue superpuesto con otro rayo.
Entonces, para toda familia finita de rectas tropicales con pesos que no pasan todas por un punto:
`Γ_A` es un ideal de orden puro con máximos en grado `n − 3`, y
`(1−y)^3 Hilb = 1 − Σ_{0-celdas} y^{|s|} + Σ_{aristas acotadas} y^{|s|} − β y^n`.
Es artiniano porque el vértice del cono `∩_p (c_p + C_i)` tiene tipo estricto con una sola coordenada no nula.
Control: 394 arreglos con rayos superpuestos, todos puros (`control_coordinador2.py`, modo `degenerado`). En 131 de ellos la función de Hilbert fue la de una geometría con una recta de 4 o 5 puntos.
Consecuencia: todo arreglo tropical da una O-sucesión pura. La pregunta abierta pasa a ser qué vectores `h` de matroides se realizan así.
Para una recta larga hacen falta ápices `v + t e_j` con el mismo `j` (rayos superpuestos). Las demás rectas deben cruzar el eje común más allá del segundo ápice más lejano del grupo.
**Corrección posterior.** Esa receta para rectas largas es falsa como condición suficiente (3 fallas en 1.217 muestras) y como condición necesaria (26 realizaciones la violan). El criterio exacto es el Teorema B′ de `RESULTADO.md` (conteo de celdas). La receta corregida está en `avances-2026-11-29/rectas-largas/RESULTADO.md`.

**C4. Lectura para la Conjetura T.** El principio general es: un complejo plano contráctil, con etiquetas en `N^3` iguales al mínimo común múltiplo de sus vértices y con todos los subcomplejos `X_{≤b}` acíclicos, da un ideal monomial con resolución celular.
Si las celdas de dimensión 2 tienen grado `n` y las aristas grado menor, el álgebra es de nivel.
Las rectas tropicales genuinas dan ese complejo por la convexidad tropical. Las pilas tropicales generales usan firmas monótonas que no vienen de rectas genuinas.
Invariante candidato para la inducción: mantener la aciclicidad de todos los `X_{≤b}` al insertar un elemento.

**C5. Fórmula de borrado y restricción. Estado: control por cómputo; prueba por escribir.**
Sea `A` un arreglo de masa `n`. Sea `L` una recta nueva de peso `a`, transversal a cada recta de `A`.
Sean `m_1, …, m_t` las masas en `A` de los vértices de `A ∪ L` sobre `L`. Un cruce simple aporta el peso de su recta. Suman `n`.
Entonces `H_{A ∪ L}(y) = y^a · H_A(y) + [a]_y · H2(m_1, …, m_t)`, con `[a]_y = 1 + y + … + y^{a−1}`.
`H2` es la función de Hilbert de la matroide de rango 2 con clases de tamaños `m_i`: `(1−y)^2 · H2 = 1 − Σ_i y^{n − m_i} + (t − 1) y^n`.
Es la misma recursión que la de matroides: `H_N = y^a · H_{N∖e} + [a]_y · H_{N/e}`, donde las clases de `N/e` son las rectas por `e`.
Control: 443 de 443 arreglos, con y sin posición general (`control_coordinador4.py`).
Idea de prueba: por el Teorema A de `RESULTADO.md`, los dos numeradores son sumas sobre celdas. Cada celda vieja que `L` no corta conserva su soporte.
Cada arista vieja cortada aporta `−(1−y) y^{n − a(P_e)}`; cada región vieja cortada aporta `(1−y) y^n`; cada vértice viejo sobre `L` aporta `−(1−y) y^{n − a(P_v)}`.

**C6. Conjetura AR (realizabilidad por arreglos). Estado: abierta, con evidencia fuerte.**
Nombre: AR, para no chocar con la "Conjetura R" de `avances-2026-11-29/inflado` (un punto pesado).
Para toda matroide `N` sin lazos de rango 3 y masa `n` existe un arreglo de rectas tropicales de masa `n` con `Hilb(Γ_A) = H_N`.
Las rectas del arreglo no tienen que corresponder a los puntos de `N`.
Con el Teorema A (todo arreglo da un ideal de orden puro), la Conjetura AR implica la conjetura de Stanley en corrango 3.
Evidencia (`avances-2026-11-29/realizar/RESULTADO.md`): todo vector `h` de masa 5 a 9 se realiza (522 vectores);
se realizan 751 geometrías simples de 8 a 10 puntos, el plano de Fano con pesos uno y con pesos, y `AG(2,3)`. Total: 1.323 arreglos verificados por dos programas.
Fano se realiza con 7 rectas de peso 1, dos pares de rayos superpuestos y dos concurrencias. Ese arreglo no tiene la estructura de incidencia de Fano.
Ruta de prueba por C5: alcanza hallar, para cada `N`, un elemento `e` y un arreglo de `N∖e` con una recta transversal cuyas masas de cruce sean los tamaños de las clases de `N/e`.
Los haces (rayos superpuestos) dan clases grandes: una transversal que cruza un haz lo cruza en un solo vértice.

**C7. Torres de transversales. Estado: observación, sin revisión.**
Una pila con espesores `(τ_s, π_s)` tiene función de Hilbert `H = Σ_s y^{c_{s−1}} [τ_s]_y H2(π_s)`.
Es la recursión de C5 corrida con rectas de peso `τ_s` y masas de cruce iguales a las partes de `π_s`.
Entonces: para realizar `H_N` por un arreglo alcanza un orden de borrado `p_1, …, p_k` con recta final `L`, y esta torre:
- Base: las rectas de los puntos de `L`, todas por un punto (un haz). Ese arreglo tiene `Γ` vacío y `H = 0`.
- Paso `s` (de `k` a 1): una recta transversal de peso `a_{p_s}` cuyas masas de cruce son las masas de las rectas de `N_s` por `p_s`.
La condición de anidamiento de las pilas desaparece: la pureza la da el Teorema A. Solo importa el multiconjunto de masas de cada paso.
Las rectas cruzadas juntas no tienen que ser las de los puntos colineales: alcanza que las masas coincidan.
Problema abierto que queda: la existencia de esas transversales. Es un problema de geometría tropical plana, no de matroides.
Experimento (`torre_coordinador.py`, búsqueda voraz en una grilla chica, restricciones de PG(2,2) y PG(2,3) con pesos 1 y 2):
hallé una torre en 110 de 123 instancias. Las 110 verifican: la función de Hilbert de `Γ_A` es el vector `h` por conteo de bases.
Las 13 sin torre incluyen el plano de Fano con pesos. Para Fano el arreglo conocido usa rayos superpuestos: no es una torre de transversales.
Entonces las torres con pasos solo transversales no alcanzan. Hacen falta pasos con superposición, y la fórmula C5 para ese caso.

**C8. Regla de cruce de una recta nueva. Estado: cuenta directa del Hecho 1.**
Sea `c` el ápice nuevo y `p` una recta vieja en posición general con `c`. Sea `(Δx, Δy) = c − c_p`.
La recta vieja se cruza en su rayo `γ`, con `γ` el índice del menor de `(Δx, Δy, 0)`. La nueva usa su rayo `α`, el índice del mayor.
En palabras: mirá la recta tropical de convención min con ápice `c`. Parte los ápices viejos en tres sectores.
- Ápices al este de `c` (`x_p − x_c > max(y_p − y_c, 0)`): se cruzan en su rayo oeste. Los que comparten `y` se cruzan juntos.
- Ápices al norte de `c` (`y_p − y_c > max(x_p − x_c, 0)`): se cruzan en su rayo sur. Los que comparten `x` se cruzan juntos.
- Ápices al sudoeste de `c`: se cruzan en su rayo noreste. Los que comparten `x − y` se cruzan juntos.
Además se juntan los cruces de sectores distintos que caen en el mismo punto de la recta nueva.
Así la partición de cruce de una transversal se calcula sin geometría: sale de los tres sectores y de las coordenadas `x`, `y`, `x − y`.

## 5. Qué controlar

1. Cada paso de la prueba, en especial los Pasos 2, 3 y 5.
2. Cómputo: arreglos al azar en PG, con y sin bloques de 3 puntos, y pesos al azar. Para cada uno: `Γ_A` es ideal de orden puro y su función de Hilbert es `h` del dual de `(N_A, a)` por conteo de bases.
3. Realizabilidad: qué geometrías de los catálogos con rectas de hasta 3 puntos son `N_A` de un arreglo en PG.
4. El caso sin PG.
