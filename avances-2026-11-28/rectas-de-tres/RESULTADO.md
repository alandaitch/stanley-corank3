# Rectas de tres puntos: pilas reales con la regla R1

Fecha: 28 de noviembre de 2026.
Las rutas son relativas a la carpeta base. `AQUI` abrevia `avances-2026-11-28/rectas-de-tres`.
`EST` abrevia `avances-2026-11-28/estrategia`. Los registros están en `AQUI/registros/`.

## 0. Resumen

El Teorema T3 queda sin demostración. No apareció ningún contraejemplo.
La tabla separa lo probado, la evidencia y lo falso.

| Enunciado | Estado |
|---|---|
| T3: rectas ≤ 3, pesos arbitrarios, regla R1 | Evidencia. 0 fallas en 32.000 instancias y 410.000 evaluaciones dirigidas. |
| T3a: lo mismo con primer centro determinado (regla Pa) | Evidencia. 0 fallas en 33.000 instancias, hasta 27 puntos. |
| Lema Z: zonas prohibidas (hecho H1) | Probado. |
| Hecho H2 | Probado. |
| Teorema B: puntas pesadas | Probado. Verificado en 35.135 casos. |
| Corolario B1: cada punto en dos rectas de tres puntos como máximo | Probado. |
| Corolario B2: pesos de tipo Padovan | Probado. |
| Lema T: transición aislada (hecho H3) | Probado. Verificado en 28.344 transiciones. |
| Lema G: pesos genéricos (hecho H0) | Probado. Usa el Lema 1 de `EST/PROPUESTA.md`. |
| Hecho H5: condición con pesos casi iguales | Probado. |
| Hecho H5: receta "inferior creciente, superior decreciente" | Falso en general. Cierto si todos los bloques son pares. |
| Un tipo de pila común a todo el cono de pesos | Falso. Dos testigos en Fano. |
| Bloque del centro siguiente siempre primero, con primer centro fijo | Falso como invariante. |
| Primer centro de rango fijo | Falso en Fano para cada rango. |
| R1 con rectas de 4 puntos | Falso. Contraejemplo de 10 puntos y masa 145. |

El caso abierto exacto de T3: pisos con tres o más bloques pesados.
Ese caso incluye todos los pesos casi iguales.

## 1. Marco y notación

- `N`: matroide de rango 3 sin lazos. Sus puntos tienen pesos `a_p ≥ 1`.
- Pila real: orden de borrado `p_1, …, p_k`. `Q_1` es el conjunto de puntos. `Q_(s+1) = Q_s − p_s`.
- `Q_s` tiene rango 3 para `s ≤ k`. `Q_(k+1)` es colineal.
- Piso `s`: centro `p_s`. Sus bloques son los conjuntos `ℓ ∩ Q_(s+1)` no vacíos, con `ℓ` recta por `p_s`.
- Los bloques del piso `s` parten `Q_(s+1)`. Todo piso tiene al menos dos bloques.
- `a(S)`: masa del conjunto `S`. `W_s = a(Q_(s+1))`.
- Un orden del piso `s` es una lista `B_1, …, B_d` de sus bloques.
- Cortes del piso: `u_j = a(B_1) + … + a(B_j)` para `1 ≤ j ≤ d−1`. Además `u_0 = 0` y `u_d = W_s`.
- Prefijo del piso: una unión `B_1 ∪ … ∪ B_j` con `1 ≤ j ≤ d−1`.
- Transición `s`: el piso inferior es `s` y el piso superior es `s+1`.
- En la transición `s`: `q = p_(s+1)` y `τ = a_q`. El piso superior tiene total `W' = W_s − τ`.
- Anidamiento: cada corte superior `l'` tiene un corte inferior `l` con `l' ≤ l ≤ l' + τ`.
- R1: `p_1` es libre. Para `s ≥ 2`, `p_s` es un punto de peso máximo de `Q_s`.

Con R1, en toda transición `q` es un punto de peso máximo de `Q_(s+1)`.
El peso de `p_1` no interviene en ningún anidamiento.
Una pila real anidada da un ideal puro con función de Hilbert `h(M)`. Ver el Teorema 1 del `RESULTADO.md` de la carpeta base.

## 2. Zonas prohibidas

**Lema Z.** Fijá una transición y un orden del piso inferior. Sea `l'` un entero con `1 ≤ l' ≤ W' − 1`.
Existe un corte inferior en `[l', l' + τ]` si y solo si ningún `j` cumple `u_(j−1) < l' < u_j − τ`.

