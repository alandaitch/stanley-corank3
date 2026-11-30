# Cabezas reutilizadas: el paso comparable y el eje que no es 3

Fecha: 29 de noviembre de 2026. Trabajo de una IA, sin revisión humana.
Rutas relativas a `avances-2026-11-29/puntos-privados/`.
Controles: `control_orden.py` (E6 y el contraejemplo), `control_cuatro.py` (4 libres hasta 5 cabezas, Python), `censo3` (E8 y los 36 pares hasta 9 cabezas) y `censo4.c` (4 libres hasta 7 cabezas). La enumeración es la prueba de esos censos. El Lema 8′ no depende de ella. Los Lemas 6 a 8 tampoco.
La nota anterior es `RESULTADO.md` (Teorema PP).

## Tabla de estados

| # | Afirmación | Estado |
|---|---|---|
| CC | Teorema CC. Si las ternas admiten un calendario comparable (definición en §1), hay un arreglo en posición general con `N_A = N`. | **probado** (esta nota, sin computadora) |
| CC+ | Teorema CC+. Generalización a calendarios **débilmente comparables** (§5 bis): admite empates `α(P) = α(Q)` y/o `β(P) = β(Q)` siempre que el cono abierto de desempates en `T_h > 0` sea no vacío. Supera la cota de 6 cabezas de CC en 3 libres (ejemplo de 11 puntos). | **probado** (§5 bis, sin computadora; control `control_cc_plus.py` / `control_cc_plus.log`) |
| CC′ | Corolario. En esa familia, el vector `h` del dual es una O-sucesión pura para todo peso. | **probado, condicional al Teorema B** de `../arreglos/RESULTADO.md` |
| Ej | El ejemplo de §6 no es un bosque y una de sus ternas no tiene punto propio. Entra en CC y no entra en el Teorema F ni en PP. | **probado** (la realización es el Teorema CC; el ciclo y la falta de punto propio son un conteo) |
| Eje | Con las bases libres en la antidiagonal monótona `(B^i, −B^i)`, el eje libre que no es el 3 puede forzar `Δx = 0` para todo `T`. Ejemplo de 13 puntos en §7. | **probado** (las dos expresiones son idénticas) |
| Ord | De los 24 órdenes del sistema de 13 puntos, los 20 que no cumplen `e(0) < e(1) < e(2)` cumplen el Lema 8. | **probado** para ese sistema (enumeración finita) |
| E6 | Teorema E6. Todo calendario con 3 libres y a lo sumo 6 cabezas tiene un orden que cumple el Lema 8. | **probado por enumeración completa** (36640 calendarios, `control_orden.py`) |
| E8 | Teorema E8. Todo calendario con 3 libres y a lo sumo 8 cabezas cumple el Lema 8, `τ` incluido. | **probado por enumeración completa** (15199840 calendarios, `censo3`). Contrastado con el guion de Python en ≤6 cabezas |
| 4L | Cuatro libres y a lo sumo 5 cabezas: todo calendario cumple el Lema 8. | **probado por enumeración completa** (168710 calendarios, `control_cuatro.py`) |
| Ord-falla | La Conjetura del orden es falsa. Hay un calendario de 3 libres y 9 cabezas cuyos 6 órdenes tienen una forma nula. | **probado** (el calendario, en `control_orden.py`) |
| 8′ | Lema 8′. Lo mismo con `x = B^{α(f)}` e `y = −B^{β(f)}`, órdenes independientes. | **probado**, sin censo. Un real dentro del cono no borra una copia |
| P9 | 3 libres y ≤9 cabezas: todo calendario tiene un par `(α, β)` del Lema 8′. Los 16 que matan la antidiagonal tienen 3 o 6 pares, ninguno cero. | **probado por enumeración completa** (466456672 calendarios). Lista en `calendarios16.txt` |
| Ext | Una cabeza más sobre esos 16: 624 extensiones, ninguna con cero pares. El mínimo se queda en 3. | **cómputo** (`extiende16.py`, modelo de Python). Los 720 conos no se abrieron |
| ρ | En esos 16, los pares buenos son `β = ρ ∘ α` con `ρ = (2,0,1)`. | **explicado y probado** (§7 octavo): de los 36 pares para 3 libres, 18 fallan PG en los libres y 6 (`ρ⁻¹`) chocan en la primera cabeza. Solo quedan los 6 antidiagonales y los 6 de `ρ = (2,0,1)` |
| Ext2 | Dos cabezas más sobre los 16 (`29952` extensiones). 32 matan los 36 pares (8 por PG, 24 por `τ`), refutando la regla `β = ρ ∘ α` y el Lema 8′ de 36 pares en 14 puntos (`st14`). | **probado** (`extiende16_dos.py`, `control_extiende16_dos.log`) |
| R6 | `st16` (3 libres, 13 cabezas) mata los 720 conos y **toda** terna libre `(c_0, c_1, c_2) ∈ (R^2)^3` en el régimen `T_3 ≫ T_4 ≫ ⋯ ≫ T_{15} > 0` (cámaras abiertas y muros). Sin embargo, `st16` **sí** se realiza en PG con `T_h` finitos (ápices enteros explícitos). | **probado con certificado exacto de Farkas** (`certifica_st16_r6.py`, `certificado_st16_r6.json`, cero coma flotante en la verificación) + realización entera verificada (`control_extiende16_dos.log`) |
| Reid | Identidad de clausura de Reidemeister de 5 ternas: ya en el prefijo de 11 puntos del contraejemplo de §7 quinto, `x(v_{4,10}) = x(c_8)` es consecuencia algebraica de las ecuaciones de incidencia del tipo combinatorio antidiagonal. Refuta la estrategia de perturbación dentro de un tipo combinatorio fijo (`../ar-induccion` §3.4). | **probado**, sin computadora (§7 noveno) |
| 4L7 | 4 libres y ≤7 cabezas: todo calendario cumple el Lema 8 en la antidiagonal. | **probado por enumeración completa** (94688582 calendarios, `censo4.c`). Hasta 5 cabezas coincide con Python |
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

