# Rectas de tres puntos con un punto privado

Fecha: 29 de noviembre de 2026. Trabajo de una IA, sin revisión humana.
Rutas relativas a `avances-2026-11-29/puntos-privados/`.
Control: `control_pp.py`, registro `control_pp.log`.

Esta nota no cierra la Conjetura AR ni la clase C del Teorema I.
Prueba un caso que el Teorema F (bosques) y el Teorema C (redes de tres direcciones) no cubren.

## Tabla de estados

| # | Afirmación | Estado |
|---|---|---|
| PP | Teorema PP. Toda matroide simple de rango 3 cuyas rectas tienen a lo sumo 3 puntos, y en la que cada recta de 3 puntos tiene un punto propio, es `N_A` de un arreglo en posición general. | **probado** (esta nota, sin computadora) |
| PP′ | Corolario. Para todo vector de pesos, el vector `h` del dual es una O-sucesión pura. | **probado, condicional al Teorema B** de `../arreglos/RESULTADO.md` (realización en PG ⇒ certificado para todo peso). El Teorema B ya tenía revisión por IA. No lo reprobé. |
| CC | Teorema CC, en `CLASE_C.md`. Calendario comparable: una cabeza puede ser base de otra, con eje libre 3. | **probado**, sin computadora. El corolario de pesos depende del Teorema B |
| I | Teorema I (clase C completa). | **abierto.** Quedó explicado por qué solo 12 de los 36 pares sirven para 3 libres (`β = α` y `β = ρ ∘ α`), y quedó refutada la regla `β = ρ ∘ α` (en 14 puntos, `st14`), los 720 conos y todo el régimen `T_3 ≫ ⋯ ≫ T_t > 0` sobre `(R^2)^3` (en 16 puntos, `st16`, con certificado exacto de Farkas). `st16` sí se realiza en PG con `T_h` finitos (`CLASE_C.md` §7 octavo y §7 noveno) |
| Ag | Los `T` iguales pueden fallar. En el ciclo de tres ternas, `T` común rompe la posición general y crea la terna de las tres cabezas. | **probado** (cálculo directo, sección 6) |

## 1. Enunciado

Sea `N` un espacio lineal simple de rango 3. Las rectas tienen 2 o 3 puntos.
Una recta de 3 puntos es una **terna**. Un punto es **propio** de una terna si está en esa terna y en ninguna otra.

**Teorema PP.** Si cada terna tiene un punto propio, existe un arreglo de rectas tropicales en posición general con `N_A = N`.

La hipótesis pide rango 3: `N` no está contenido en una recta. Tres puntos solos en una terna tienen rango 2 y quedan fuera.

**Corolario PP.** Bajo esa hipótesis, para todo vector de pesos enteros positivos el vector `h` del dual es una O-sucesión pura.

El corolario es el Teorema B de `../arreglos/RESULTADO.md` aplicado al arreglo del Teorema PP. La realización es nueva. El paso de la realización al ideal puro no lo reescribí.

## 2. Construcción

En cada terna elegí un punto propio. Lo llamo su **cabeza**. Los demás puntos son las **bases**. Una base puede ser propia de su única terna, si no la elegí como cabeza. Una cabeza está en una sola terna.

Numeré las bases `0, …, f − 1`. Sea `S_i = 3^i`.
El ápice de la base `i` es `(S_i, −S_i)`.

Sea `h` la cabeza de la terna `{a, b, h}` con `a < b` índices de bases, y sea `T_h` un real.
El ápice de `h` es `(S_a − T_h, −S_b − T_h)`.

Direcciones, como en `../arreglos/RESULTADO.md`: `e_1 = (1, 0)`, `e_2 = (0, 1)`, `e_3 = (−1, −1)`.
El rayo `ρ_j` sale del ápice en la dirección `−e_j`.

**Lema 1.** Con `T_h > 0`, las tres rectas de `{a, b, h}` pasan por `v = (S_a, −S_b)`.
El punto `v` está en el rayo sur de `a`, en el rayo oeste de `b` y en el rayo noreste de `h`. Los tres parámetros de rayo son positivos.