*Prueba.* Suponé que ningún `j` cumple la condición. Sea `j` el menor índice con `u_j ≥ l'`.
Existe porque `u_d = W_s > l'`. Vale `u_(j−1) < l'`. Entonces `u_j ≤ l' + τ`.
Además `l' + τ ≤ W_s − 1`. Entonces `j ≤ d−1` y `u_j` es un corte.
Recíproco: si `u_(j−1) < l' < u_j − τ`, los cortes son crecientes. Ninguno cae en `[l', l' + τ]`. ∎

La zona del bloque `B_j` es el conjunto de enteros `l'` con `u_(j−1) < l' < u_j − τ`.
El piso superior está anidado exactamente cuando ningún corte superior cae en una zona.

**Definición.** Un bloque del piso `s` es *pesado* si su masa es al menos `τ + 2`. Si no, es *liviano*.
Un bloque tiene zona no vacía si y solo si es pesado.
El último piso no tiene centro siguiente. Sus bloques no se clasifican.

**Hecho H2.** Suponé R1 y rectas de 3 puntos como máximo. Sea `B` un bloque pesado del piso `s`.
Entonces `B` tiene dos puntos y `a(B) − τ ≤ a_z` para todo `z` de `B` distinto de `q`.

*Prueba.* Un bloque tiene uno o dos puntos. Un punto pesa `τ` como máximo. Entonces `B = {x, y}`.
Si `q` no está en `B`: `a_x + a_y − τ ≤ a_x` porque `a_y ≤ τ`. Lo mismo vale para `y`.
Si `B = {q, x}`: `a(B) − τ = a_x`. ∎

**Corolario Z1.** Suponé que ningún piso tiene bloques pesados. Entonces todo orden de bloques anida.
Esto cubre los pesos unitarios con rectas de 3 puntos como máximo.

Estos dos enunciados confirman H1 y H2 de la consigna.

## 3. Teorema B: puntas pesadas

**Hipótesis (H).** El orden de borrado cumple R1. Para cada piso `s < k`:

1. el piso `s` tiene a lo sumo dos bloques pesados;
2. cada bloque pesado `B` cumple `a(B) − τ ≤ a_z` para todo `z` de `B` distinto de `q`.

Con rectas de 3 puntos como máximo, la condición 2 vale siempre (hecho H2).

**Teorema B.** Fijá un orden de borrado R1 que cumple (H). Entonces ese orden admite órdenes de bloques anidados.
La construcción pone los bloques pesados de cada piso en las puntas: primero o último.
El teorema vale para cualquier espacio lineal y cualquier primer centro, siempre que el orden cumpla (H).

*Corrección de la revisión.* El enunciado pide (H) para el orden R1 elegido. (H) depende del desempate de R1.

*Prueba.* El invariante `I_s` dice: en el piso `s`, todo bloque pesado es el primero o el último.
El piso 1 cumple `I_1`: poné sus bloques pesados en las puntas.

Suponé `I_s`, con orden `B_1, …, B_d`. Sea `f_1 = max(a(B_1) − τ, 0)` y `f_2 = max(a(B_d) − τ, 0)`.
Los bloques del medio son livianos. Sus zonas son vacías.
La zona de `B_1` es `0 < l' < f_1`. La zona de `B_d` es `W' − f_2 < l' < W'`.
Sean `C_1, …, C_e` los bloques superiores en algún orden. Su menor corte es `a(C_1)`. Su mayor corte es `W' − a(C_e)`.
Por el Lema Z, el piso superior está anidado si y solo si

```
a(C_1) ≥ f_1   y   a(C_e) ≥ f_2.        (1)
```

Tres hechos. Llamá `P` a un bloque pesado del piso `s` y `f_P = a(P) − τ`.

- (F1) Todo bloque superior que toca a `P` tiene masa al menos `f_P`. Razón: la condición 2 de (H).
- (F2) `P − q` no es vacío. Suponé `q` fuera de `P`. Entonces `P` tiene dos puntos o más, en bloques superiores distintos.
  Razón: `a(P) ≥ τ + 2 > a_q`. Si `P` es un punto distinto de `q`, su masa es `τ` como máximo.
  `P` está en una recta `ℓ` por `p_s` que no contiene a `q`.
  Dos puntos de `P` en un mismo bloque superior están en una recta por `q`. Esa recta sería `ℓ`.
  *Corrección de la revisión.* Caso `q ∈ P`: vale `a(P) ≥ τ + 2 > τ = a_q`. Entonces `P ≠ {q}` y `P − q` no es vacío.