## 5 bis. Teorema CC+: calendarios débilmente comparables

La prueba de los Lemas 2 a 5 no usa las desigualdades estrictas `α(P) < α(Q)` ni `β(P) < β(Q)`, sino únicamente que `α(h) < β(h)` sea estricta en toda cabeza y que el cruce de cada cabeza `h` cumpla `x(P) < x(Q)` e `y(P) > y(Q)`. Esto permite extender el Teorema CC a empates en `α` y en `β`.

**Definición (calendario débilmente comparable).** Un calendario con numeración `i(f)` de los libres y etiquetas `(α(u), β(u))` definidas igual que en §1 (`(i(f), i(f))` en libres; `(α(P), β(Q))` en una cabeza `h` de padres `P, Q`) es **débilmente comparable** si:
1. en toda cabeza `h` de padres `P, Q` valen `α(P) ≤ α(Q)` y `β(P) ≤ β(Q)`;
2. el cono abierto `𝒦 ⊂ (0, 1)^t` de vectores `T = (T_{h_1}, …, T_{h_t})` con `T_h > 0`, `Σ_h T_h < 1` y
   - `λ(P) > λ(Q)` en cada cabeza con `α(P) = α(Q)`,
   - `μ(P) < μ(Q)` en cada cabeza con `β(P) = β(Q)`,
   es **no vacío**. (En particular, si siempre que `α(P) = α(Q)` vale `L(P) ⊃neq L(Q)` y siempre que `β(P) = β(Q)` vale `M(P) ⊂neq M(Q)`, el cono `𝒦` es toda la región `{T_h > 0, Σ T_h < 1}`.)

**Teorema CC+ (probado, sin computadora).** *Si `N` admite un calendario débilmente comparable y no está contenido en una recta, existe un arreglo en posición general con `N_A = N` (y, por el Teorema B de `../arreglos/RESULTADO.md`, el vector `h` del dual es una O-sucesión pura para todo vector de pesos).*

*Prueba.*
- *Desigualdad estricta `α(h) < β(h)`.* Por inducción sobre las cabezas: cada libre tiene `α = β`, y si toda cabeza previa cumple `α < β`, para la cabeza nueva `h` de padres `P, Q` vale `α(P) ≤ β(P) ≤ β(Q)`. Si fuera `α(P) = β(Q)`, quedaría `α(P) = β(P) = α(Q) = β(Q)`, de modo que `P` y `Q` serían dos puntos libres con el mismo índice, contradiciendo `P ≠ Q`. Luego `α(h) = α(P) < β(Q) = β(h)`.
- *Lema 1 (cruce en `𝒦`).* Para `T ∈ 𝒦`: si `α(P) < α(Q)`, `x(Q) − x(P) ≥ B − 1 − 1 > 0`; si `α(P) = α(Q)`, `x(Q) − x(P) = λ(P) − λ(Q) > 0` por definición de `𝒦`. Análogamente, si `β(P) < β(Q)`, `y(P) − y(Q) ≥ B − 1 − 1 > 0`; si `β(P) = β(Q)`, `y(P) − y(Q) = μ(Q) − μ(P) > 0`. Por lo tanto, todo punto `T ∈ 𝒦` realiza cada cabeza `h` en `(x(P), y(Q)) + T_h e_3` con eje libre `3`.
- *Lemas 2, 3, 4 y 5.* Sus demostraciones de §§3–4 se aplican palabra por palabra: el Lema 3 solo usa la cabeza más nueva `W` en `{A, B, P, Q}` (y en los casos `W = B = Q` o `W = A = P`, `T_W` entra con el mismo signo en los dos términos, coeficiente `±2 ≠ 0`); el Lema 4 solo usa `α(P) < β(Q)` (probado arriba); el Lema 5 usa el Lema 2 (con `α(P) < β(Q)`) y el Lema 3.
- *Elección de `T`.* Como `𝒦` es abierto y no vacío en `ℝ^t`, y los ceros de las finitas formas no nulas de los Lemas 4 y 5 son hiperplanos propios, existe `T ∈ 𝒦` fuera de todos ellos. Ese `T` da un arreglo en posición general con exactamente las ternas del calendario. ∎

