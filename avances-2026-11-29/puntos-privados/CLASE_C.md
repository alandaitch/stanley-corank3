# Cabezas reutilizadas: el paso comparable y el eje que no es 3

Fecha: 29 de noviembre de 2026. Trabajo de una IA, sin revisión humana.
Rutas relativas a `avances-2026-11-29/puntos-privados/`.
Controles: `control_cc.py`, `control_orden.py` (Lema de dos libres, Teorema E6, ejemplo de cinco órdenes malos) y `control_censo3.py` (Teorema E8). La enumeración es la prueba de E6 y de E8. No entra en los Lemas 6 a 8.
La nota anterior es `RESULTADO.md` (Teorema PP).

## Tabla de estados

| # | Afirmación | Estado |
|---|---|---|
| CC | Teorema CC. Si las ternas admiten un calendario comparable (definición en §1), hay un arreglo en posición general con `N_A = N`. | **probado** (esta nota, sin computadora) |
| CC′ | Corolario. En esa familia, el vector `h` del dual es una O-sucesión pura para todo peso. | **probado, condicional al Teorema B** de `../arreglos/RESULTADO.md` |
| Ej | El ejemplo de §6 no es un bosque y una de sus ternas no tiene punto propio. Entra en CC y no entra en el Teorema F ni en PP. | **probado** (la realización es el Teorema CC; el ciclo y la falta de punto propio son un conteo) |
| Eje | Con las bases libres en la antidiagonal monótona `(B^i, −B^i)`, el eje libre que no es el 3 puede forzar `Δx = 0` para todo `T`. Ejemplo de 13 puntos en §7. | **probado** (las dos expresiones son idénticas) |
| Ord | De los 24 órdenes del sistema de 13 puntos, los 20 que no cumplen `e(0) < e(1) < e(2)` cumplen el Lema 8. | **probado** para ese sistema (enumeración finita) |
| E6 | Teorema E6. Todo calendario con 3 libres y a lo sumo 6 cabezas tiene un orden que cumple el Lema 8. | **probado por enumeración completa** (36640 calendarios, `control_orden.py`) |
| E8 | Teorema E8. Todo calendario con 3 libres y a lo sumo 8 cabezas tiene un orden con posición general formal. | **probado por enumeración completa** (15199840 calendarios). El control de `τ` no está en ese censo |
| 2L | Con exactamente dos libres hay a lo sumo una cabeza, y los dos órdenes cumplen el Lema 8. | **probado**, sin censo |
| Gen | En el ejemplo del revisor (10 puntos), la misma construcción tiene posición general y las ternas previstas, y (Gen) falla. | **cómputo** (un caso). (Gen) no hace falta para realizar; el hueco de la prueba vieja no se cierra con (Gen) |

Rectas de 4 o más puntos y la Conjetura AR no avanzan aquí. En posición general un punto de cruce está en a lo sumo tres rectas (Hecho 2). Una recta de 4 puntos pide rayos superpuestos.

## 1. Calendario comparable

`N` es un espacio lineal simple de rango 3. Las rectas tienen 2 o 3 puntos.
Las ternas son las rectas de 3 puntos. Un **calendario** elige, en cada terna, una cabeza, y ordena las cabezas `h_1, …, h_t` de modo que las dos bases de `h_j` ya estén entre los puntos libres y las cabezas anteriores.

Cada punto recibe una etiqueta `(α, β)` de enteros.

- Un punto libre `f` recibe un índice `i(f)`, distinto para cada libre, y la etiqueta `(i(f), i(f))`.
- La cabeza `h` con bases `P` y `Q` exige `α(P) < α(Q)` y `β(P) < β(Q)`.
  Su etiqueta es `(α(P), β(Q))`. Se llama a `P` el padre en `x` y a `Q` el padre en `y`.

El calendario es **comparable** si existe una numeración de los libres para la cual esas dos desigualdades valen en cada cabeza.
Cada par de bases se usa a lo sumo una vez: dos puntos determinan una sola recta.