- (F3) Si `s+1 < k`, todo bloque pesado `H` del piso `s+1` cumple `a(H) > f_P`.
  Razón: sea `τ'` el peso máximo de `Q_(s+2)`. Por (H) y (F2), `f_P ≤ a_z ≤ τ'` para algún `z`. Y `a(H) ≥ τ' + 2`.

Hay que elegir dos bloques superiores distintos `E_1` y `E_2` con `a(E_i) ≥ f_i`.
Además los bloques pesados del piso `s+1` deben ser `E_1` o `E_2`.
Si `s+1 = k`, no hay bloques pesados que ubicar.
Una exigencia `f_i ≤ 1` vale para cualquier bloque. Llamá *activa* a la punta `i` si `f_i ≥ 2`.
Si la punta `i` es activa, el bloque `P_i` de esa punta es pesado.
A lo sumo uno de `P_1`, `P_2` contiene a `q`.

- Dos bloques pesados superiores. Son `E_1` y `E_2`. (F3) da (1).
- Un bloque pesado superior `H`. Por (F3) sirve en cualquier punta. Falta otro bloque `E` para una punta.
  Si alguna punta no es activa, `E` es cualquier otro bloque. `E` va en esa punta.
  Si las dos son activas, tomá `i` con `q` fuera de `P_i`. Por (F2), `P_i` toca dos bloques superiores distintos.
  Uno de ellos no es `H`. Ese es `E`. Va en la punta `i` por (F1). `H` va en la otra.
- Ningún bloque pesado superior. Si ninguna punta es activa, sirve cualquier orden.
  Si solo la punta `i` es activa, `E_i` es un bloque que toca a `P_i − q`. Vale por (F1).
  Si las dos son activas, tomá `i` con `q` fuera de `P_i`. Sea `j` la otra punta.
  `E_j` es un bloque que toca a `P_j − q`. `P_i` toca dos bloques distintos. Uno no es `E_j`. Ese es `E_i`.

El orden `E_1`, los demás bloques, `E_2` cumple (1) y cumple `I_(s+1)`. ∎

**Corolario B1.** Suponé rectas de 3 puntos como máximo. Suponé que cada punto está en dos rectas de 3 puntos como máximo.
Entonces `N` admite una pila real anidada con R1. Vale para todo vector de pesos y todo primer centro.

*Prueba.* Cada piso tiene a lo sumo dos bloques de dos puntos. Los bloques de un punto son livianos. ∎

**Corolario B2.** Suponé rectas de 3 puntos como máximo. Sea `p_1` un punto.
Sean `b_1 ≥ b_2 ≥ … ≥ b_(m−1)` los pesos de los demás puntos. Suponé

```
b_(i+2) + b_(i+3) ≤ b_i + 1     para 1 ≤ i ≤ m − 4.
```

Entonces `N` admite una pila real anidada con R1 y primer centro `p_1`.

*Prueba.* R1 borra los puntos en orden de peso no creciente. El piso `s` tiene `τ = b_s`.
Los pesos de `Q_(s+1)` son `b_s, b_(s+1), …`. Elegí un punto de peso `b_s` y otro de peso `b_(s+1)`.
Un bloque de dos puntos que evita esos dos puntos tiene masa `b_(s+2) + b_(s+3)` como máximo.
Esa masa es `τ + 1` como máximo. El bloque es liviano. Quedan dos bloques como máximo. ∎

La sucesión de Padovan cumple la condición. Su razón de crecimiento es 1,3247.
El Teorema 3 del `RESULTADO.md` de la carpeta base pide `a_i ≥ a_(i+2) + … + a_m`. Su razón mínima es 1,618.
El Corolario B2 baja ese umbral para rectas de 3 puntos. Los pesos unitarios también cumplen la condición.

*Corrección de la revisión: hipótesis ajustadas.*
- B1 es ajustado. En Fano cada punto está en tres rectas de 3 puntos.
  Con pesos `(202,219,245,239,237,247,225)` sobre `nucleo.fano()`, los primeros centros 1 y 4 no tienen pila R1.
  Falla "todo primer centro".
- B2 es ajustado en la constante. Con `b_(i+2) + b_(i+3) ≤ b_i + 2` falla la conclusión.
  Testigo: Fano con rectas `013, 124, 235, 346, 450, 561, 602`, pesos `(3,2,3,4,4,3,5)` y primer centro 5.
  Los demás pesos son `5,4,4,3,3,2`. La condición con `+1` falla solo en `i = 1`: `4 + 3 = 7 > 6`.
  Ninguno de los cuatro órdenes R1 tiene órdenes anidados. Otro primer centro sí tiene pila.
- Programas: `revision/continuacion/rectas-de-tres/cotas.py` y `cotas_b2.py`.