Prueba. Sea `δ = S_b − S_a > 0`. La diferencia de ápices `c_b − c_a` es `(δ, −δ, 0)`.
El orden es `δ > 0 > −δ`. El punto `v = c_a − δ e_2 = (S_a, −S_a − δ) = (S_a, −S_b)` está en `ρ_2(c_a)`.
Además `c_b − δ e_1 = (S_b − δ, −S_b) = v`, así que `v` está en `ρ_1(c_b)`.
El eje libre es el `3`.
El ápice de `h` es `v + T_h e_3`, así que `v` está en `ρ_3` de `h` con parámetro `T_h > 0`. ∎

## 3. Posición general

**Lema 2.** Si cada `T_h` está en `(0, 1)` y los `T_h` son distintos dos a dos, el arreglo está en posición general.

Posición general: para cada par de ápices, los tres números `Δx`, `Δy` y `0` son distintos. Equivale a `Δx ≠ 0`, `Δy ≠ 0` y `Δx ≠ Δy`.

Prueba. Uso `|S_p − S_q| ≥ 2` si `p ≠ q`: la diferencia mínima es `3^{k+1} − 3^k = 2 · 3^k ≥ 2`.
Con `T, T' ∈ (0, 1)` vale `|T − T'| < 1`.

*Dos bases* `i < j`. `Δx = S_j − S_i > 0`, `Δy = −(S_j − S_i) < 0`. Los tres números son distintos.

*Base `i` y cabeza `h = (a, b)`, `a < b`.*
`Δx = S_a − S_i − T`, `Δy = S_i − S_b − T`.

- Si `i = a`, entonces `Δx = −T ≠ 0` y `Δy = S_a − S_b − T ≤ −2 − T < 0`.
  `Δx − Δy = S_b − S_a ≠ 0`.
- Si `i = b`, entonces `Δy = −T ≠ 0` y `Δx = S_a − S_b − T < 0`.
  `Δx − Δy = S_b − S_a ≠ 0`.
- Si `i ∉ {a, b}`, la diferencia de potencias distintas es al menos 2, así que restar `T ∈ (0, 1)` no la anula:
  `Δx = 0` pediría `S_a − S_i = T`, imposible.
  `Δy = 0` pediría `S_i − S_b = T`. Si `i < b` el lado izquierdo es negativo. Si `i > b` vale `S_b (3^{i−b} − 1) ≥ 2`. Imposible.
  `Δx − Δy = S_a + S_b − 2 S_i`. El Lema 4 dice que esto no es cero.

*Dos cabezas* `h = (a, b)` y `k = (c, d)`, con `a < b`, `c < d` y `{a, b} ≠ {c, d}`.
`Δx = S_a − S_c − T_h + T_k`, `Δy = S_d − S_b − T_h + T_k`.

- `Δx − Δy = S_a + S_b − S_c − S_d`. El Lema 3 dice que esto no es cero.
- Si `a ≠ c`, `|S_a − S_c| ≥ 2 > |T_k − T_h|`, luego `Δx ≠ 0`.
  Si `a = c`, entonces `Δx = T_k − T_h ≠ 0` porque los parámetros son distintos.
- Si `b ≠ d`, igual `Δy ≠ 0`. Si `b = d`, entonces `Δy = T_k − T_h ≠ 0`. ∎

## 4. La ecuación de un rol

Para tres ápices y un rol `(1, 2, 3)`, la ecuación del bosque (Teorema F) es
`ψ(A, B, C) = x_B − y_A − x_C + y_C`.
Vale `ψ = 0` si y solo si existen `v` y reales `τ_1, τ_2, τ_3` con
`c_A = v + τ_1 e_1`, `c_B = v + τ_2 e_2`, `c_C = v + τ_3 e_3`.
Los seis roles son las seis maneras de asignar los tres puntos a `(A, B, C)`.

Si tres rectas en posición general concurren en un punto, el Hecho 1 pone ese punto en un rayo de cada una, y el Hecho 2 usa tres direcciones distintas. Hay un rol con `τ_j > 0` y con `ψ = 0`.
Contrapositiva: si los seis `ψ` son distintos de cero, las tres rectas no concurren.

**Lema 3.** Sean `p < q` y `u < v` índices. Entonces `S_p + S_q = S_u + S_v` si y solo si `{p, q} = {u, v}`.

Prueba. El sentido fácil es claro. Para el otro, supongamos `p ≤ u`.
Si `p < u`, dividí por `S_p`: `1 + 3^{q−p} = 3^{u−p} + 3^{v−p}`.
El lado izquierdo es `1` módulo `3`. El derecho es `0` módulo `3`. Contradicción.
Luego `p = u` y `q = v`. ∎