El Teorema PP es el caso en que toda base es libre. Ahí la numeración `i < j` en el par `{i, j}` alcanza.
El §6 da un calendario comparable que no es un bosque y que tiene una terna sin punto propio.

## 2. Construcción

Sea `B ≥ 4` un entero. `S_i = B^i`.
A cada cabeza `h` se le asigna un real `T_h`.
Se escribe `λ(u) = Σ_{t ∈ L(u)} T_t` y `μ(u) = Σ_{t ∈ M(u)} T_t`, con cadenas:

- Libre: `L = M = ∅`.
- Cabeza `h` de padres `P, Q`: `L(h) = L(P) ∪ {h}`, `M(h) = M(Q) ∪ {h}`.

El ápice es

`x(u) = S_{α(u)} − λ(u)`, `y(u) = −S_{β(u)} − μ(u)`.

Direcciones: `e_1 = (1, 0)`, `e_2 = (0, 1)`, `e_3 = (−1, −1)`.
El rayo `ρ_j` sale del ápice en la dirección `−e_j`.

**Lema 1 (cruce).** Sean `P, Q` con `α(P) < α(Q)`, `β(P) < β(Q)`, y `0 ≤ λ, μ`.
Sea `T > 0`. Si la suma de todos los `T` que aparecen es menor que `1`, entonces el cruce de `P` y `Q` es

`v = (x(P), y(Q))`,

está en el rayo sur de `P` y en el rayo oeste de `Q`, y el eje libre es el `3`.
El ápice `v + T e_3` es el de la cabeza, y `v` está en su rayo noreste con parámetro `T`.

Prueba. `x(Q) − x(P) = S_{α(Q)} − S_{α(P)} − λ(Q) + λ(P)`.
La diferencia de potencias es al menos `B − 1 ≥ 3`, y `|λ(Q) − λ(P)| < 1`. Luego `x(P) < x(Q)`.
Igual, `y(P) > y(Q)`.
La diferencia de ápices tiene primera coordenada positiva, segunda negativa y tercera `0`.
El cruce del Hecho 1 es `c_P − (y(P) − y(Q)) e_2 = (x(P), y(Q))`.
También es `c_Q − (x(Q) − x(P)) e_1`.
Los rayos son `ρ_2` de `P` y `ρ_1` de `Q`. El eje que falta es el `3`. ∎

## 3. Formas que no son idénticamente nulas

Las coordenadas viven en el grupo abeliano libre con base `{S_i} ∪ {T_h}` hasta que se especializan.
Una forma es **nula** si todos sus coeficientes son cero.
Si no es nula, al poner `S_i = B^i` y tomar los `T_h > 0` fuera de un conjunto fino, no se anula: la parte en las `S_i` es un entero distinto de cero si no es la forma cero (representación en base `B` con dígitos chicos), y si esa parte es cero queda un polinomio lineal no nulo en los `T`.

**Lema 2.** Sean `a < b` y `c < d`. Entonces `S_a + S_b = S_c + S_d` si y solo si `{a, b} = {c, d}`.
Si `A, B, C` son distintos, `S_A + S_B ≠ 2 S_C`.

Prueba. Si `a < c`, al dividir por `S_a` el lado izquierdo es `1` módulo `B` y el derecho es `0`.
El caso `2 S_C` es el de `RESULTADO.md`, Lema 4, con la misma cuenta de tamaños. ∎

**Lema 3 (cadenas).** La forma `μ(A) − λ(B) + λ(P) − μ(Q)` es nula cuando `A = Q` y `B = P`.
También es nula si `P = B` y `A, Q` son libres, aunque `A ≠ Q`, y si `Q = A` y `B, P` son libres, aunque `B ≠ P`.
No hay otros casos.
Si además `{α(B), β(A)} = {α(P), β(Q)}`, o si `α(P) = α(P')` y `β(Q) = β(Q')` en la aplicación del Lema 4, esos casos extra obligan la igualdad de los cuatro papeles.