**Verificación.** `AQUI/exp_puntas.py` y `AQUI/exp_puntas_gen.py` construyen la pila sin búsqueda (`AQUI/puntas.py`).

| Familia | Casos | Anidadas | Ideal verificado contra `h` |
|---|---:|---:|---:|
| B1: espacios al azar de 6 a 18 puntos, nueve modos de pesos, todo primer centro | 17.829 | 17.829 | 300 |
| B2: Fano, AG(2,3), STS(13), STS(15) y espacios al azar, pesos con la condición | 7.844 | 7.844 | 300 |
| Teorema B con rectas de 4 y 5 puntos: catálogo de 7 a 10 puntos, casos que cumplen (H) | 9.462 | 9.462 | 300 |

Cada verificación comprueba cierre, pureza y conteo por grado.

**Cobertura.** `AQUI/exp_cobertura.py` mide cuándo algún primer centro cumple (H).
Con pesos dispares la fracción es alta: 94 % a 100 % en los modos `geo`, `pot` y `pocos`.
Con pesos uniformes baja al crecer el espacio: 97 % en Fano y 13 % en STS(15) (modo `ancho`).
Con pesos casi iguales la fracción es 0 %. Ver `registros/cobertura_1.json`.

**Condición más débil.** La prueba usa solo (H). No usa la longitud de las rectas.
La condición 2 de (H) falla con pesos unitarios en bloques de 3 puntos.
La condición 1 no se puede quitar con este invariante: un tercer bloque pesado queda en el medio.
Su zona exige un bloque superior que la cubra. El invariante `I` no controla esa posición.

## 4. Lema T: una transición aislada

**Lema T (hecho H3).** Suponé rectas de 3 puntos como máximo. Fijá una transición donde `q` tiene peso máximo en `Q_(s+1)`.
Existen órdenes de los dos pisos con el piso superior anidado en el inferior.

*Prueba.* Sea `Q'' = Q_(s+2)`. Sea `G` el bloque inferior de `q`. Es `{q}` o `{q, x_0}`.

Regla de cubrimiento. Sea `S` un prefijo superior y `T` un prefijo inferior con `q` en `T`. Sea `R = T − q`.
El corte de `S` queda cubierto por el corte de `T` en dos casos:

- (i) `R ⊆ S` y `S − R` tiene un punto como máximo;
- (ii) `S = (R − y) ∪ {z}` con `a_z ≥ a_y`.

Razón: en los dos casos `a(R) ≤ a(S) ≤ a(R) + τ`, porque todo peso es `τ` como máximo. Y `a(T) = a(R) + τ`.

Sea `M` el conjunto de bloques inferiores de dos puntos sin `q`. Sea `M'` el conjunto de bloques superiores de dos puntos.
`M` y `M'` son emparejamientos de `Q''`. No comparten pares: un par común pondría 4 puntos en una recta.
El grafo `(Q'', M ∪ M')` tiene grado 2 como máximo. Sus componentes son caminos y ciclos pares alternantes.
`x_0` es un vértice aislado: su recta por `q` contiene a `p_s`, ya borrado.

Orden de puntos. Primero `x_0`, si existe. Después las componentes, una tras otra.
En un camino, sus vértices en el orden del camino. Cualquier sentido sirve.
En un ciclo, el orden es `y_1, …, y_(2c)`. Pedí `{y_1, y_2}` en `M` y `y_1` de peso mínimo.

Orden inferior: `G` primero. Después los bloques según su primer punto.
Orden superior: los bloques según su primer punto. Excepción: en cada ciclo, `{y_(2c), y_1}` va después de `{y_(2c−2), y_(2c−1)}`.

Sea `S` un prefijo superior. Sea `K` la componente de su último bloque.
Sea `R_0` la unión de `x_0` y de las componentes anteriores a `K`. `R_0 ∪ {q}` es unión de `G` y de bloques inferiores.

- `K = {x_0}`: `S = {x_0}`. Tomá `T = G`. Vale (i).
- `K` es un camino `y_1, …, y_n`: `S = R_0 ∪ {y_1, …, y_i}`. Sea `j` el mayor índice `≤ i` tal que `{y_1, …, y_j}` es unión de bloques inferiores.
  Vale `j = i` o `j = i − 1`. Tomá `T = {q} ∪ R_0 ∪ {y_1, …, y_j}`. Vale (i).
- `K` es un ciclo y `S = R_0 ∪ {y_2, …, y_(2i+1)}` con `1 ≤ i ≤ c−1`. Tomá `T = {q} ∪ R_0 ∪ {y_1, …, y_(2i)}`.
  Entonces `S = (R − y_1) ∪ {y_(2i+1)}` y `a(y_(2i+1)) ≥ a(y_1)`. Vale (ii).