**Separación estricta respecto del Teorema CC.** Con 3 libres `{0, 1, 2}`, un calendario estrictamente comparable (`Teorema CC`) admite a lo sumo 6 cabezas (una de etiqueta `(0,1)`, una de `(1,2)` y a lo sumo 4 de `(0,2)`, es decir `m ≤ 9` puntos). El siguiente espacio lineal de 11 puntos (3 libres y 8 cabezas) entra en el Teorema CC+ con empates en `α`, en `β` y un doble empate en `8 = C(6, 7)`:
`3 = C(0,1)`, `4 = C(1,2)`, `5 = C(0,2)`, `6 = C(3,5)` (`α = 0`: `T_3 > T_5`), `7 = C(5,4)` (`β = 2`: `T_5 < T_4`), `8 = C(6,7)` (doble empate `(0,2)`: `T_3 + T_6 > T_5 + T_7` y `T_5 + T_6 < T_4 + T_7`), `9 = C(3,7)` (`α = 0`: `T_3 > T_5 + T_7`), `10 = C(6,4)` (`β = 2`: `T_5 + T_6 < T_4`).
El cono `𝒦` contiene a `T = (1/3, 1/4, 1/17, 1/23, 1/29, 1/31, 1/37, 1/41)`. Verificado con ápices enteros exactos por `control_cc.chequea` (`PG=True, ternas=True, celdas=[]`) junto con 100/100 calendarios débilmente comparables al azar (217 empates simples y 107 dobles) en `control_cc_plus.py` (`control_cc_plus.log`).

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

**Lema 8′ (exponentes independientes).** Sean `α` y `β` dos biyecciones de los libres en `{0, …, f − 1}`. El libre `f` se coloca en `(B^{α(f)}, −B^{β(f)})`. El resto de la construcción es el del Lema 8: en cada cabeza, el par de rayos es el único cuyos dos parámetros tienen signo dominante positivo, si existe.

Si ese par existe y es único en cada cabeza, cada `Δx`, `Δy` y `Δ(x − y)` es una forma no nula, y ninguna terna no prevista tiene un rol con los tres `τ` de signo dominante positivo, entonces para todo `B` bastante grande y todo `T_h = ε^{h+1}` con `ε > 0` bastante chico el arreglo está en posición general y sus ternas son las del calendario.

Prueba. Los Lemas 6 y 7 no usan la forma de los libres: solo que la cabeza nueva suma `±T_h` a una coordenada. Siguen valiendo, y la única copia posible con un punto anterior es la coordenada que el eje libre no mueve.

Las diferencias `Δx`, `Δy` y `Δx − Δy` de las dos bases son formas. Si ninguna es cero, sus signos dominantes son uno de los seis patrones, excluyentes. Cada patrón determina un par de rayos y unas fórmulas de cruce con coeficientes enteros. El ápice nuevo es una forma entera en `{U_0, …, U_{f−1}} ∪ {T_h}`, donde `U_k` es el símbolo de `B^k`. Si `α(f) = β(f)` para todo libre, se recupera la antidiagonal y el Lema 8.

Una forma no nula, evaluada en `U_k = B^k` y `T_h = ε^{h+1}`, tiene el signo de su término dominante: la mayor potencia de `B` con coeficiente no nulo, o, si no hay parte en `B`, el `T_h` de índice menor. A partir de ahí la prueba es la del Lema 8: los rayos positivos siguen positivos, las diferencias no se anulan, y un rol no previsto con `ψ` idénticamente cero está prohibido por el signo de los `τ`. ∎

Dentro de un par `(α, β)` la copia es constante: o la forma es cero para todo `B` y todo `T`, o no lo es. Un valor genérico de los exponentes, dentro del mismo orden, no deshace una copia. Lo que cambia de cono es el orden, no un real dentro del cono. Con 3 libres, si los tres exponentes de `x` y los tres de `y` son permutaciones del mismo `{0,1,2}`, hay 36 conos. Si se pide que los seis sean todos distintos, hay `6! = 720` conos, y una copia que venía de sumar un `B^k` de `x` con otro de `y` puede partirse. Eso no borra las copias que no mezclan las dos escalas.