Prueba. Un libre tiene cadenas vacías. Si no hay ninguna cabeza en las cuatro cadenas, los cuatro puntos son libres y la forma es cero.
La condición de potencias `{α(B), β(A)} = {α(P), β(Q)}` y `α = β` en cada libre dan `α(B) = α(P)` y `β(A) = β(Q)`, luego `B = P` y `A = Q`.

Si hay cabezas en las cadenas, sea `W` la más nueva.
`W` está en la cadena `x` de un punto `U` solo si `U = W` o `U` es un descendiente posterior de `W` en el árbol de padres `x`. Igual con `y`.
Un descendiente es una cabeza más nueva. Entonces `W` mismo es uno de `A, B, P, Q`: si solo fuera un ancestro propio, el descendiente que lo arrastra sería una cabeza más nueva en las cadenas.

- Si `W = B`, el coeficiente de `T_W` en `−λ(B)` es `−1`.
  También está en `λ(P)` solo si `P = W`. No está en `μ(A)` ni en `μ(Q)`: eso pediría un descendiente `y` más nuevo que `W`.
  Si `P ≠ B`, el coeficiente queda `−1`.
  Si `P = B`, la forma se reduce a `μ(A) − μ(Q)`.
  Dos cabezas con la misma cadena `y` son el mismo punto: la cabeza más nueva de `M(U)` es `U`.
  Un libre tiene cadena vacía y una cabeza no. Luego `μ(A) = μ(Q)` solo si `A = Q`, o si los dos son libres.
  El segundo subcaso es el extra del enunciado.
- Si `W = A`, el mismo razonamiento: o el coeficiente es `+1`, o `Q = A` y la forma se reduce a `λ(P) − λ(B)`, nula solo si `B = P` o si `B` y `P` son libres.
- Si `W = P` y `P ≠ B`, el coeficiente en `λ(P)` es `+1` y no se cancela.
- Si `W = Q` y `Q ≠ A`, el coeficiente en `−μ(Q)` es `−1` y no se cancela.

En los casos que sobreviven, `A = Q` y `B = P`, o se está en uno de los dos extras de libres del enunciado. ∎

## 4. Posición general y ternas de más

**Lema 4.** Con la suma de los `T_h` menor que `1`, para cada punto viejo `u` las tres formas

`x(h) − x(u)`, `y(h) − y(u)`, `(x(h) − y(h)) − (x(u) − y(u))`

no son nulas. Aquí `h` es la cabeza nueva, de padres `P, Q`.

Prueba. `T_h` no está en ningún punto viejo.

`x(h) = S_{α(P)} − λ(P) − T_h`. El coeficiente de `T_h` es `−1`, así que `x(h) − x(u)` no es nula.
Igual `y(h) − y(u)`.

Queda `x(h) − y(h) = S_{α(P)} + S_{β(Q)} − λ(P) + μ(Q)`.
El `T_h` se cancela. Si `(α(P), β(Q)) ≠ (α(u), β(u))`, el Lema 2 dice que la parte en las `S_i` no es cero
(`α(P) < β(Q)` porque `α(P) ≤ β(P) < β(Q)`, y `α(u) ≤ β(u)`; el caso `2 S_i` de un libre está en el Lema 2).
Si las etiquetas coinciden, `u` es una cabeza vieja con padres `P', Q'` tales que `α(P') = α(P)` y `β(Q') = β(Q)`.
La diferencia de las partes en `T` es `λ(P') − λ(P) + μ(Q) − μ(Q')`.
El Lema 3 la anula solo si `P' = P` y `Q' = Q`, o en los casos extra de libres.
Esos casos extra piden, por ejemplo, `P' = P` y `Q, Q'` libres. Entonces `β(Q) = β(Q')` y los dos índices libres coinciden, luego `Q = Q'`.
Otra vez el mismo par de bases. Está prohibido. ∎

**Lema 5.** Sea `{A, B, h}` una terna que no es la de los padres `P, Q`.
La forma de cada uno de los seis roles no es nula.
En el rol previsto, con la cabeza en el eje `3`, el padre `x` en el eje `2` y el padre `y` en el eje `1`, la forma es nula y los tres parámetros de rayo son positivos.