- `K` es un ciclo y `S = R_0 ∪ K`. Tomá `T = {q} ∪ S`. Vale (i).

En los casos (i), `T − q ⊆ S` y `S ≠ Q''`. En el caso (ii), `y_(2i+1)` no está en `T`.
Entonces `T` no es todo el piso. `T` contiene a `G`. `T` es un prefijo. ∎

El lema deja libres el orden de las componentes y el sentido de cada camino.
No resuelve T3: el orden del piso `s+1` sirve a dos transiciones con grafos distintos (hecho H4).
`AQUI/transicion.py` aplicó la construcción a 28.344 transiciones. Todas quedaron anidadas.

**Hecho H5 (pesos casi iguales).** Sea `a_x = w + ε_x`. Suponé `w` mayor que la suma de los `|ε_x|`.
Sea `S` un prefijo superior y `T` un prefijo inferior. El corte de `T` cubre el corte de `S` en dos casos:
`|T| = |S|` y `ε(S) ≤ ε(T)`; o `|T| = |S| + 1` y `ε(T) ≤ ε(S) + ε_q`. Ningún otro tamaño de `T` sirve.

*Prueba.* `a(S) = |S| w + ε(S)` y `a(T) = |T| w + ε(T)`. La condición es `a(S) ≤ a(T) ≤ a(S) + w + ε_q`.
Como `w` domina los desvíos, `|T|` vale `|S|` o `|S| + 1`. Cada caso da la desigualdad indicada. ∎

La receta de la consigna dice: bloque de `q` primero, piso inferior creciente y piso superior decreciente.
Esa receta es falsa en general. `AQUI/control_H5.py` la probó en 18.934 transiciones aisladas con pesos casi iguales.
Falló en 45 % a 52 % de ellas. Probé cuatro lecturas de "creciente": masa, punto más pesado, punto más liviano y masa media.
Causa: los bloques de un punto y de dos puntos se mezclan. Los prefijos de igual tamaño no se alinean.

**Caso cierto.** Suponé pesos casi iguales y `G = {q, x_0}`. Suponé que los demás bloques inferiores son pares.
Suponé que los bloques superiores distintos de `{x_0}` son pares.
Orden inferior: `G` y después los pares por masa creciente. Orden superior: `{x_0}` y después los pares por masa decreciente.
Entonces el piso superior está anidado.

*Prueba.* Sean `B_1, …, B_c` los pares inferiores y `C_1, …, C_c` los superiores, en esos órdenes.
Las dos listas de masas tienen el mismo largo y la misma suma.
En la lista decreciente, los `i` primeros términos suman al menos `i/c` del total.
En la lista creciente, los `i` primeros términos suman a lo sumo `i/c` del total.
Entonces `ε(C_1 ∪ … ∪ C_i) ≥ ε(B_1 ∪ … ∪ B_i)` para `0 ≤ i ≤ c−1`.
Con `S = {x_0} ∪ C_1 ∪ … ∪ C_i` y `T = G ∪ B_1 ∪ … ∪ B_i` vale `|T| = |S| + 1` y `ε(T) ≤ ε(S) + ε_q`. ∎

## 5. Lema G: pesos genéricos

Notación de `EST/PROPUESTA.md`, sección 1: PVE, espesores `τ_s`, composiciones `π_s`, identidad (N).

**Hipótesis (U).** Dos multiconjuntos de puntos con la misma masa `≤ n` son iguales.
Ejemplo: `a_p = C + B^p` para `p = 0, …, m−1`, con `B ≥ m + 2` y `C > B^m`.

*Corrección de la revisión: hipótesis que usa la prueba.* Fijá `L` y el orden `p_1, …, p_k`. Sea `Q_(s+1) = P − {p_1, …, p_s}`.

- (U1) Dos subconjuntos distintos de puntos tienen masas distintas.
- (U2) Para cada `s`, `Q_(s+1)` es el único multiconjunto de puntos con masa `W_s`.

(U) implica (U1) y (U2) para toda recta y todo orden. El Paso 2 usa (U2). Los Pasos 3 y 4 usan solo (U1).
La prueba no funciona con (U1) sola: el Paso 1 arma multiconjuntos que pueden repetir puntos.

**Lema G (hecho H0).** Sea `L` una recta de `N`. Sea `p_1, …, p_k` un orden de los puntos fuera de `L`.
Suponé (U1) y (U2) para `L` y ese orden. *Corrección de la revisión: antes decía "Suponé (U)".*
Sea una PVE con `τ_s = a(p_s)`, `W_k = a(L)` y función de Hilbert `h(M)`.
Entonces, para todo `s`, las partes de `π_s` son las masas de los bloques reales.
La PVE es una pila real anidada con resto `L`.