**Proposición (el sistema de 13 puntos).** De los 24 órdenes de los cuatro libres, exactamente cuatro hacen nula una forma de posición general.
Son los órdenes con `e(0) < e(1) < e(2)`. En los otros veinte el modelo cumple las hipótesis del Lema 8, incluido el control de los `τ`.
Luego ese sistema, que está en la clase C, admite un arreglo en posición general.
La enumeración es finita y está en `control_orden.py`. El control geométrico de esos veinte órdenes, con fracciones, está en `control_cc.py`.

## 7 ter. La existencia en general

**Conjetura del orden.** En todo calendario de la clase C hay un orden de exponentes de las bases libres, sobre la antidiagonal `(S_e, −S_e)`, que cumple las tres hipótesis del Lema 8.

Es falsa. El calendario está en §7 quinto. Los teoremas E6 y E8 dicen hasta dónde llega antes de fallar.

Un argumento de tipo Schwartz–Zippel dentro de un cono no alcanza: en el cono malo la diferencia es el polinomio cero. Hay que salir del cono. Separar las escalas de `x` y de `y` no borra todas las copias del ejemplo de 13 puntos, pero en el contraejemplo de §7 quinto sí hay pares de órdenes distintos que realizan el calendario.

## 7 quater. Dos libres, y tres libres hasta ocho cabezas

**Lema (dos libres).** En un calendario con exactamente dos libres hay a lo sumo una cabeza, y los dos órdenes de exponentes cumplen el Lema 8.

Prueba. Mientras solo están los dos libres, la única pareja descubierta es la de ellos dos. La cabeza que la completa cubre las tres parejas del triángulo. No queda pareja descubierta, así que no hay segunda cabeza. Sin cabeza no hay forma que anular. Con la cabeza, sean `p < q` los exponentes. El cruce cae en el eje 3 y el ápice es `(S_p − T, −S_q − T)`. La diferencia `x − y` es `S_p + S_q`. Contra cada libre, una coordenada lleva a `T` con coeficiente `−1`. El otro orden intercambia `p` y `q`. Los dos pasan el Lema 8. El control enumera el calendario y confirma que no hay otro. ∎

**Teorema E6.** Todo calendario con 3 libres y a lo sumo 6 cabezas tiene un orden de exponentes que cumple las tres hipótesis del Lema 8.

Prueba. El conjunto de esos calendarios es finito: un punto nuevo es un libre, mientras falte alguno de los tres, o la cabeza de una pareja que todavía no está junta en una terna. La recursión visita cada secuencia una vez. Son 36640 calendarios. Para cada uno, los 6 órdenes se evalúan en el modelo de formas, con coeficientes enteros, y en el primer orden con posición general formal se controlan los `τ`. Ningún calendario se queda sin orden. El guion es `control_orden.py`. No es una muestra. ∎

Con 4 cabezas o menos los 6 órdenes tienen posición general formal. El primer orden malo aparece con 5 cabezas: hay 32 calendarios con exactamente un orden malo. Con 6 cabezas el máximo sube a 3 órdenes malos (32 calendarios). El conjunto malo no es, en general, una sola cadena `e(a) < e(b) < e(c)`.

**Teorema E8.** Todo calendario con 3 libres y a lo sumo 8 cabezas tiene al menos un orden de exponentes con posición general formal: par de rayos único y diferencias no nulas.

Prueba. El mismo recorrido, con las fórmulas directas de los seis patrones de signos. Son 15199840 calendarios. El histograma de cuántos órdenes fallan es

`0: 13916304, 1: 1183712, 2: 27832, 3: 68520, 4: 3312, 5: 160, 6: 0`.

Ninguno falla en los seis. El registro de posición general es `control_censo3.log`. El control de `τ` está en `censo3` y su registro `control_censo_lema8.log`: los 15199840 calendarios tienen un orden del Lema 8, `sin_lema 0`. Ese programa reproduce el Teorema E6 y, en un calendario donde Python ve un `τ` malo con posición general, `censo3 test` también lo ve.

El calendario más ajustado que halló el censo tiene 8 cabezas y un solo orden vivo, el `(1, 2, 0)`:

`L, L, L, C(0,1), C(0,2), C(2,3), C(3,4), C(0,6), C(4,7), C(1,8), C(5,7)`.

Ese orden pasa el control de `τ`. Con `B = 5` y `T` en progresión `20^{−k}` el arreglo tiene posición general y exactamente esas ternas (`control_orden.py`). Las 31 cabezas legales que se le pueden agregar conservan ese mismo orden, y en las 31 el `τ` sigue bien. No es un teorema para 9 cabezas: es una sola familia.