Prueba. La ecuación del rol `(1, 2, 3)` es `ψ = x_2 − y_1 − x_3 + y_3`, como en el Teorema PP.
Si la cabeza está en el primer lugar, `−y(h)` aporta coeficiente `+1` a `T_h`.
Si está en el segundo, `x(h)` aporta `−1`.
Esos cuatro roles (dos puntos viejos, y la cabeza en el eje `1` o en el `2`) no son la forma nula.

Si la cabeza está en el tercer lugar,
`x(h) − y(h) = S_{α(P)} + S_{β(Q)} − λ(P) + μ(Q)`,
y `ψ = S_{α(B)} + S_{β(A)} − S_{α(P)} − S_{β(Q)} − λ(B) + μ(A) + λ(P) − μ(Q)`.
Si los pares de índices difieren, el Lema 2 deja la parte en `S` distinta de cero.
Si `{α(B), β(A)} = {α(P), β(Q)}`, queda la forma del Lema 3.
Con esa igualdad de índices, los casos extra de libres también dan `A = Q` y `B = P`.
La terna es la prevista.
El rol con los padres al revés, cuando también da forma nula, sigue siendo la misma terna de tres puntos.

En el rol previsto el Lema 1 da parámetros positivos. ∎

## 5. Teorema

**Teorema CC.** Si `N` admite un calendario comparable y no está contenido en una recta, existe un arreglo en posición general con `N_A = N`.

**Corolario CC.** Para todo vector de pesos, el vector `h` del dual es una O-sucesión pura.
Depende del Teorema B de `../arreglos/RESULTADO.md`. No lo reprobé.

Prueba del teorema. Hay finitas formas de los Lemas 4 y 5, una por cada par y cada rol, y ninguna es nula fuera de las ternas previstas.
Se eligen los `T_h > 0` con suma menor que `1`, fuera de los ceros de esas formas.
El Lema 1 realiza cada terna prevista.
El Lema 4 da la posición general: los tres números `Δx`, `Δy` y `0` son distintos.
El Lema 5 impide ternas de más.
En posición general cada par se corta una vez y por un punto pasan a lo sumo tres rectas (Hechos 1 y 2 de `../arreglos/PRUEBA_COORDINADOR.md`).
Los bloques de 3 puntos son las ternas del calendario. Los demás pares son bloques de 2 puntos. ∎

El conjunto de `T` buenos es abierto y denso en la región de suma menor que `1`.

## 6. Un ejemplo que no es bosque ni tiene punto propio

Libres `0, 1, 2, 3`, con etiquetas `(i, i)`.

| Cabeza | Bases | Etiqueta | Terna |
|---|---|---|---|
| `h1` | `0 < 1` | `(0, 1)` | `{0, 1, h1}` |
| `h2` | `1 < 2` | `(1, 2)` | `{1, 2, h2}` |
| `h3` | `0` y `h2` | `(0, 2)` | `{0, h2, h3}` |
| `h4` | `h1` y `3` | `(0, 3)` | `{h1, 3, h4}` |

Cada comparación es estricta. El calendario es comparable.

La terna `{0, 1, h1}` no tiene punto propio: `0` también está en `{0, h2, h3}`, `1` también está en `{1, 2, h2}`, y `h1` también está en `{h1, 3, h4}`.
El Teorema PP no aplica.

El grafo de incidencia tiene el ciclo
`{0,1,h1} — 0 — {0,h2,h3} — h2 — {1,2,h2} — 1 — {0,1,h1}`.
No es un bosque. El Teorema F no aplica.

El orden `0, 1, 2, 3, h1, h2, h3, h4` está en la clase C: cada cabeza es posterior a sus bases y completa una sola terna.
El Teorema CC realiza esta `N` en posición general, para todo peso.

## 7. Eje distinto de 3

