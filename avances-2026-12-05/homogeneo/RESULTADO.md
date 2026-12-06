# `R` con pesos iguales: la condición `(F)` es un proceso de partículas

Fecha: 5 de diciembre de 2026. Autor: Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.
Carpeta: `avances-2026-12-05/homogeneo/`.
Referencias: `H4R` = `avances-2026-11-30/herramientas/RESULTADO_4.md` (Lema de fichas y condición `(F)`). `RF` = `avances-2026-12-04/w2-fichas/RESULTADO.md` (recta fija, Lema N, Teoremas γ y LU).

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| E | **Proposición E**: con todos los pesos de `R` iguales, `(F)` equivale a que los conjuntos de lugares ocupados se entrelacen | **Probado** (§2). Prueba corta. Revisión por otra IA: ver §10 |
| P | **Proposición P**: ese entrelazado equivale a un orden de disparo legal en un proceso de partículas con exclusión | **Probado** (§3). Revisión: ver §10 |
| PQ | **Observación PQ**: con pesos cualesquiera, `(F)` es el mismo proceso con paquetes y capacidades | **Probado** (§3.3): es `(F)` reescrita |
| I | **Lema I**: si las etapas de cada lugar forman un intervalo, hay orden de disparo legal | **Probado** (§4.1). Revisión: ver §10 |
| D | **Lema D**: criterio exacto para agregar un punto delante de un orden válido | **Probado** (§4.2). Revisión: ver §10 |
| D1 | **Corolario D1**: si cada punto de `R` está en a lo sumo un par fusionado, todo orden `σ` sirve | **Probado** (§4.3), sale del Lema D |
| RH7 | **Teorema RH7**: `R` en posición general con `|R| ≤ 7` y todos sus pesos iguales. Hay pila `(P1)` anidada en 1 eje para todo peso de `L` y todo `|L|`. Con `|R| ≤ 6`, un punto de `R` puede tener otro peso | **Probado por cómputo** (§5), más E, P y el Lema de fichas de `H4R`. Búsqueda exhaustiva propia. Verificación independiente: ver §10 |
| PR7 | Con 7 puntos, obligar un punto a ir primero puede fallar | **Probado por cómputo** (§5): 105 casos de `69.311.473`, todos con la misma forma |
| HI | **Conjetura HI**: lo mismo para todo `|R|` | **Evidencia** (§6): exhaustivo hasta 7 puntos; muestras hasta 14 puntos; familias con estructura hasta 18 puntos. Sin prueba |
| FAM | Tres familias infinitas con solución explícita: sumas enteras (parábola con su tangente), sumas en `Z_n` (polígono regular con la recta del infinito) y `Z_2^n` | **Probado por otra IA** (§6.1, `prueba_HI_INFORME.md`). Revisado por una tercera IA (`revision_familias_INFORME.md`): las tres pruebas son correctas, con reparos de redacción. Control propio del revisor hasta `n = 200` |
| NO | Con ternas colineales en `R` el entrelazado puede no existir | **Probado por cómputo** (§7): plano afín de orden 3 con la recta del infinito, búsqueda completa |

Lectura corta.
- Con los pesos de `R` iguales, `(F)` deja de tener números. Queda un problema de conjuntos sobre una recta.
- Ese problema es un patrón de Gelfand-Tsetlin. También es un proceso de partículas que saltan hacia la derecha, con un lugar de `L` por disparo.
- Si hay solución, la pila sirve para **todo** peso de `L`. Es la Conjetura A literal, en 1 eje.
- Hasta 7 puntos en `R` siempre hay solución. Es un resultado exhaustivo.
- Hasta 6 puntos, además, cualquier punto puede ir primero. Con 7 puntos eso falla en un patrón especial.
- No tengo prueba para todo `|R|`. La dificultad está en elegir el orden `σ`: con 12 puntos, un orden al azar casi nunca sirve.
- La versión con pesos (§3.3) da un lenguaje nuevo para `(F)`: paquetes que avanzan por sitios con capacidad.

---

## 1. Marco

Uso las definiciones de `H4R` §2. `N = L ∪ R` es una matroide simple de rango 3, `L` es una recta de `N` y `R = N ∖ L` está en posición general.
`σ = (r_1, …, r_k)` es un orden de `R`. En la etapa `s` se borra `r_s`. La ficha `r_t`, con `t > s`, está en la posición `pos_s(t)`: el punto de `L` de la recta `r_s r_t`, o un fantasma si esa recta no tiene punto en `L`.
Un **lugar** es una posición: un punto de `L` o un fantasma. `ω` es un orden total de los lugares.
`T_s` es el conjunto de lugares ocupados en la etapa `s`: `T_s = { pos_s(t) : t > s }`. Por posición general, `|T_s| = k − s`. Vale `T_k = ∅`.
`(F)` pide `0 ≤ D_s(P) ≤ a(r_{s+1})` para todo `s < k` y todo segmento inicial `P` de `ω`. `D_s(P)` es el peso de las fichas de la etapa `s` en `P` menos el de las fichas de la etapa `s + 1` en `P`.
El Lema de fichas de `H4R` dice: si `(σ, ω)` cumple `(F)`, hay una pila `(P1)` anidada en 1 eje, para todo peso de `L`.

**Patrón.** Cada lugar aloja un conjunto de pares de `R`: los pares cuya recta pasa por él. Pares de un mismo lugar no comparten punto: forman un emparejamiento.
El **patrón** de `N` es esa partición de los pares de `R` en emparejamientos. Un par solo en su lugar es **privado**. Un lugar con dos pares o más es una **fusión**, y sus pares son **fusionados**.
Todo lo que sigue depende solo del patrón. Un punto libre de `L` no aloja pares y no aparece.
Recíproca: toda partición de los pares de `k` puntos en emparejamientos es el patrón de una matroide `N = L ∪ R`. Tomá un punto de `L` por bloque y las rectas `{r_i, r_j, u}`.