Los seis órdenes se parten en tres pares. En el par del libre `f`, el exponente de `f` es la mediana de los tres. Hasta 6 cabezas, todo calendario conserva entero alguno de esos pares (`control_censo3.py` con `MAXH=6` da cero calendarios sin par). Con 8 cabezas eso ya es falso: 184 calendarios no conservan ningún par entero, y 160 de ellos dejan un solo orden. Una prueba que diga "siempre sobrevive la mediana de cierto libre" no existe, porque estos calendarios la contradicen.

Pegar seis copias del gadget mínimo sobre los mismos tres libres, una por cada orden, no es un calendario de la clase C. Cada copia gasta dos de las tres parejas de libres, y una pareja no se puede completar dos veces. Con cuatro libres, tres gadgets de aristas disjuntas dejan 13 de los 24 órdenes vivos, y uno de ellos pasa el `τ`. Una búsqueda que agrega cabezas para maximizar los órdenes malos llegó a 17 de 24 y no a 24. El censo completo de 4 libres hasta 5 cabezas es el teorema de abajo, no esa búsqueda.

**Teorema (4 libres, a lo sumo 5 cabezas).** Los 168710 calendarios cumplen el Lema 8. El guion es `control_cuatro.py`, el mismo modelo de formas que E6. No es una muestra.

## 7 quinto. La conjetura falla en nueve cabezas

El calendario

`L, L, L, C(0,1), C(2,3), C(0,2), C(4,5), C(1,6), C(2,7), C(3,8), C(7,9), C(4,10)`

tiene 3 libres y 9 cabezas. Las parejas que completa están todas descubiertas. En los primeros 11 puntos, los 6 órdenes cumplen el Lema 8. La cabeza 11, `C(4,10)`, mata los seis a la vez.

En el orden monótono `e(0) < e(1) < e(2)` esa cabeza sale con eje vertical y su `x` es `S_1 + T_7 − T_8`, la misma expresión que el `x` del punto 8. En los otros cinco órdenes la copia es otra: `Δx`, `Δy` o `Δ(x−y)` contra ese mismo punto. No queda orden de la antidiagonal.

El control es `control_orden.py`. No depende del censo en C. El censo de 9 cabezas encontró este calendario y otros del mismo largo; los tres primeros que escribió también fallan en los 6 órdenes al rechequearlos con el modelo de Python.

Con exponentes independientes, `x = B^{α}` e `y = −B^{β}`, 6 de los 36 pares `(α, β)` realizan este calendario con `B = 6` y `T` en progresión `20^{−k}`: hay posición general y las ternas son las previstas. Uno de esos pares es `α = (0,1,2)`, `β = (2,0,1)`. La antidiagonal es el caso `α = β`, y esos 6 pares tienen `α` distinto de `β`. La refutación no dice que el calendario sea irrealizable.

## 7 sexto. Los 36 pares, hasta nueve cabezas

**Teorema (3 libres, a lo sumo 9 cabezas).** Todo calendario con 3 libres y a lo sumo 9 cabezas tiene un par `(α, β)` que cumple el Lema 8′.

Prueba. Son 466456672 calendarios. El programa `censo3` recorre cada uno y los 6 órdenes de la antidiagonal. En 466456656 hay un orden antidiagonal del Lema 8, y ese par es `α = β`. En los otros 16, los 6 órdenes tienen una forma de posición general nula. Para cada uno de esos 16 se probaron los 36 pares. Ocho se salvan con 6 pares y ocho con 3. Ninguno se queda en cero. El registro es `control_censo_xy9.log`, línea `npares 3:8 6:8` y `xy_falla 0`. El conteo de calendarios coincide con un recorrido que solo cuenta. ∎

Es enumeración, no una muestra. El caso `α = β` ya estaba contrastado con Python hasta 6 cabezas y en el contraejemplo de §7 quinto: `./censo3 pares` devuelve exactamente los 6 pares que realizan ese calendario con fracciones. Los 16 calendarios, con sus pares, están en `calendarios16.txt`. El registro de esta corrida es `control_censo16.log`. Los totales coinciden con `control_censo_xy9.log`.

No hay un par fijo que sirva para todos. En el contraejemplo de §7 quinto, el orden `β(f) = α(f) + 3` (la misma permutación, con todas las potencias de `y` por encima de las de `x`) falla en las 6 permutaciones. De los 36 pares con potencias de `y` en `{3,4,5}` y potencias de `x` en `{0,1,2}`, salvan 10. Separar las escalas no da una regla única, y un real genérico dentro de un cono malo no deshace la copia.