Si la cabeza se apoya en el eje libre que salga del cruce, no siempre es el `3`.
Sobre la antidiagonal monótona `c_i = (B^i, −B^i)`, con `T` más nuevos mucho más chicos, las expresiones de los ápices son formas lineales en `{B^i}` y `{T_h}`, y el par de rayos queda fijado por el término dominante.

En esas formas hay choques idénticos. El más chico que hallé tiene 13 puntos.
Los pasos, con `L` libre y `C(p, q)` cabeza de esas bases, son

`L, L, L, C(1,2), C(0,2), C(0,3), C(1,5), C(0,6), C(5,7), C(2,6), L, C(6,8), C(4,6)`.

Los puntos `3` y `12` tienen la misma expresión para `x`:
`x = B^1 − T_3`.
No depende del valor de `B` ni de los otros `T`.
La diferencia es la forma cero. Para todo `T_3` y todo `B ≥ 2` se tiene `Δx = 0`, y no hay posición general.
Lo comprobé también con ápices numéricos (`control_cc.py`).

Cambiar `B` por una base mayor no separa esas dos expresiones: son la misma fórmula.
Un orden distinto de los exponentes de los cuatro libres sí cambia el par de rayos del primer cruce.
En 20 de los 24 órdenes, con `B = 5` y `T` en progresión `20^{−k}`, el arreglo queda en posición general y con las ternas previstas.
Eso es un cálculo finito de ese ejemplo, no una regla general.

## 7 bis. Qué copias son posibles

El modelo formal usa la base `{S_k} ∪ {T_h}`. El libre de exponente `e` aporta `x = S_e`, `y = −S_e`.
En cada cabeza el par de rayos es el único cuyos dos parámetros tienen signo dominante positivo, si existe.

**Lema 6 (coordenada movida).** Al crear la cabeza `h`, una de las tres cantidades `x`, `y`, `x − y` recibe a `T_h` con coeficiente `±1`.
Ningún punto anterior contiene `T_h`. Esa cantidad no puede igualar formalmente a la del punto anterior.

Prueba. El ápice nuevo es `v + T_h e_β`.
- Eje `e_1 = (1, 0)`: `x` gana `+T_h`.
- Eje `e_2 = (0, 1)`: `y` gana `+T_h`, y `x − y` gana `−T_h`.
- Eje `e_3 = (−1, −1)`: `x` y `y` ganan `−T_h`, y `x − y` no cambia.
En los tres casos hay al menos una de las tres cantidades con coeficiente `±1` en `T_h`. ∎

**Lema 7 (la única copia peligrosa).** Una igualdad formal entre la cabeza nueva y un punto anterior solo puede estar en la coordenada que el eje libre no mueve:
`y` si el eje es horizontal, `x` si el eje es vertical, y `x − y` si el eje es el `3`.
Es el caso de los puntos `3` y `12`: la cabeza `12` sale con eje vertical y su `x` copia la expresión entera `S_1 − T_3`, que ya era el `x` de la cabeza `3`.

Dentro de un orden de exponentes el par de rayos está fijo. La copia es una igualdad de formas, independiente de los valores numéricos de ese cono.
O la diferencia es la forma cero y todo el cono falla, o no lo es.

**Lema 8 (puente).** Sea un orden de exponentes tal que:
1. en cada cabeza hay un único par de rayos con los dos parámetros de signo dominante positivo;
2. cada `Δx`, `Δy` y `Δ(x − y)` es una forma no nula;
3. ninguna terna no prevista tiene un rol cuyos tres `τ` tengan signo dominante positivo.

Entonces, para todo `B` bastante grande y todo `T_h = ε^{h+1}` con `ε > 0` bastante chico, el arreglo geométrico está en posición general y sus ternas son las del sistema.