**Etapas de un lugar.** Para un lugar `u`, `S(u) = { s : u ∈ T_s }`. Es el conjunto de posiciones en `σ` del primer punto de cada par de `u`.

---

## 2. Proposición E: `(F)` con pesos iguales es un entrelazado

**Proposición E.** Suponé `a(r_t) = w` para todo `t ≥ 2`. El peso de `r_1` es cualquiera. Entonces `(σ, ω)` cumple `(F)` si y solo si vale

> (E1) para todo `s < k` y todo segmento inicial `P` de `ω`: `|T_s ∩ P| − |T_{s+1} ∩ P| ∈ {0, 1}`.

*Prueba.* Las fichas de las etapas `s ≥ 1` son puntos `r_t` con `t ≥ 2`. Todas pesan `w`. Dos fichas de una etapa no comparten lugar.
Entonces `D_s(P) = w · (|T_s ∩ P| − |T_{s+1} ∩ P|)`. La ventana es `a(r_{s+1}) = w`. `(F)` pide `0 ≤ D_s(P) ≤ w`. ∎

**Formas equivalentes.** Para dos conjuntos `T` y `T'` de lugares con `|T| = |T'| + 1`, son equivalentes:
- (E1) para todo segmento inicial `P`: `|T ∩ P| − |T' ∩ P| ∈ {0, 1}`;
- (E2) **entrelazado**: si `p_1 < … < p_m` son los lugares de `T` y `p'_1 < … < p'_{m−1}` los de `T'`, vale `p_i ≤ p'_i ≤ p_{i+1}`;
- (E3) **alternancia**: a lo largo de `ω`, los lugares de `T ∖ T'` y de `T' ∖ T` se alternan, y el primero y el último son de `T ∖ T'`.

*Prueba.* La resta de (E1) vale 0 en `P = ∅`. Sube 1 al pasar un lugar de `T ∖ T'`, baja 1 al pasar uno de `T' ∖ T` y no cambia en los demás. Termina en 1.
Se queda en `{0, 1}` si y solo si las subidas y bajadas se alternan, empezando con una subida. Como termina en 1, la última es una subida. Eso es (E3).
(E1) ⇔ (E2): `|T' ∩ P| ≤ |T ∩ P|` para todo `P` equivale a `p'_i ≥ p_i`. Y `|T ∩ P| ≤ |T' ∩ P| + 1` para todo `P` equivale a `p_{i+1} ≥ p'_i`. ∎

Entonces `(F)` con pesos iguales dice: `T_1, T_2, …, T_{k−1}` forman un **patrón de Gelfand-Tsetlin** sobre el orden `ω`. La fila `s` tiene `k − s` entradas.

**Otra lectura: matrices de signos alternantes.** Esta lectura no pasó por el revisor. Sale de (E3) sin cuentas nuevas.
Sea `Z` la matriz de ceros y unos con una fila por etapa `s = 1, …, k` y una columna por lugar, en el orden `ω`: `Z[s][u] = 1` si `u ∈ T_s`. La fila `k` es nula.
Sea `A[s][u] = Z[s][u] − Z[s+1][u]`, para `1 ≤ s ≤ k − 1`. Sus entradas son `0`, `1` y `−1`.
- (E3) para todo `s` dice: en cada fila de `A`, las entradas no nulas alternan `+1, −1, …, +1`.
- En cada columna, las sumas parciales desde abajo valen `Z[s][u]`: son `0` o `1`. Entonces las entradas no nulas de cada columna también alternan, y la de más abajo es `+1`.
- La suma de la columna `u` es `1` si `u` aloja un par de `r_1`, y `0` si no. El primer momento `Σ_s s · A[s][u]` es la cantidad de pares de `u`.
Si cada lugar aloja un par de cada punto (una 1-factorización de `K_k`), `A` es una **matriz de signos alternantes** de orden `k − 1`, con todos los primeros momentos de columna iguales a `k/2`.
Ejemplos: el cuadrángulo tipo Fano da la única matriz de orden 3 con un `−1`. El hiperóvalo de `PG(2,4)` da la matriz "rombo" de orden 5.

**Simetría.** Si `ω` cumple (E1), el orden inverso también. El complemento de un segmento inicial es un segmento final, y la resta pasa a ser `1` menos la anterior.

---

## 3. El proceso de partículas

### 3.1 Definición

Fijá `σ`. Hay `k − 1` **sitios**, numerados `1, …, k − 1`. Cada sitio está vacío u ocupado por una partícula. Al principio todos están vacíos.
Partí `S(u)` en **tramos**: sus intervalos máximos de etapas seguidas.
**Disparar** el lugar `u` hace esto, para cada tramo `[p, q]` de `S(u)`, todo a la vez:
- si `p ≥ 2`, saca la partícula del sitio `p − 1`;
- pone una partícula en el sitio `q`.

El disparo es **legal** si cada sitio de origen `p − 1` está ocupado y cada sitio de destino `q` está vacío.
En palabras: cada tramo hace saltar una partícula de `p − 1` a `q`. Un tramo con `p = 1` crea una partícula. Los sitios intermedios no importan.
Un **orden de disparo legal** dispara cada lugar exactamente una vez, con todos los disparos legales.

### 3.2 Proposición P

**Proposición P.** Un orden `ω` de los lugares cumple (E1) si y solo si es un orden de disparo legal. Al final todos los sitios quedan ocupados.