**Teorema (4 libres, a lo sumo 7 cabezas).** Los 94688582 calendarios cumplen el Lema 8 en la antidiagonal, y por lo tanto el Lema 8′. El peor deja 16 de los 24 órdenes malos, y aun así queda un orden del lema. Hasta 5 cabezas el conteo y el resultado coinciden con `control_cuatro.py` (168710 calendarios, modelo de Python). Hasta 6 cabezas son 3522758, también con algún orden antidiagonal. Registros: `control_censo4_h6.log` y `control_censo4_h7.log`. El programa es `censo4.c`.

## 7 séptimo. Una cabeza más, y el giro de los exponentes

En los 16 calendarios de `calendarios16.txt` los pares buenos cumplen una sola regla. Si `α` es la terna de exponentes de `x`, el exponente de `y` es `β = ρ ∘ α`, con

`ρ = (2, 0, 1)`.

Eso es `β(f) = ρ(α(f))`. Hay 6 de esos pares, uno por cada `α`. Los ocho calendarios de 6 pares los tienen todos. Los ocho de 3 pares tienen uno de los dos 3-ciclos de esa acción: o bien `(0,4), (4,3), (3,0)`, o bien `(1,5), (5,2), (2,1)`, en los índices de `censo3`. No aparece ningún par bueno fuera de esa regla. Es una observación sobre estos 16, no una prueba de que el mismo `ρ` sirva en todo calendario.

`extiende16.py` relee el archivo con el modelo de Python y no discrepa de los pares que escribió el censo. Después agrega cada cabeza legal. Son 39 por calendario, 624 en total. En ninguna el número de pares buenos baja de lo que ya había: los de 6 siguen en 6 o más en cada extensión, y los de 3 siguen en 3 o más. Ninguna extensión mata los 36 pares. Por eso no se abrió el caso de los 720 conos de seis exponentes distintos: no hubo un candidato a contraejemplo del método.

## 7 octavo. Por qué aparecen los 6 pares de `ρ = (2, 0, 1)`, y su refutación en 14 puntos

**Teorema (estructura de los 36 pares para 3 libres).** En el modelo del Lema 8′ con 3 libres en `(B^{α(f)}, −B^{β(f)})` (`α, β ∈ S_3`), para **todo** calendario con al menos una cabeza, a lo sumo 12 de los 36 pares pueden cumplir el Lema 8′: los 6 pares antidiagonales (`β = α`) y los 6 pares cíclicos `β = ρ ∘ α` con `ρ = (2, 0, 1)`.

Prueba. Sea `σ = β ∘ α⁻¹ ∈ S_3`. Hay tres casos:

1. *`σ` es una trasposición* (18 pares). Existen dos libres `f ≠ g` con `α(f) = β(g)` y `β(f) = α(g)`. Entonces `x(f) − y(f) = B^{α(f)} + B^{β(f)} = B^{α(g)} + B^{β(g)} = x(g) − y(g)`: falla la posición general ya entre los tres libres, antes de poner ninguna cabeza.
2. *`σ = ρ⁻¹ = (1, 2, 0)`* (6 pares). Ordenando los tres libres `a, b, c` con `α(a) = 0, α(b) = 1, α(c) = 2`, sus ápices son `a = (1, −B)` (`x − y = 1 + B`), `b = (B, −B²)` (`x − y = B + B²`) y `c = (B², −1)` (`x − y = B² + 1`). La primera cabeza `h` del calendario une dos libres:
   - `{a, b}`: `Δx = B − 1 > 0`, `Δy = −B² + B < 0`, eje libre `3`, cruce `(1, −B²)`, luego `x_h − y_h = 1 + B² = x_c − y_c` (`Δ(x − y) = 0` contra `c`).
   - `{b, c}`: `Δx = B² − B > 0`, `Δy = B² − 1 > 0`, `Δx − Δy = 1 − B < 0`, eje libre `1`, cruce `(B², −B)`, luego `y_h = −B = y_a` (`Δy = 0` contra `a`).
   - `{a, c}`: `Δx = B² − 1 > 0`, `Δy = B − 1 > 0`, `Δx − Δy = B² − B > 0`, eje libre `2`, cruce `(B, −1)`, luego `x_h = B = x_b` (`Δx = 0` contra `b`).
   En los tres casos (llegue el tercer libre antes o después de `h`), la primera cabeza choca formalmente con el tercer libre.
3. Quedan solo `σ = id` (6 antidiagonales) y `σ = ρ = (2, 0, 1)` (6 pares). ∎

Corolario: si un calendario de 3 libres y ≥1 cabeza mata los 6 órdenes antidiagonales, todo par bueno entre los 36 cumple `β = ρ ∘ α`. Esto explica la observación de §7 séptimo. (Para `f` libres arbitrarios, la condición de PG entre los libres ya prohíbe todo 2-ciclo de `β ∘ α⁻¹`.)