**Lema 4.** Si `A, B, C` son índices distintos, `S_A + S_B ≠ 2 S_C`.

Prueba. Supongamos `A ≤ B` y `S_A + S_B = 2 S_C`.
Si `C > B`, entonces `2 S_C ≥ 2 · 3^{B+1} = 6 S_B > S_A + S_B`.
Si `C < B`, entonces `2 S_C ≤ 2 · 3^{B−1} < S_B ≤ S_A + S_B`.
Si `C = B`, entonces `S_A = S_B`, luego `A = B`. Contradicción. ∎

El coeficiente de `T_h` en `ψ`, para `h = (p, q)`:

- Si `h` es el primer punto, `y_h = −S_q − T_h` y el término `−y_h` aporta `+T_h`.
- Si `h` es el segundo, `x_h = S_p − T_h` aporta `−T_h`.
- Si `h` es el tercero, `−x_h + y_h = −S_p − S_q`. El parámetro `T_h` se cancela.

Una base no aporta ningún `T`.

**Lema 5.** Fijadas las bases, el único `ψ` idénticamente nulo, como función de los `T_h`, es el de una terna prevista con la cabeza en el tercer lugar.
En los otros roles y en las otras ternas, `ψ` es una función afín no constante de los `T`, o una constante distinta de cero.

Prueba. Miro cuántas cabezas tiene la terna.

*Ninguna cabeza.* Los tres puntos son bases `A, B, C`.
`ψ = S_A + S_B − 2 S_C`. El Lema 4 dice que no es cero.

*Una cabeza* `h = (p, q)` y dos bases `u, v`.
Si la cabeza está en el tercer lugar, `ψ = S_u + S_v − S_p − S_q`.
Por el Lema 3 es cero si y solo si `{u, v} = {p, q}`: la terna prevista.
Si la cabeza está en el primer o en el segundo lugar, el coeficiente de `T_h` es `±1`.
La función de `T_h` no es constante.

*Dos o tres cabezas.* El tercer lugar anula el `T` de a lo sumo una cabeza.
Otra cabeza queda en el primer o en el segundo lugar y aporta coeficiente `±1`.
La función no es constante. Una terna prevista tiene una sola cabeza, así que estos casos no son previstos. ∎

## 5. Fin de la prueba

**Teorema PP.** Con los `T_h` del Lema 2, fuera de un conjunto fino, `N_A = N`.

Prueba. El Lema 2 da la posición general.
Por el Lema 1, cada terna prevista concurre.
Sea `{p, q, r}` una terna no prevista. Si sus tres rectas concurrieran, algún rol tendría `ψ = 0`.
Por el Lema 5, ese `ψ` no es la función nula: es una constante distinta de cero, o una ecuación afín no trivial en los `T_h`.
Las constantes distintas de cero no se anulan. Cada ecuación afín no trivial corta un hiperplano.
Hay finitas ternas y finitos roles. La unión de esos hiperplanos no cubre el abierto
`{ T ∈ (0, 1)^t : los T_h son distintos }`.
Elegí los parámetros fuera de la unión. Entonces no hay terna de más.

En posición general cada par se corta una sola vez y el cruce no es un ápice (Hecho 1 de `../arreglos/PRUEBA_COORDINADOR.md`).
Por un punto pasan a lo sumo tres rectas: dos con el mismo eje tendrían ápices que difieren en un múltiplo de ese `e_j`, y eso contradice la posición general (Hecho 2 de esa prueba).
Los bloques de 3 puntos son exactamente las ternas previstas.
Los demás pares son bloques de 2 puntos. Luego `N_A = N`. ∎

El conjunto bueno es abierto y denso en ese dominio: cada condición mala es un hiperplano.

**Corolario PP.** El Teorema B de `../arreglos/RESULTADO.md` dice que, en posición general, `Γ_A` certifica `(N_A, a)` para todo vector de pesos `a`.
Con el Teorema PP, el vector `h` del dual es una O-sucesión pura. ∎

## 6. El parámetro común