*Prueba.* Sea `A` un segmento inicial de `ω`. Definí `e_s(A) = |T_s ∩ A| − |T_{s+1} ∩ A|` para `1 ≤ s ≤ k − 1`. (E1) dice `e_s(A) ∈ {0, 1}` para todo `A` y todo `s`.
Leé `e_s(A) = 1` como "el sitio `s` está ocupado después de disparar los lugares de `A`".
Al agregar el lugar `u` a `A`, `e_s` cambia en `[s ∈ S(u)] − [s + 1 ∈ S(u)]`.
Vale `+1` si `s` es el final de un tramo de `S(u)`. Vale `−1` si `s + 1` es el comienzo de un tramo y `s ≥ 1`. Vale `0` en los demás casos.
Un mismo sitio no recibe las dos cosas: el `+1` pide `s ∈ S(u)` y el `−1` pide `s ∉ S(u)`. Dos tramos distintos tienen orígenes distintos y destinos distintos, así que el disparo simultáneo está bien definido.
Entonces el cambio de `e` es justo el disparo de `u`. Los valores quedan en `{0, 1}` si y solo si cada `+1` cae en un sitio vacío y cada `−1` en uno ocupado.
Al final `e_s = |T_s| − |T_{s+1}| = 1` para todo `s`. ∎

**Corolario.** Con `a(r_t) = w` para `t ≥ 2`: `(σ, ω)` cumple `(F)` si y solo si `ω` es un orden de disparo legal del proceso de `σ`.

Ejemplos de saltos.
- Un par privado `(r_s, r_t)` con `s < t`: `S = {s}`. Salta de `s − 1` a `s`. Con `s = 1` crea una partícula en el sitio 1.
- Una fusión con pares en las etapas `s` y `s + 1`: un solo salto, de `s − 1` a `s + 1`.
- Una fusión con pares en etapas no seguidas: dos saltos cortos, obligados a ocurrir a la vez. Ahí está la dificultad.

Sin fusiones, cada lugar es un salto de un paso. Es el proceso de exclusión simple, y todo `σ` sirve. Es el Teorema T de `H4R` en el caso de pesos iguales.

### 3.3 Observación PQ: pesos cualesquiera

Con pesos cualesquiera vale la misma cuenta. Sea `e_s(A) = B_s(A) − B_{s+1}(A)`, con `B_s(A)` el peso de las fichas de la etapa `s` en `A`. `(F)` dice `0 ≤ e_s(A) ≤ a(r_{s+1})`.
- El sitio `s` tiene **capacidad** `a(r_{s+1})`.
- El par `(r_s, r_t)`, con `s < t`, es un **paquete** de tamaño `a(r_t)`. Cuando dispara su lugar, el paquete pasa del sitio `s − 1` al sitio `s`. Con `s = 1` entra desde afuera.
- `(F)` vale si y solo si ningún sitio baja de `0` ni pasa su capacidad. Al final el sitio `s` queda lleno.

Con pesos distintos, un lugar con pares en dos etapas seguidas `s` y `s + 1` sí cambia el sitio `s`: entra un paquete y sale otro de otro tamaño. La condición se mide al terminar el disparo completo del lugar, no paquete por paquete.
La frase "los sitios intermedios no importan" de §3.1 vale solo con pesos iguales.
Es `(F)` reescrita: no agrega hipótesis. Con el Lema N de `RF` da esto: si toda recta de `R` tiene su punto en `L` y los pesos de `L` están separados, hay pila `(P1)` con orden `σ` si y solo si el proceso de paquetes de `σ` tiene un orden de disparo legal.

---

## 4. Lemas

### 4.1 Lema I: etapas en intervalos

**Lema I.** Fijá `σ`. Si `S(u)` es un intervalo para todo lugar `u`, hay un orden de disparo legal. Más aún: disparando siempre un lugar con un salto al menor sitio vacío, el proceso no se traba.

*Prueba.* Sea `A` el conjunto de lugares ya disparados, con todos los sitios en `{0, 1}`.
Si todos los sitios están ocupados: `|T_s ∩ A| − |T_{s+1} ∩ A| = 1` para todo `s`, y `T_k = ∅`. Entonces `|T_s ∩ A| = k − s = |T_s|`. Todo lugar que aloja pares ya disparó.
Si no, sea `q` el menor sitio vacío. Vale `|T_q ∩ A| = |T_{q+1} ∩ A|`.
Los lugares sin disparar que contienen la etapa `q` son `|T_q| − |T_q ∩ A|`. Los que contienen `q + 1` son `|T_{q+1}| − |T_{q+1} ∩ A|`, uno menos.
Hay un lugar más con `q` que con `q + 1`. Por cardinalidad, hay un lugar `u` sin disparar con `q ∈ S(u)` y `q + 1 ∉ S(u)`. Con `q = k − 1` también vale: ningún `S(u)` contiene a `k`. Como `S(u)` es un intervalo, `S(u) = [p, q]`.
Su único salto va de `p − 1` a `q`. El sitio `q` está vacío. Si `p ≥ 2`, el sitio `p − 1 < q` está ocupado, porque `q` es el menor vacío. El disparo es legal. ∎

### 4.2 Lema D: agregar un punto delante

Sea `v ∈ R` y `R' = R ∖ v`. Sea `(σ', ω')` válido para el patrón restringido a `R'`: `ω'` ordena los lugares que alojan algún par de `R'` y cumple (E1). Sea `x` el primer punto de `σ'`.
Mirá los lugares de los pares `(v, t)` con `t ∈ R'`.
- `A⁺`: los que no alojan ningún par `(x, t')` con `t' ∈ R'`. Un lugar de `A⁺` es **viejo** si aloja algún par de `R'`, y **nuevo** si no.
- `B⁻`: los lugares de los pares `(x, t')`, con `t' ∈ R' ∖ x`, que no alojan ningún par `(v, t)`.

Los lugares de `B⁻` cortan `ω'` en `|B⁻| + 1` **huecos**: antes del primero, entre dos seguidos y después del último.

**Lema D.** Dado ese `ω'`, existe un orden `ω`, que extiende a `ω'` con los lugares nuevos, tal que `((v, σ'), ω)` cumple (E1), si y solo si ningún hueco contiene dos lugares viejos de `A⁺`.