Prueba. Una forma no nula `Σ c_k S_k + Σ d_h T_h`, evaluada en `S_k = B^k` y `T_h = ε^{h+1}`, tiene el signo de su término dominante: la mayor potencia de `B` con coeficiente no nulo, o, si no hay parte en `B`, el `T_h` de índice menor.
Para `B` grande y `ε` chico los signos del modelo pasan al arreglo.
Los parámetros de rayo positivos siguen positivos, así que cada cabeza cae en el rayo libre y la terna prevista existe.
Las diferencias de posición general no se anulan.
Si tres rectas concurrieran en un rol no previsto, los tres `τ` serían positivos y `ψ` sería cero.
Si `ψ` no es la forma cero, no se anula en esa especialización.
Si lo es, el punto 3 prohíbe que los tres signos dominantes de `τ` sean positivos. ∎

**Proposición (el sistema de 13 puntos).** De los 24 órdenes de los cuatro libres, exactamente cuatro hacen nula una forma de posición general.
Son los órdenes con `e(0) < e(1) < e(2)`. En los otros veinte el modelo cumple las hipótesis del Lema 8, incluido el control de los `τ`.
Luego ese sistema, que está en la clase C, admite un arreglo en posición general.
La enumeración es finita y está en `control_orden.py`. El control geométrico de esos veinte órdenes, con fracciones, está en `control_cc.py`.

## 7 ter. La existencia en general

**Conjetura del orden.** En todo calendario de la clase C hay un orden de exponentes de las bases libres que cumple las tres hipótesis del Lema 8.

Sigue abierta fuera de los teoremas de abajo. No apareció un calendario en el que todos los órdenes fallen.

Un argumento de tipo Schwartz–Zippel dentro de un cono no alcanza: en el cono malo la diferencia es el polinomio cero. Hay que salir del cono. Separar las escalas de `x` y de `y` tampoco borra todas las copias: la del ejemplo de 13 puntos no usa la coordenada perturbada.

## 7 quater. Dos libres, y tres libres hasta ocho cabezas

**Lema (dos libres).** En un calendario con exactamente dos libres hay a lo sumo una cabeza, y los dos órdenes de exponentes cumplen el Lema 8.

Prueba. Mientras solo están los dos libres, la única pareja descubierta es la de ellos dos. La cabeza que la completa cubre las tres parejas del triángulo. No queda pareja descubierta, así que no hay segunda cabeza. Sin cabeza no hay forma que anular. Con la cabeza, sean `p < q` los exponentes. El cruce cae en el eje 3 y el ápice es `(S_p − T, −S_q − T)`. La diferencia `x − y` es `S_p + S_q`. Contra cada libre, una coordenada lleva a `T` con coeficiente `−1`. El otro orden intercambia `p` y `q`. Los dos pasan el Lema 8. El control enumera el calendario y confirma que no hay otro. ∎

**Teorema E6.** Todo calendario con 3 libres y a lo sumo 6 cabezas tiene un orden de exponentes que cumple las tres hipótesis del Lema 8.

Prueba. El conjunto de esos calendarios es finito: un punto nuevo es un libre, mientras falte alguno de los tres, o la cabeza de una pareja que todavía no está junta en una terna. La recursión visita cada secuencia una vez. Son 36640 calendarios. Para cada uno, los 6 órdenes se evalúan en el modelo de formas, con coeficientes enteros, y en el primer orden con posición general formal se controlan los `τ`. Ningún calendario se queda sin orden. El guion es `control_orden.py`. No es una muestra. ∎

Con 4 cabezas o menos los 6 órdenes tienen posición general formal. El primer orden malo aparece con 5 cabezas: hay 32 calendarios con exactamente un orden malo. Con 6 cabezas el máximo sube a 3 órdenes malos (32 calendarios). El conjunto malo no es, en general, una sola cadena `e(a) < e(b) < e(c)`.

**Teorema E8.** Todo calendario con 3 libres y a lo sumo 8 cabezas tiene al menos un orden de exponentes con posición general formal: par de rayos único y diferencias no nulas.

Prueba. El mismo recorrido, con las fórmulas directas de los seis patrones de signos. Son 15199840 calendarios. El histograma de cuántos órdenes fallan es

`0: 13916304, 1: 1183712, 2: 27832, 3: 68520, 4: 3312, 5: 160, 6: 0`.