En el ciclo `{0,1,x}`, `{1,2,y}`, `{0,2,z}`, con el mismo `T` en las tres cabezas:
`Δx` entre `x = (0, 1)` y `z = (0, 2)` es `T − T = 0`.
No hay posición general. Además las tres cabezas concurren: es el rol que el Lema 5 no anula de forma idéntica, evaluado sobre la diagonal `T_x = T_y = T_z`.
Los parámetros distintos son necesarios para el enunciado tal como está escrito. No hacen falta cotas más chicas: `(0, 1)` alcanza.

## 7. Dónde está lo nuevo

Comparé con tres familias ya probadas.

| Familia | ¿Cubre PP? | Testigo fuera de la familia vieja |
|---|---|---|
| Teorema F, bosques de ternas | No. Un bosque puede tener una terna sin punto propio: la terna central de tres ternas pendientes. | El ciclo de Berge `{a,b,x}`, `{b,c,y}`, `{c,a,z}`. El grafo de incidencia tiene un ciclo. |
| Teorema C, redes `N(X,Y,G)` | No. Toda terna de una red es tricolor, y una restricción hereda el coloreo. | El sistema completo sobre 4 bases: una terna por cada par, con cabeza propia. Son 10 puntos y 6 ternas. Las 4 bases están en ternas de a pares. Tres colores no alcanzan. |
| Corolario B1 del 28 de noviembre: cada punto en a lo sumo dos ternas | No. | El mismo sistema completo: cada base está en 3 ternas. |

El ciclo de longitud 3 sí entra en una red: `T1 = {A_0,B_0,C_0}`, `T2 = {A_0,B_1,C_1}`, `T3 = {A_{−1},B_0,C_1}`.
El sistema completo sobre 4 bases no entra en ninguna red.
Para `n ≥ 4` bases, el sistema completo tiene `n + C(n, 2)` puntos. Cada base está en `n − 1 ≥ 3` ternas.
No es un bosque, no es una red y no cumple B1. El Teorema PP le da todos los pesos.

Los bosques y las redes siguen haciendo falta: PP no los contiene.
Una estrella de `k` ternas por un punto es un bosque y también es de puntos privados (las hojas).
Las dos clases se cortan y ninguna contiene a la otra.

## 8. Qué queda abierto

1. **La clase C completa.** El calendario comparable quedó probado en `CLASE_C.md` (Teorema CC).
   El eje distinto de 3 copia una coordenada solo dentro de un cono de exponentes (Lemas 6 a 8). En el sistema de 13 puntos los cuatro órdenes malos son `e(0) < e(1) < e(2)` y los otros veinte realizan el sistema.
2. Quedó explicado por qué en los 16 de `calendarios16.txt` solo aparecía `β = ρ ∘ α` con `ρ = (2,0,1)` (18 trasposiciones fallan PG en los libres y 6 pares de `ρ⁻¹` chocan en la primera cabeza), y esa regla fue **refutada** junto con los 36 pares en 14 puntos (`st14`, 32 contraejemplos al extender por dos cabezas). Más fuerte: `st16` (16 puntos) mata los 720 conos y **toda** terna libre `(c_0, c_1, c_2) ∈ (R^2)^3` en el régimen `T_3 ≫ ⋯ ≫ T_{15} > 0` (certificado exacto de Farkas, `CLASE_C.md` §7 noveno), pero `st16` **sí** se realiza en PG con `T_h` finitos.
3. El Teorema I (clase C completa) requiere salir del régimen `T_3 ≫ ⋯ ≫ T_t > 0`. Las rectas de 4 o más puntos y la Conjetura AR siguen abiertas.

## 9. Control

El control no entra en la prueba. Comprueba que la construcción, con `T_h = 1/(k+2)` distintos, cumple lo que los lemas dicen, y que el ideal del arreglo tiene el vector `h` del dual en unos pesos chicos.

`control_pp.py`:

- Ciclo de 3 ternas, sistema completo de 4 y de 5 bases, una estrella y 177 grafos de un lote de 200 (167 de rango 3).
- En todos: posición general, ternas igual a las previstas, y el criterio de celdas sin fallas.
- En los de rango 3 con a lo sumo 8 puntos, pesos todos 1 y un peso 2: la función de Hilbert de `Γ_A` coincide con el `h` del dual, por el numerador y por la actividad externa.
- El ciclo con `T` común: sin posición general y con la terna extra `{3,4,5}`.
- Lemas 3 y 4: 500 muestras de índices, 0 fallas.

Resultado guardado en `control_pp.log`: 0 fallas.