*Prueba.* Un lugar nuevo no está en ningún `T'_s`. Insertarlo en cualquier parte no cambia las restas de (E1) entre etapas viejas.
Queda la transición nueva, entre la etapa de `v` y la de `x`. Los conjuntos son `T_0`, los lugares de los pares de `v`, y `T_1 = T'_1`, los de los pares de `x` en `R'`.
Vale `T_0 ∖ T_1 = A⁺` y `T_1 ∖ T_0 = B⁻`, con `|A⁺| = |B⁻| + 1`.
Por (E3) hace falta exactamente un lugar de `A⁺` en cada hueco. Los viejos ya tienen su hueco. Los nuevos se ponen donde haga falta.
Si ningún hueco tiene dos viejos, los huecos sin viejo son tantos como los lugares nuevos, y alcanza con poner uno en cada uno. Si un hueco tiene dos viejos, (E3) falla para toda inserción. ∎

El criterio depende del orden `ω'` elegido. Otro orden válido de `R'` puede dar otra respuesta.

### 4.3 Corolario D1: fusiones sin puntos compartidos

**Corolario D1.** Si cada punto de `R` está en a lo sumo un par fusionado, **todo** orden `σ` tiene un orden `ω` con (E1).

*Prueba.* Inducción sobre el largo del sufijo de `σ`. Un sufijo de un punto no tiene pares.
Al agregar `v` delante de un sufijo, un lugar viejo de `A⁺` aloja un par `(v, t)` y otro par del sufijo. Ese par `(v, t)` es fusionado. `v` tiene a lo sumo uno. Entonces hay a lo sumo un lugar viejo y vale el Lema D. ∎

Con la Proposición E y el Lema de fichas: en ese caso, y con los pesos de `R` iguales salvo quizás uno, hay pila `(P1)` para todo peso de `L`. Vale para todo `|R|` y con fusiones de cualquier cantidad de rectas.
No es un caso nuevo importante: el Teorema D de `avances-2026-12-02/insercion` ya cubre las fusiones de dos rectas sobre cuádruplas disjuntas con **todo** peso. Acá entran además fusiones de tres rectas o más, pero solo con pesos iguales.

### 4.4 Observación: el primer y el último lugar

En un orden de disparo legal, el primer lugar que aloja algún par dispara con todos los sitios vacíos. Todos sus saltos crean partículas. Entonces `S(u)` es un intervalo `[1, q]`.
Por la simetría de §2, lo mismo vale para el último lugar.
Lectura: los primeros puntos de `σ` son un punto de cada par del primer lugar, y también un punto de cada par del último lugar.

---

## 5. Verificación exhaustiva hasta 7 puntos

Programas: `particulas.py` (búsqueda completa de un orden de disparo legal, con memoria de estados) y `exhaustivo7.py`.
Cada orden hallado pasa además `control_F`, que controla (E1) con la definición, sin el proceso de partículas. Con 7 puntos ese control corre en uno de cada 1.000 patrones.

| Puntos en `R` | Patrones | Casos | Sin orden válido | Registro |
|---|---|---|---|---|
| 4 | 8 etiquetados | 8 | 0 | `exhaustivo_k6.log` |
| 5 | 332 etiquetados | 332 | 0 | `exhaustivo_k6.log` |
| 6 | 244.134 etiquetados | 244.134 | 0 | `exhaustivo_k6.log` |
| 7 | 9.901.639 (todas las extensiones de los 524 representantes de 6 puntos) | 9.901.639 | 0 | `exhaustivo_k7.log` |

Con 2 y 3 puntos no hay fusiones: dos pares de un lugar no comparten punto. Vale el Corolario D1.
**Por qué alcanza con las extensiones.** Un patrón de 7 puntos restringido a 6 de sus puntos es un patrón de 6 puntos. Salvo un cambio de nombres, esa restricción es uno de los 524 representantes de órbita de `S_6`.
Entonces todo patrón de 7 puntos es, salvo isomorfismo, una extensión de un representante: cada par `(i, 7)` entra en un lugar que no toca a `i` ni a `7`, o abre un lugar nuevo. `exhaustivo7.py` recorre todas.
Las órbitas salen de unir cada patrón con sus imágenes por dos generadores de `S_6`.

**Con el primer punto obligado.** Segunda corrida: para cada patrón y cada punto `v`, un orden válido que empieza en `v`.

| Puntos en `R` | Casos (patrón, primer punto) | Sin orden válido | Registro |
|---|---|---|---|
| 4 | 32 | 0 | `exhaustivo_k6.log` |
| 5 | 1.660 | 0 | `exhaustivo_k6.log` |
| 6 | 1.464.804 | 0 | `exhaustivo_k6.log` |
| 7 | 69.311.473 | **105** | `exhaustivo_k7.log`, `k7_primero_sin_orden.txt` |

**Con 7 puntos el primer punto no es libre.** En 105 casos ningún orden que empieza en el punto pedido tiene orden `ω`. La búsqueda es completa: los 720 órdenes con ese primer punto.
Los 105 patrones tienen la misma forma: 9 lugares, todos fusiones, tres con 3 pares y seis con 2 pares. El punto que no puede ir primero está en los seis lugares de 2 pares. Los tres lugares de 3 pares son tres emparejamientos perfectos de los otros 6 puntos.
En 5 de esos casos, elegidos al azar, repetí la búsqueda: cualquiera de los otros 6 puntos sí puede ir primero. La lista está en `k7_primero_sin_orden.txt`. El revisor contó 10 clases de isomorfismo (§10).

**Teorema RH7 (asistido por computadora).** Sea `N = L ∪ R` una matroide simple de rango 3, con `L` una recta de `N` (al menos 2 puntos), `R = N ∖ L` en posición general y `|R| ≤ 7`.
1. Si todos los puntos de `R` pesan lo mismo, `(N, a)` tiene una pila `(P1)` anidada en 1 eje, para todo peso de los puntos de `L` y todo `|L|`.
2. Si `|R| ≤ 6`, vale lo mismo con un punto de `R` de peso cualquiera.
En los dos casos vale la Conjetura A literal para `(N, a)`.