**Consecuencia.** Suponé (U). Entonces `V_L` equivale a `A_L` para cada recta `L` y cada orden.

*Prueba.* Paso 0. El Lema 1 da (N) para `3 ≤ μ ≤ n`. Su prueba da más.
Los dos polinomios tienen grado `n − 3` como máximo y coinciden. Entonces los numeradores coinciden.
El coeficiente de `y^(n−μ)` da (N) para todo `μ ≥ 1`. `AQUI/control_N.py` lo comprobó en 1.500 pilas reales.

Cada parte `w` del piso `s` es una flecha de `w` a `w + τ_s`. Sea `sal(μ)` el número de partes iguales a `μ`.
Sea `ent(μ)` el número de partes `(s, w)` con `w + τ_s = μ`. La identidad (N) dice

```
ent(μ) − sal(μ) = λ_μ − [μ = a(L)] − Σ_{a_p = μ} (d_p − 1) + Σ_{τ_s = μ} (|π_s| − 1).      (2)
```

Paso 1: toda parte es la masa de un multiconjunto de puntos. Inducción sobre el valor `μ` de la parte.
Si `ent(μ) > 0`, `μ = w + τ_s` con `w` una parte menor. Vale la inducción.
Si `ent(μ) = 0`, el lado derecho de (2) es negativo. `L` es una recta: `λ_(a(L)) ≥ 1`.
Entonces algún punto tiene peso `μ`.

Paso 2: las partes de `π_s` forman una partición de `Q_(s+1)`.
Las partes suman `W_s = a(Q_(s+1))`. Por (U2), la unión de sus multiconjuntos es `Q_(s+1)`, cada punto una vez.
*Corrección de la revisión: antes decía "Por (U)".*
Llamá `𝒫_s` a esa partición. Llamá `ℛ_s` a la partición real: los bloques del piso `s`.

Paso 3: lectura de (2) en conjuntos. Sea `A` un conjunto con dos puntos o más.
`sal(A)` cuenta los pisos `s` con `A` en `𝒫_s`.
Sea `p_s` el primer punto borrado de `A`. `ent(A)` vale 1 si `A − p_s` está en `𝒫_s`. Si no, vale 0.
*Corrección de la revisión.* Caso `A ⊆ L`: ningún punto de `A` se borra. Definí `ent(A) = 0`.
Ninguna parte `(s, w)` cumple `w + τ_s = a(A)`: eso pondría `p_s` en `A`. La lectura de (2) sigue valiendo.
Tomá `μ = a(A)` en (2). Por (U1), el lado derecho vale 1 si `A` es una recta distinta de `L`. Si no, vale 0.
*Corrección de la revisión: antes decía "Por (U)". Los conjuntos que se comparan aquí no repiten puntos.*

Paso 4: `ℛ_s ⊆ 𝒫_s`, por inducción sobre `s`. Sea `B` un bloque real del piso `s`, sobre la recta `ℓ`. Sea `A = B ∪ {p_s}`.
`A = ℓ ∩ Q_s` y `p_s` es su primer punto borrado.
Caso `A = ℓ`: `ℓ ≠ L` porque contiene a `p_s`. Por (2), `ent(ℓ) = sal(ℓ) + 1 ≥ 1`. Entonces `B` está en `𝒫_s`.
Caso `A ≠ ℓ`: `A` no es una recta. Sea `p_t` el último punto de `ℓ` borrado antes que `p_s`.
Entonces `A = ℓ ∩ Q_(t+1)` es un bloque real del piso `t`. Por inducción `A` está en `𝒫_t`. Entonces `sal(A) ≥ 1`.
Por (2), `ent(A) = sal(A) ≥ 1`. Entonces `B` está en `𝒫_s`.

Dos particiones de `Q_(s+1)` con `ℛ_s ⊆ 𝒫_s` son iguales.
Las ventanas de la PVE son el anidamiento de la pila real. `Q_s` contiene a `L` y a `p_s`: tiene rango 3. ∎

La prueba confirma el argumento de la consigna. El punto que faltaba es el Paso 2.

## 6. Evidencia para T3

Buscador completo: `AQUI/nucleo.py`, función `buscar_r1`. Reusa `EST/pilas.py` con centro `desc1` y órdenes libres.
Prueba todos los primeros centros, todos los desempates y todos los órdenes de partes.
Un segundo buscador es `heavyfirst.py` de la carpeta base. Coincidió en 3.943 comparaciones (`AQUI/cruce.py`). De ellas, 319 son negativas.