**Teorema (refutación de `β = ρ ∘ α` y de los 36 pares del Lema 8′).** Existe un calendario legal de 3 libres y 11 cabezas (14 puntos) para el cual **ninguno** de los 36 pares `(α, β)` cumple el Lema 8′.

Prueba. Al extender los 16 calendarios de `calendarios16.txt` con dos cabezas legales (`29952` extensiones en total, `extiende16_dos.py`, registro `control_extiende16_dos.log`):
- Los 8 calendarios de 6 pares bajan a 3 pares en 6 extensiones cada uno y a 0 en ninguna.
- Los 8 calendarios de 3 pares tienen 4 extensiones a 0 pares cada uno (`32` calendarios de 14 puntos en total: 8 mueren por colisión de PG y 24 por `τ`).

Un testigo explícito que muere puramente por PG es `st14` (calendario `#1` más `C(0, 2)` y `C(7, 12)`):

`L, L, L, C(0,1), C(2,3), C(0,4), C(2,5), C(4,6), C(3,7), C(4,8), C(7,9), C(2,10), C(0,2), C(7,12)`.

En los 12 primeros puntos ya mueren los 6 órdenes antidiagonales y los 3 pares pares de `ρ` (colisión entre `8` y `11`). En los 3 pares impares de `ρ` (`(1,5), (2,1), (5,2)`), la cabeza `13 = C(7, 12)` choca contra el punto `5` en `x`, `y` y `x − y` respectivamente. En `(1, 5)`, las 5 ternas `{0,4,5}, {2,5,6}, {4,6,7}, {0,2,12}, {7,12,13}` dan `x_{13} = y_{12} + d_7 = (x_2 − d_0) + (x_4 − y_6) = (x_2 − y_6) + (x_4 − d_0) = d_5 + y_5 = x_5`. ∎

## 7 noveno. Identidad de Reidemeister y refutación del régimen infinitesimal decreciente sobre todo `(R^2)^3`

**Proposición (identidad de clausura de Reidemeister de 5 ternas).** Escribí `d_p = x_p − y_p`. En un arreglo en PG, una terna con roles `(E, N, SO)` impone la ecuación lineal `x_N − y_E − d_{SO} = 0`. En las 5 ternas `{2,3,4}, {2,7,8}, {3,8,9}, {7,9,10}, {4,10,11}` del calendario `#0` de §7 quinto, con los roles `(E, N, SO) = (2,3,4), (2,7,8), (8,3,9), (10,7,9), (10,11,4)` del cono antidiagonal `(0,1,2)`, la combinación lineal de las cinco ecuaciones es idénticamente

`x_{11} − x_8 = (x_{11} − y_{10} − d_4) + (y_{10} − x_7 + d_9) − (d_9 − x_3 + y_8) + (d_4 − x_3 + y_2) − (d_8 − x_7 + y_2) = 0`.

La identidad no usa `S_i = B^i` ni `T_3 ≫ T_4 ≫ ⋯`: vale para todo punto del cono abierto de realizaciones de `N_{10}` en ese tipo combinatorio. En particular, en `N_{10}` (prefijo de 11 puntos), `x(v_{4,10}) = y_{10} + d_4 = x_8` es una consecuencia algebraica de las ecuaciones de incidencia del tipo combinatorio fijado, con `c_8` sobre el semieje libre `v_{4,10} − R_{>0} e_2`. Esto refuta la estrategia propuesta en `../ar-induccion/RESULTADO.md` §3.4 (perturbar dentro del tipo combinatorio fijo no rompe la obstrucción a `(Gen)`). ∎

En `st14` sobreviven aún 18 de los 720 conos de seis exponentes distintos. Al agregar dos cabezas más se obtiene el calendario legal `st16` de 16 puntos (3 libres y 13 cabezas):

`st16 = st14 + C(3, 6) + C(0, 14)`.

**Teorema (refutación de los 720 conos y de todo el régimen `T_3 ≫ ⋯ ≫ T_{15} > 0` sobre `(R^2)^3`).**
1. Ninguno de los 720 conos de seis exponentes distintos cumple el Lema 8′ para `st16` (`extiende16_dos.py`).
2. Más fuerte: para **toda** elección real de los tres ápices libres `(c_0, c_1, c_2) ∈ (R^2)^3`, el modelo formal de `st16` en el régimen infinitesimal decreciente `T_3 ≫ T_4 ≫ ⋯ ≫ T_{15} > 0` (por ejemplo `T_h = ε^{h+1}` con `ε → 0^+`) viola la posición general: en toda cámara abierta y en todo muro de dimensión menor, dos ápices satisfacen una identidad `Δx = 0`, `Δy = 0` o `Δ(x − y) = 0` independiente de los `T`.
3. Sin embargo, `st16` **sí** es realizable en posición general con parámetros `T_h > 0` finitos (fuera del orden decreciente `T_3 ≫ ⋯ ≫ T_{15}`).