*Prueba.* Caso 1: por la primera tabla hay un orden `σ` y un orden `ω` de los lugares con (E1). Caso 2: por la segunda tabla hay uno con el punto de peso distinto en primer lugar.
Poné los puntos libres de `L` en cualquier parte de `ω`. Por la Proposición E, `(σ, ω)` cumple `(F)`. El Lema de fichas de `H4R` da la pila. ∎

Con `|R| = 7` y un punto de peso distinto, la misma prueba sirve siempre que ese punto pueda ir primero. Falla solo en los 105 casos de arriba.

**Hallazgo del revisor: con 7 puntos, "salvo uno" es falso para las pilas `(P1)`.** Tomá el patrón
`{01 23} {02 13} {03 12} {04 56} {05 46} {06 45} {14 25 36} {15 26 34} {16 24 35}`,
con el punto `0` de peso `x` y los otros seis de peso `12`. Para `x` de 1 a 11, ningún `(σ, ω)` cumple `(F)`, sobre los `5.040` órdenes `σ`. Con `x ≥ 12` hay solución.
Si además `L` tiene los 9 puntos de los 9 lugares y sus pesos están separados, el Lema N de `RF` dice que no hay pila `(P1)` en 1 eje.
El revisor lo controló con `(F)` por su definición. No hizo una búsqueda directa de pilas, y yo tampoco. No contradice la Conjetura A literal: puede haber una pila que no sea `(P1)`, como la del Teorema RP.
El patrón son dos cuadrángulos tipo Fano, `{0,1,2,3}` y `{0,4,5,6}`, que comparten el punto `0`, más un cuadrado latino cíclico entre `{1,2,3}` y `{4,5,6}`.

Nota sobre el alcance. Para `|R| ≤ 5`, el Teorema L5 de `../cubrimiento` ya da la conjetura de Stanley con todo peso, por 3 ejes. Acá sale la versión en 1 eje, solo con pesos de `R` iguales.
Para `|R| = 6` y `7` con tres fusiones o más no había ningún resultado con pesos de `L` cualesquiera. Con a lo sumo 2 fusiones ya estaban los Teoremas G6 y G7 de `H4R`, con todo peso.

**Validación con pilas e ideales.** `validar_homogeneo.py` arma la geometría, la pila de recta fija de `(σ, ω)` y la pasa por el verificador de otra IA (`check_1axis` y `full_check_1axis`).
`3.000` instancias con `|R|` de 4 a 7, pares privados con o sin punto en `L`, de 0 a 2 puntos libres, peso común de 1 a 5, un punto de `R` de peso distinto puesto primero, pesos de `L` de 1 a 9 o de 1 a 60.
Límite de este control: si no halla orden con el primer punto sorteado, sortea otra instancia. Por eso no podía ver los 105 casos de arriba.
Las `3.000` pasan el Lema 4. `2.124` ideales completos coinciden con `h`. `0` fallas. Control negativo, con un peso de `R` cambiado o con `ω` al azar: fallan `800` de `1.000`. Registro: `validacion.log`.

---

## 6. Conjetura HI y evidencia

**Conjetura HI.** Toda partición de los pares de `k` puntos en emparejamientos tiene un orden `σ` de los puntos y un orden `ω` de los bloques con (E1).
Dicho con partículas: para algún `σ`, el proceso tiene un orden de disparo legal.

Si vale, la parte 1 del Teorema RH7 vale para todo `|R|`: `R` en posición general con pesos iguales tiene pila `(P1)` en 1 eje para todo peso de `L`. La parte 2, con un punto de peso distinto, no sale de HI: pide un primer punto obligado, y eso ya falla con 7 puntos.
Caso particular: `R` con todos los pesos 1 y `L` con pesos cualesquiera. El Corolario del Teorema HX′ de `RF` ya da ahí la conjetura de Stanley por 3 ejes. HI daría la Conjetura A literal.

Evidencia, además de §5.

| Familia | Patrones | Con orden válido | Método | Registro |
|---|---|---|---|---|
| Todas las 1-factorizaciones de `K_8` (cada lugar aloja 4 rectas) | 6.240 etiquetadas | 6.240 | órdenes al azar | `evidencia_azar.log` |
| 1-factorizaciones al azar de `K_10` | 300 | 300 | órdenes al azar | `evidencia_azar.log` |
| 1-factorizaciones al azar de `K_12` | 60 | 60 | las dos búsquedas | `evidencia_azar.log`, `evidencia_dirigida.log` |
| Patrones densos al azar, 8, 9 y 10 puntos | 3.000, 1.500 y 800 | todos | órdenes al azar | `evidencia_azar.log` |
| Patrones densos al azar, 12 puntos | 300 | 300 | búsqueda dirigida | `evidencia_dirigida.log` |
| 1-factorizaciones al azar de `K_14` | 20 | 20 | búsqueda dirigida | `evidencia_k14.log` |
| Patrones densos al azar, 14 puntos | 40 | 40 | búsqueda dirigida (hasta `576.052` nodos) | `evidencia_k14.log` |

Familias con estructura donde hallé `(σ, ω)`: la 1-factorización cíclica de `K_6`, `K_8` y `K_10`; el coloreo `x + y` de `Z_2^3`; el coloreo por sumas `i + j` con 5 a 8 puntos.
El coloreo por sumas es el patrón de puntos sobre una cónica con una tangente. El de `K_6` es el hiperóvalo de `PG(2,4)` con una recta exterior.

### 6.1 Tres familias infinitas, probadas por otra IA

Informe: [`prueba_HI_INFORME.md`](prueba_HI_INFORME.md) (Claude Opus 5.5, sesión separada). Le encargué probar o refutar HI. No halló ni la prueba general ni un contraejemplo. Dejó esto, con prueba escrita y con `σ` y `ω` explícitos.