Ninguno falla en los seis. El registro es `control_censo3.log`. Este censo no mira los `τ`: es la mitad de posición general del Lema 8, no el lema entero. Hasta 6 cabezas el `τ` ya está en el Teorema E6.

El calendario más ajustado que halló el censo tiene 8 cabezas y un solo orden vivo, el `(1, 2, 0)`:

`L, L, L, C(0,1), C(0,2), C(2,3), C(3,4), C(0,6), C(4,7), C(1,8), C(5,7)`.

Ese orden pasa el control de `τ`. Con `B = 5` y `T` en progresión `20^{−k}` el arreglo tiene posición general y exactamente esas ternas (`control_orden.py`). Las 31 cabezas legales que se le pueden agregar conservan ese mismo orden, y en las 31 el `τ` sigue bien. No es un teorema para 9 cabezas: es una sola familia.

Los seis órdenes se parten en tres pares. En el par del libre `f`, el exponente de `f` es la mediana de los tres. Hasta 6 cabezas, todo calendario conserva entero alguno de esos pares (`control_censo3.py` con `MAXH=6` da cero calendarios sin par). Con 8 cabezas eso ya es falso: 184 calendarios no conservan ningún par entero, y 160 de ellos dejan un solo orden. Una prueba que diga "siempre sobrevive la mediana de cierto libre" no existe, porque estos calendarios la contradicen.

Pegar seis copias del gadget mínimo sobre los mismos tres libres, una por cada orden, no es un calendario de la clase C. Cada copia gasta dos de las tres parejas de libres, y una pareja no se puede completar dos veces. Con cuatro libres, tres gadgets de aristas disjuntas dejan 13 de los 24 órdenes vivos, y uno de ellos pasa el `τ`. Una búsqueda que agrega cabezas para maximizar los órdenes malos llegó a 17 de 24 y no a 24. No es un censo de cuatro libres.

## 8. (Gen) en el ejemplo del revisor

Los pasos del informe de rectas largas, §B.3, son

`L, L, L, C(1,2), C(0,3), C(1,4), L, C(2,5), C(0,2), C(1,8)`.

Con exponentes `0,1,2,…` y `T` chicos y distintos, el control da posición general y exactamente esas ternas.
(Gen) falla: algún vértice doble tiene un punto sobre el semieje libre de atrás.
La realización no necesita (Gen). La prueba por inducción de `../ar-induccion` sí lo pedía, y ese invariante sigue sin conservarse en una región abierta. Esta nota no repara esa prueba. La evita en el calendario comparable, donde el eje es siempre el `3` y las formas se comparan de una vez.

## 9. Qué queda abierto

1. **La Conjetura del orden, fuera de E6.** El Teorema E6 la cierra para 3 libres y a lo sumo 6 cabezas, con el Lema 8 entero. El Teorema E8 la cierra a medias hasta 8 cabezas: hay orden con posición general formal, y falta el `τ` en el censo grande. Desde 9 cabezas, y desde 4 libres, no hay censo.
2. El lugar concreto donde un contraejemplo tendría que asomar: los 160 calendarios de 8 cabezas con un solo orden vivo. En uno de ellos, las 31 cabezas siguientes no matan ese orden. Falta ver si alguna cadena más larga sí lo mata, o probar que el último orden no se puede matar.
3. Si la conjetura se cierra del todo, el Lema 8 realiza la clase C y el Teorema B da Stanley con todos los pesos para las geometrías de rango 3 con rectas de a lo sumo 3 puntos.
4. Rectas de 4 o más puntos. En posición general un cruce reúne a lo sumo tres rectas. Hacen falta rayos superpuestos. Ahí sigue la Conjetura AR.
5. No usar, para una prueba, la frase "el conjunto malo es una cadena monótona de libres". Es cierto en el ejemplo de 13 puntos y en los 32 calendarios de 5 cabezas. Es falso desde 6 cabezas, donde hay calendarios con 3 órdenes malos. Tampoco sirve "siempre sobrevive entero el par en el que un libre es la mediana": es falso en 184 calendarios de hasta 8 cabezas.