Prueba.
(1) Verificación exhaustiva sobre las 720 permutaciones en `extiende16_dos.py`.
(2) Por traslación se fija `c_0 = (0, 0)`. Si `c_0, c_1, c_2` están en PG, la diferencia `c_1 − c_0` cae en uno de los 6 sectores abiertos de signos de `(Δx, Δy, Δx − Δy)`. La simetría `S_3` del plano tropical (permutación de `(q_1, q_2, q_3)`, que conmuta con los cruces y con `v + T e_β`) lleva ese sector al cono `x_1 > 0, y_1 < 0` sin pérdida de generalidad. En las 4 variables reales `v = (x_1, y_1, x_2, y_2)`, cada paso `i = 3, …, 15` decide sus direcciones por el signo dominante de tres formas `l(v) + τ(T)`: se ramifica exhaustivamente en `l(v) > 0`, `l(v) < 0` y (cuando `τ ≠ 0`) `l(v) = 0` (si `τ = 0`, el muro `l(v) = 0` anula la forma y viola PG en el acto). Cada rama podada se certifica con un vector racional exacto de Farkas `λ ≥ 0, λ ≠ 0`, `μ` tal que `A^T λ + E^T μ = 0` (que excluye toda solución de `A v > 0, E v = 0`), y cada hoja viva exhibe un par `(a, b)` cuya diferencia no depende de `T` y pertenece al espacio de filas de `E`. El árbol exacto guardado en `certificado_st16_r6.json` y verificado sin coma flotante (`python3 certifica_st16_r6.py verify`, solo `fractions.Fraction`, registro `control_certifica_st16_r6.log`) tiene 1497 podas certificadas por Farkas, 41 hojas de colisión (31 colisiones nuevas en pasos 11, 13 y 15, más 10 muros que chocan puntos anteriores) y **0 cámaras o muros vivos**.
(3) Con `c_0 = (0, 0)`, `c_1 = (35, 39)`, `c_2 = (44, 37)` y `T_3..T_{15} = (68, 12, 83, 86, 55, 66, 47, 3, 47, 40, 24, 28, 44)`, los 16 ápices son enteros:
`(0,0), (35,39), (44,37), (103,35), (32,23), (23,106), (−63,−49), (9,78), (−57,−31), (−3,70), (5,81), (−42,−10), (37,77), (−15,53), (21,63), (65,21)`.
El control `extiende16_dos.py` (`chequea` en aritmética exacta) confirma posición general, las 13 ternas exactas y criterio de celdas sin error. ∎

## 8. (Gen) en el ejemplo del revisor

Los pasos del informe de rectas largas, §B.3, son

`L, L, L, C(1,2), C(0,3), C(1,4), L, C(2,5), C(0,2), C(1,8)`.

Con exponentes `0,1,2,…` y `T` chicos y distintos, el control da posición general y exactamente esas ternas.
(Gen) falla: algún vértice doble tiene un punto sobre el semieje libre de atrás.
La realización no necesita (Gen). La prueba por inducción de `../ar-induccion` sí lo pedía, y ese invariante sigue sin conservarse en una región abierta. Esta nota no repara esa prueba. La evita en el calendario comparable, donde el eje es siempre el `3` y las formas se comparan de una vez.

## 9. Qué queda abierto

1. **La clase C completa (Teorema I) fuera del régimen infinitesimal decreciente.** Quedó probado (§7 octavo y §7 noveno) que:
   - la regla `β = ρ ∘ α` y los 36 pares del Lema 8′ fallan en 14 puntos (`st14`);
   - los 720 conos y **todo** el régimen `T_3 ≫ T_4 ≫ ⋯ ≫ T_t > 0` sobre cualquier terna libre `(c_0, c_1, c_2) ∈ (R^2)^3` fallan en 16 puntos (`st16`);
   - la estrategia de perturbar dentro de un tipo combinatorio fijo (`../ar-induccion` §3.4) falla ya en 11 puntos por la identidad de Reidemeister de 5 ternas.
   Sin embargo, `st16` sí tiene una realización entera en PG con `T_h` finitos. La existencia general de un arreglo en PG para todo calendario de la clase C sigue **abierta**, y requiere elegir los `T_h` (o el tipo combinatorio de las ternas) fuera del régimen infinitesimal decreciente.
2. **Rectas de 4 o más puntos y Conjetura AR.** En posición general un cruce reúne a lo sumo tres rectas; las rectas de 4 o más puntos piden rayos superpuestos y el Teorema B′.