| Teorema del informe | Patrón | Lectura geométrica | Control por cómputo |
|---|---|---|---|
| S | puntos `0, …, n − 1`; el lugar del par `{i, j}` es `i + j` | `n` puntos de una parábola con abscisas en progresión aritmética, y `L` la recta del infinito, que es tangente | `n ≤ 400` |
| C | puntos de `Z_n`; el lugar es `i + j mod n` | los vértices de un polígono regular de `n` lados, y `L` la recta del infinito | `n ≤ 400` |
| Z2 | puntos de `Z_2^n`; el lugar es `x + y` | una matroide con `2^n` puntos en `R` y un punto de `L` por cada dirección; con `n = 2` es el plano de Fano | `n ≤ 8` (256 puntos) |

En los dos primeros el orden es el zigzag `0, n − 1, 1, n − 2, …`. En el tercero es `0, 1, …, 2^n − 1`.
Lectura geométrica: es mía. En la parábola `y = x²`, la cuerda entre las abscisas `i` y `j` tiene pendiente `i + j`. En un círculo, la dirección de la cuerda entre los ángulos `θ_i` y `θ_j` depende solo de `θ_i + θ_j`.
**Consecuencia**, con la Proposición E y el Lema de fichas: en esas tres familias, con todos los puntos de `R` del mismo peso, hay pila `(P1)` anidada en 1 eje para todo peso de `L`. Vale para todo `n`.
Son las primeras familias con `|R|` sin cota, fusiones de muchas rectas y pesos de `L` cualesquiera. Solo valen con pesos de `R` iguales.
Para la parábola con su tangente, el Teorema HZ de `avances-2026-12-02/tropical-lr` ya da la conjetura de Stanley con todo peso, por 3 ejes. Acá sale 1 eje en la capa de pesos iguales.

Respaldo de estas pruebas.
- Sumas enteras (S) y `Z_2^n` (Z2): releí las dos pruebas completas. Son correctas.
- **Revisión por una tercera IA** (Claude Sonnet 5.5, sesión separada): [`revision_familias_INFORME.md`](revision_familias_INFORME.md). Las pruebas de los Teoremas Z2, C y S, de los Lemas J y U y del Corolario GK son correctas. Los reparos son de redacción y no los apliqué al informe, que es de otra IA: el corolario de reducción usa "algún primer punto", no "cualquiera"; el Lema U pide `k ≥ 4`; al Teorema C le faltan tres frases de casos borde.
- Control del revisor con programa propio y (E1) por la definición: `Z_2^n` con `n ≤ 7`; sumas en `Z_n`, el Corolario GK y sumas enteras con `n ≤ 200`; `1.500` casos del Lema J y `1.255` del Lema U. `0` fallas. Su control negativo falla en 99 de 99 casos.
- El revisor confirmó la lectura geométrica: exacta para la parábola, numérica hasta `n = 60` para el polígono. En los dos casos no hay ternas colineales.

El informe trae además dos lemas con prueba corta, que sí releí: el **Lema U** (si el punto nuevo tiene todos los lugares del primer punto, puede ir delante; sale del Lema D) y el **Lema J** (unir dos patrones con solución, si los lugares cruzados son nuevos y cubren el lado chico).
Y más evidencia: todas las familias con estructura que probó tienen solución, hasta 18 puntos. Incluyen hiperóvalos de `PG(2,8)` y `PG(2,16)` con una recta exterior y cónicas de `PG(2,q)` con rectas tangentes, secantes y exteriores, con `q` de 9 a 16.
También una conjetura chica: si cada punto está en a lo sumo 2 pares fusionados, todo `σ` sirve. La comprobó con todos los órdenes en `2.640` patrones de 6 a 8 puntos. No tiene prueba. Con 1 par es el Corolario D1.

### 6.1 bis. Segundo intento, por otra IA (6 de diciembre)

Informe: [`prueba_HI2_INFORME.md`](prueba_HI2_INFORME.md) (Claude Opus 5.5, sesión separada). La Conjetura HI sigue abierta: no salió ni la prueba ni un contraejemplo. Lo que deja, según su informe:
- **Caso general nuevo, con prueba:** si los pares fusionados forman un bosque, HI vale, con un `σ` explícito. Contiene al Corolario D1.
- **Lema R, con prueba:** para un `σ` fijo los lugares privados no importan; alcanza con disparar los lugares fusionados en un proceso sin exclusión para los privados.
- **Teorema U1, con prueba:** si en cada sitio termina a lo sumo un tramo fusionado, ese `σ` sirve.
- La conjetura chica "a lo sumo 2 pares fusionados por punto" queda reducida a un enunciado sobre familias de conjuntos, exhaustivo hasta 8 puntos.
- **La versión para grafos cualesquiera es falsa.** Yo la había propuesto como marco de inducción, con control exhaustivo hasta 5 vértices. Con 6 vértices hay un contraejemplo: lugares `{01, 23}`, `{02, 13}`, `{03, 12, 45}`, `{04, 35}`, `{05, 34}`. Ese camino queda descartado.
- Más familias con estructura, hasta 15 puntos: todas con solución.
**Revisión por una tercera IA** (Claude Sonnet 5.5, sesión separada): [`revision_HI2_INFORME.md`](revision_HI2_INFORME.md). No halló errores matemáticos: el Lema R, el Teorema U1 y su versión extendida, el Corolario del bosque y los lemas de la reducción son correctos, con reparos de redacción.
Controles propios del revisor: `30.000` casos del Lema R, `8.000` del Teorema U1 y `4.000` patrones con bosque, sin fallas. Confirmó el contraejemplo de grafos con fuerza bruta completa (`0` de `86.400` pares). No repitió la enumeración exhaustiva de 6 vértices.
Marcó afirmaciones de más en el informe: algunos "probado por cómputo" son muestras, y ya con 5 puntos hay órdenes `σ` que no sirven.