**Experimento 1 (`AQUI/exp_r1.py`).** Rectas de 3 puntos como máximo. Diez modos de pesos: unitarios, casi iguales, dispares y mixtos.
Los espacios tienen hasta 20 puntos.

| Familia | Instancias | Sin pila R1 | Límite |
|---|---:|---:|---:|
| Catálogos de 5 a 10 puntos | 8.000 | 0 | 0 |
| Fano, AG(2,3), STS(13), STS(15), STS(19) | 8.000 | 0 | 0 |
| Restricciones al azar de esos sistemas | 8.000 | 0 | 0 |
| Espacios al azar de 8 a 20 puntos | 8.000 | 0 | 0 |

Los ideales de 3.200 de esas pilas se verificaron contra `h`. Todos dieron bien.

**Experimento 6 (`AQUI/exp_colinas.py`).** Ascenso de colinas sobre los pesos.
La holgura cuenta los primeros centros que completan una pila R1. Holgura 0 es un contraejemplo.
Más de 410.000 evaluaciones en cuatro familias. Cada evaluación prueba todos los primeros centros.
La holgura nunca bajó de 5.
El mínimo 5 aparece solo en Fano, que tiene 7 puntos.
Dos corridas quedaron parciales: 281 de 300 arranques y 86 de 300.

**Experimento 9 (`AQUI/exp_pa.py`): regla Pa.** Sean `h_1` y `h_2` los dos puntos más pesados.
Si la recta `h_1 h_2` tiene un tercer punto, ese punto es el primer centro.
Si no lo tiene, el primer centro es `h_1` (variante A) o `h_2` (variante B). Después vale R1.
Pa fija el orden de borrado salvo empates. Resultado: 0 fallas.

| Familia | Con tercer punto | Variante A | Variante B | Fallas |
|---|---:|---:|---:|---:|
| Catálogos | 4.203 | 3.797 | 3.797 | 0 |
| Sistemas de Steiner | 8.000 | 0 | 0 | 0 |
| Restricciones | 5.103 | 2.897 | 2.897 | 0 |
| Espacios al azar | 4.462 | 3.538 | 3.538 | 0 |

**Experimento 12 (`AQUI/exp_grandes.py`, `AQUI/exp_grandes2.py`): sistemas grandes.** Regla Pa con nueve modos de pesos.

| Sistema | Instancias | Pila con Pa | Fallas | Sin decidir |
|---|---:|---:|---:|---:|
| STS(21) cíclico | 400 | 400 | 0 | 0 |
| STS(25) cíclico | 300 | 300 | 0 | 0 |
| STS(27) = AG(3,3) | 300 | 300 | 0 | 0 |

El buscador completo tardó en dos casos. Uno es de STS(27) y está en la tabla.
El otro es de STS(25), en una corrida previa que se detuvo ahí.
La búsqueda aleatoria con reinicios (`AQUI/azar_dfs.py`) halló la pila en los dos casos.
Verifiqué contra `h` un ideal de cada sistema, con pesos de 1 a 5. Los tres dieron bien.

**Conjetura T3a.** Si toda recta tiene 3 puntos como máximo, Pa admite una pila real anidada.

Por qué Pa ayuda: el primer piso tiene el bloque `{h_1, h_2}`. Es el bloque más pesado posible.
En el piso 2, `h_2` queda solo y es el centro siguiente.

## 7. Obstáculos medidos

Cada punto descarta una forma de demostración. Los detalles están en `AQUI/INTENTOS.md`.

1. **No hay tipo común en el cono.** Geometría: Fano con rectas 012, 035, 046, 134, 156, 236, 245.
   Orden de borrado: 0, 1, 2, 3, 4.
   Un tipo es un orden de bloques por piso. Hay 864 tipos.
   Con pesos `(a_1, …, a_6) = (7,5,1,1,1,1)` y `(3,3,3,3,2,2)` ningún tipo anida en los dos (`AQUI/testigos_cono.py`).
   Los dos vectores están en el cono `a_1 ≥ … ≥ a_6`. El peso `a_0` no interviene.
   Ejemplo de la causa: fijá el piso 1 en el orden `{1,2}`, `{3,5}`, `{4,6}`.
   Con el segundo vector el piso 2 debe empezar con `{3,4}`. Con el primer vector no puede: su corte 2 queda bajo la ventana.
   Consecuencia: el orden de bloques depende de las masas, no solo del orden de los pesos.