### 6.2 Los órdenes válidos se vuelven raros

**Los órdenes válidos se vuelven raros.** Cantidad media de órdenes al azar hasta hallar uno válido, en patrones densos: `1,1` con 6 y 7 puntos; `7` con 8; `28` con 9; `106` con 10; más de `1.300` con 12.
Con 12 puntos, `3.000` órdenes al azar dejaron `192` de `300` patrones sin hallar. La búsqueda dirigida (`buscar_sigma.py`) los halla: arma `σ` de atrás hacia adelante y descarta todo sufijo sin orden `ω`.
Entonces la conjetura no sale de un argumento de conteo simple. Hace falta una regla para `σ`.

---

## 7. Qué no funciona

- **Con 7 puntos no todo punto puede ir primero** (§5). Con 6 o menos, sí.
- **No todo `σ` sirve.** En la 1-factorización de `K_6` sirven 240 de los 720 órdenes. Los conjuntos de etapas válidos son `{123, 123, 124, 124, 135}`; los inválidos, `{123, 123, 124, 125, 134}`.
- **No hay obstrucciones chicas.** En 12 patrones densos de 6 puntos, el menor sufijo sin orden `ω` tiene 5 puntos en `1.090` órdenes y 6 puntos en `3.050`. En una exploración aparte, con 7 puntos, aparecieron también sufijos mínimos de 7. No hallé una lista finita.
- **Crecer de atrás hacia adelante se traba.** Hay sufijos válidos que ningún punto extiende. Aparecen en los 12 patrones de la prueba.
- **El juego de disparos no es confluente.** Con `σ` válido, casi siempre hay jugadas legales que llevan a un callejón. En una muestra de `13.696` pares válidos, solo `198` no tienen callejones.
- **Con ternas colineales el entrelazado puede no existir.** Ahí una clase lleva varias fichas y (E1) se lee con multiconjuntos.
  `ternas_colineales.py`: `R` = plano afín de orden 3 (9 puntos) y `L` = recta del infinito (4 lugares). Búsqueda completa: ningún `(σ, ω)` cumple (E1). Registro: `ternas_colineales.log`.
  Es `PG(2,3)`. No contradice nada: el Teorema P13-Stanley lo cubre con 3 ejes. Dice que la Conjetura HI necesita la posición general.

Los puntos segundo a quinto salen de `observaciones.py` (registro `observaciones.log`). Son observaciones de un solo programa, sin control independiente.

---

## 7 bis. Prueba de esfuerzo de la Conjetura GP con patrones densos

Esto no es sobre pesos iguales. Usa los patrones de esta nota para probar las familias de certificados del Teorema L5 (`../cubrimiento`) con más puntos y más fusiones.
Para cada instancia: primero una pila de recta fija con el Lema 4 exacto; si no hay, una cadena de pelado de puntos de `L` sobre una pila de recta fija (Teorema CW″). Tope de tiempo por instancia.
Cada pila pasa `check_1axis`, de otra IA. Cada cadena con masa total hasta 120 se arma como ideal completo y se controla contra `h`. Las cadenas de masa mayor solo tienen el control del buscador.

**Patrón duro de 7 puntos** (§5), con un punto de `R` de peso `x < w` y seis de peso `w`. Ahí `(F)` no tiene solución. `esfuerzo_clase0.py`, registro `esfuerzo_clase0.log`:

| Pesos de `L` | Instancias | Recta fija | Cadena de pelado | Sin certificado | Cortadas por tope |
|---|---|---|---|---|---|
| livianos (`1..w`) | 60 | 60 | 0 | 0 | 0 |
| medios (`2..4w`) | 60 | 56 | 4 | 0 | 0 |
| mixtos | 60 | 60 | 0 | 0 | 0 |
| separados (sin pila `(P1)`, por el Lema N) | 60 | 0 | 60 | 0 | 0 |

**Censo denso.** Patrones al azar con casi todos los pares fusionados (lugares de hasta 3 pares). Pesos de `R`: iguales, casi iguales, chicos o anchos. Pesos de `L`: los cuatro regímenes de arriba. `censo_denso.py`, registro `censo_denso.log`:

| Puntos en `R` | Instancias | Recta fija | Cadena de pelado | Sin certificado | Cortadas por tope |
|---|---|---|---|---|---|
| 6 | 400 | 287 | 113 | 0 | 0 |
| 7 | 300 | 201 | 99 | 0 | 0 |

Lectura.
- Las dos familias del Teorema L5 alcanzan también en `940` instancias densas con 6 y 7 puntos. Ninguna quedó sin certificado.
- Con `L` separado la pila `(P1)` no existe y la cadena de pelado aparece siempre.
- Es evidencia para la Conjetura GP. No es una prueba: son muestras, con pesos enteros chicos en `R`.

---

## 8. Relación con resultados previos

- **Lema de fichas y `(F)`** (`H4R`): todo lo de acá es `(F)` en el caso de pesos iguales. El lema y su control son de sesiones anteriores.
- **Teorema γ** (`RF` §6.13): pesos de `R` iguales a `w ≥ a(L)`; ahí todo `ω` sirve. Acá `w` es cualquiera, pero `ω` y `σ` se eligen.
- **Teorema LU** (`RF` §6.3): puntos de `L` iguales y pesos de `R` cualesquiera. Es el caso dual.
- **Teoremas T, G1, G2 y D** (`H4R`, `insercion`): sin fusiones, o con fusiones de dos rectas disjuntas, con todo peso. El Corolario D1 solo los toca en el caso de pesos iguales.
- **Corolario de HX′** (`RF` §6.8): `R` unitario, Stanley por 3 ejes para todo `|R|`. HI daría 1 eje.
- **Todos los pesos iguales, en `L` y en `R`**: sale del Teorema A por escala (`RESULTADO.md` de la raíz, observación de escala). Acá los pesos de `L` son libres.
- **Gelfand-Tsetlin**: `NOTAS_INVESTIGACION.md` y `RESULTADO.md` §11 ya nombran esos patrones para las cadenas del Teorema 9, con pesos unitarios. Es otro objeto: allá las entradas son tamaños de cadenas, acá son lugares de `L`.

Qué es nuevo, hasta donde busqué en el repositorio: las Proposiciones E y P, la Observación PQ, los Lemas I y D, el Teorema RH7 y la Conjetura HI.

---

## 9. Ideas para una prueba de HI (sin verificar)

- **Grados hacia adelante.** Sea `G_j` el grafo de los pares de los primeros `j` lugares de `ω`. (E1) dice: a lo largo de `σ`, la cantidad de vecinos posteriores en `G_j` no crece y baja de a lo sumo 1 por paso, para todo `j`.
- **Lema D con memoria.** Para una inducción hace falta controlar dónde quedan los lugares de `B⁻` respecto de los lugares vivos. Un lugar muerto de `T_1` separa siempre. No hallé un invariante que se conserve.
- **Elegir `σ` por el primer y el último lugar** (§4.4): los primeros puntos de `σ` son transversales de dos emparejamientos a la vez.
- **Simetría.** En una 1-factorización, invertir `σ` conserva la validez: los conjuntos de colores hacia atrás también se entrelazan.
- **Paquetes** (§3.3): con pesos casi iguales el orden `σ` queda fijado por los pesos. Ahí `(F)` puede fallar aunque HI valga, y hacen falta los 3 ejes. HI no resuelve los casi empates.

---

## 10. Revisión y control independiente

**Revisión por otra IA** (Claude Sonnet 5.5, sesión separada). Informe: [`revision_homogeneo_INFORME.md`](revision_homogeneo_INFORME.md). Programas propios `revision_homogeneo_*`, escritos sin leer los míos.
- Pruebas de las Proposiciones E y P, de la Observación PQ, de los Lemas I y D y del Corolario D1: **correctas**. Reparos de redacción en P, PQ, I, D y §4.4: aplicados en esta versión.
- Argumento de las extensiones de §5: correcto. Lo controló en tamaño menor: las extensiones de los 11 representantes de 5 puntos alcanzan las 524 órbitas de 6 puntos.
- **Error hallado en el Teorema RH7.** El revisor leyó una versión anterior, que decía "pesos iguales salvo quizás uno" también con 7 puntos. Eso es falso. El enunciado de arriba ya está corregido. Yo había visto los 105 casos en mi propia corrida antes de recibir el informe; el revisor los halló por su cuenta y agregó el contraejemplo con pesos de §5.
- Cómputos repetidos con programas propios, uno de ellos en C++:

| Control | Resultado del revisor |
|---|---|
| Patrones con 4, 5 y 6 puntos | 8, 332 y 244.134; 0 sin orden. Con primer punto obligado: 32, 1.660 y 1.464.804 casos; 0 sin orden |
| 7 puntos | 524 órbitas, 9.901.639 extensiones; 0 sin orden. Con primer punto obligado: 69.311.473 casos, 105 sin orden, en 10 clases de isomorfismo |
| Pilas armadas desde la geometría | 6.000 instancias, 190.148 cortes del Lema 4; 0 fallas. Incluye pesos de `L` separados y de 1 a 9 millones |
| Ideales completos | 600, con `h` calculado desde el polinomio de Tutte; 0 fallas |
| Control negativo | `ω` al azar: fallan 1.139 de 1.489. Un peso de `R` cambiado: fallan 1.047 de 1.500 |
| Plano afín de orden 3 | Los 8.709.120 pares `(σ, ω)`: ninguno cumple (E1). Lo mejor: 7 de 8 transiciones |
| Lemas | 10.866 ternas para P, PQ y la simetría; 1.500 casos del Lema I; 3.000 del Lema D; 33.960 órdenes del Corolario D1; 0 discrepancias |

Qué no revisó: la evidencia de §6, las observaciones de §7 salvo el plano afín, y los resultados citados en §8. Leyó las pruebas del Lema de fichas y del Lema N y las encontró correctas, sin repetir sus controles.

**Segundo intento sobre la Conjetura HI** (§6.1 bis): informe `prueba_HI2_INFORME.md`. Revisado por una tercera IA (`revision_HI2_INFORME.md`): sin errores matemáticos; detalle en §6.1 bis.

**Intento de prueba de la Conjetura HI por otra IA** (Claude Opus 5.5, sesión separada). Informe: [`prueba_HI_INFORME.md`](prueba_HI_INFORME.md). No halló prueba general ni contraejemplo. Sus resultados parciales y su respaldo están en §6.1.

---

## 11. Cómo correr

```
python3 particulas.py exhaustivo 6               # todos los patrones con 6 puntos; segundos
python3 particulas.py primero 6                  # con cada punto obligado a ir primero; un minuto
python3 exhaustivo7.py reps                      # escribe reps6.json
sh correr_k7.sh                                  # 7 puntos, por la cola de la Mac; registro exhaustivo_k7.log
python3 validar_homogeneo.py 1 1500              # pilas e ideales con el verificador de otra IA
python3 validar_homogeneo.py 3 1000 negativo     # control negativo
python3 factorizaciones.py todas8                # las 6.240 1-factorizaciones de K_8
python3 buscar_sigma.py azar 12 300 0.97 6 4     # búsqueda dirigida, 12 puntos; 4 minutos
python3 ternas_colineales.py 3                   # plano afín de orden 3: no existe entrelazado
python3 observaciones.py                         # las observaciones de la sección 7
python3 paquetes.py                              # el patrón de 7 puntos sin (F); un minuto
python3 esfuerzo_clase0.py 11 120 150            # prueba de esfuerzo en ese patrón; por la cola
python3 censo_denso.py 22 300 7 180              # censo denso con 7 puntos; por la cola
```