2. **Primer centro de rango fijo.** En Fano cada rango falla en 2 % a 3 % de los pesos.
   Registro: `registros/primero_libre_1.json`.
   Ejemplo: pesos `(202,219,245,239,237,247,225)` sobre las rectas de `nucleo.fano()`. Fallan los primeros centros 1 y 4.
3. **El bloque del centro siguiente siempre primero.** Con primer centro fijo falla en 10 % de los casos.
   Registro: `registros/primero_Gprimero_1.json`.
   Con Pa falla en 136 de 1.500 pesos sobre Fano. Con ese bloque en una punta falla en 44 de 1.500 sobre AG(2,3).
4. **Órdenes canónicos por masa.** Creciente, decreciente, valle, monte y puntas alternadas fallan (`AQUI/cadenas.py`).
   En STS(13) con Pa la mejor de esas reglas falla en 31 % de los pesos.
5. **El Lema T no encadena.** Fija el orden de cada piso según un grafo. El piso `s+1` participa en dos grafos distintos.
6. **Regla voraz sin retroceso.** La regla arma cada piso de izquierda a derecha con una prioridad fija.
   Falla (`AQUI/voraz.py`).
   Con Pa, las cuatro prioridades fallan en 1 % a 50 % de los pesos.
   Elegir el orden de un piso exige mirar el piso siguiente.

## 8. Rectas de 4 puntos

R1 falla con rectas de 4 puntos.

- Puntos 0 a 9. Rectas `{1,2,8,9}`, `{3,6,7,9}` y `{4,5,7,8}`. Las demás rectas tienen 2 puntos.
- Pesos `(18,15,11,12,16,17,14,13,10,19)`. Masa 145.
- Ningún primer centro completa una pila R1. Dos programas distintos lo confirman (`registros/falla_cuatro.json`, `registros/falla_cuatro_programa2.json`).
- Existe una pila real anidada con orden de borrado libre. Su ideal pasó la verificación contra `h`.

El contraejemplo anterior usaba una recta de 5 puntos. Este usa pesos casi iguales y tres rectas de 4 puntos.
El catálogo con rectas de 4 puntos dio 1.600 instancias: 1.597 con pila R1, esa única falla y 2 sin decidir.
La corrida quedó parcial (`registros/r1_cat_4_2.json`).
Conclusión: T3 necesita rectas de 3 puntos como máximo, al menos para R1.
El Teorema B sí vale con rectas largas, bajo la hipótesis (H).

## 9. Qué falta

- T3 y T3a siguen abiertos. El caso abierto es un piso con tres o más bloques pesados.
- Un bloque pesado del medio necesita un bloque superior que cubra su zona.
- Con pesos casi iguales todos los bloques de dos puntos son pesados. Ahí cuentan desigualdades entre sumas de desvíos (hecho H5).
- Propuesta: probar primero T3a en el régimen casi igual. Pa da el bloque `{h_1, h_2}` en el piso 1.
- El Lema G sirve para `V_L`: con pesos genéricos alcanza con buscar pilas reales.

## 10. Reproducción

Desde `AQUI`:

```
python3 exp_r1.py cat 3000 1            # experimento 1; familias cat, sts, sub, azar
python3 exp_r1.py cat 3000 2 4          # lo mismo con rectas de 4 puntos
python3 exp_colinas.py sts 300 400 2    # experimento 6
python3 exp_pa.py sts 3000 1            # experimento 9
python3 exp_puntas.py 3000 1            # Teorema B, corolarios B1 y B2
python3 exp_puntas_gen.py 4000 1        # Teorema B con rectas de 4 y 5 puntos
python3 exp_cobertura.py 300 1          # cobertura de la hipótesis (H)
python3 testigos_cono.py                # testigos sin tipo común
python3 confirmar_cuatro.py             # falla de R1 con rectas de 4 puntos
python3 confirmar_cuatro2.py            # segunda confirmación
python3 cruce.py 1500 1                 # cruce de los dos buscadores
python3 control_N.py 1500 1             # identidad (N) para todo mu
python3 transicion.py 3000 1            # construcción del Lema T
python3 voraz.py 600 1                  # regla voraz sin retroceso
python3 exp_grandes.py 400 1            # R1 y Pa en STS(21); se detuvo en STS(25)
python3 exp_grandes2.py 300 1           # Pa en STS(25) y STS(27) con tope de tiempo
python3 azar_dfs.py                     # búsqueda aleatoria en el caso lento de STS(25)
python3 control_H5.py 2000 1            # receta del hecho H5
```

Los lanzadores `correr_*.sh` aceptan el prefijo de la cola de la Mac en la variable `COLA`.
Requisitos: Python 3.9 o posterior.
