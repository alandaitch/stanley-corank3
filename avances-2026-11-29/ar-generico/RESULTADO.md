# Conjetura AR con pesos genéricos: Fano

Fecha: 29 de noviembre de 2026. Autor: un sistema de IA (agente "ar-generico"). Ningún humano revisó este texto.
"Probado" significa: prueba escrita aquí, sin revisión independiente.
Rutas relativas a esta carpeta. Notación de `../arreglos/RESULTADO.md` (secciones 1 a 3).

## 0. Conclusión

**(b).** La Conjetura AR es **falsa** en una forma natural más fuerte. Sigue **abierta** en la forma literal.

| # | Enunciado | Estado |
|---|---|---|
| 1 | Lema de agrupación: con asignación y todos los pesos `b`, cada grupo es monocromo en cada cara. | **probado** |
| 2 | Teorema 1: ningún arreglo con asignación realiza Fano (o no-Fano) para todos los `b`. | **probado** (usa la Afirmación de la Prop. 4.2 de `../general`) |
| 3 | Teorema 1′: igual con solo escalar cada grupo por separado. | **probado salvo detalles** |
| 4 | Teorema 2: ningún arreglo con `Φ_A = ι_*Φ_N` formal realiza Fano, con ningún peso. | **probado** |
| 5 | Teorema 3: para `a_p = 2^p`, ningún arreglo con pesos `b` de sumas parciales distintas realiza Fano. | **probado** (usa la Prop. 4.2 de `../general`) |
| 6 | Teorema 4: para `a_p = 2^p`, ningún arreglo en posición general realiza Fano. | **probado** |
| 6b | Teorema 5: el único espacio lineal con pesos y `h = h(Fano, 2^p)` es Fano. Ningún arreglo con `Φ_A` matroidal lo realiza. | **probado** (7 y 8 puntos por cómputo exhaustivo) |
| 7 | Caso literal: arreglo con `Φ_A` no matroidal y coincidencias de masas para `(Fano, 2^p)`. | **abierto** |
| 8 | Las coincidencias de masas realizan Fano con pesos chicos repetidos. | **evidencia** (cómputo, verificado) |

## 1. Formalización

Sea `N` un espacio lineal sobre `[m]` (matroide simple de rango 3). Sea `A` un arreglo sobre `E`.
Una **asignación** es una partición `E = ⊔_p G_p` en grupos no vacíos. Para pesos `b` en `E`, sea `a_p(b) = b(G_p)`.
Sea `ι` la aplicación `Q ↦ ∪_{p∈Q} G_p`. Sea `ι_*Φ_N = Σ_Q Φ_N(Q) [ι(Q)]`.

**(H) Realización con asignación para todos los pesos.** `K_A(b) = K_N(a(b))` para todo `b ∈ Z_{>0}^E`.

**Observación 1 (probado).** (H) equivale a `Φ_A = ι_*Φ_N` como sumas formales sobre subconjuntos de `E`.
También equivale a pedir (H) sobre un abierto no vacío de pesos `b`.
Prueba. Por el Teorema A, `K_A(b) = 1 − Σ_Q Φ_A(Q) y^{n−b(Q)} − β_A y^n`.
En un abierto de `b` genéricos, `Q ↦ b(Q)` es inyectiva sobre los subconjuntos de `E`. Igualá coeficientes.
Recíproca: la igualdad formal da `K_A(b) = K_N(a(b))` para todo `b`. `β_A = β` sale de `K(1) = 0`. ∎

Respuesta a la pregunta 1: con (H), la suma formal agrupada por puntos es `Φ_N`. Es la igualdad literal `Φ_A = ι_*Φ_N`.
Con `b` dependiente de `a` (abajo, sección 6), solo vale la igualdad módulo las relaciones lineales entre los `b`.

**Lema 1 (agrupación; probado).** Suponé (H). Sea `F` una región acotada. Entonces:
(i) cada grupo `G_p` es monocromo en `F`;
(ii) el coloreo inducido `φ_F` de `[m]` no tiene recta de `N` con tres colores.
Prueba. Sean `u, v, w ∈ E` distintas con tres colores en `F`, dentro de `G_p ∪ G_q ∪ G_r`, con `{p,q,r}` en una recta de `N`.
Se admiten puntos repetidos. Poné `b = M` en `u, v, w` y `b = 1` en el resto.
La caja de `F` tiene al menos `M^3` monomios. Está dentro de `Γ_A` (Teorema A (c)).
`|Γ_A| = Σ_j h_j = #bases(N, a)`. Es la suma de `a_p a_q a_r` sobre las ternas no colineales.
Cada terna no colineal tiene a lo sumo dos puntos de la recta. Los pesos grandes están en la recta. Luego `|Γ_A| = O(M^2)`. Absurdo.
En un espacio lineal todo par de puntos está en una recta. Luego `G_p ∪ G_q` usa a lo sumo dos colores, para todo `p, q`.
Si `G_p` usa dos colores `{X, Y}`, todo `G_q` cae en `{X, Y}`. La región tendría dos colores.
Pero una región acotada tiene los tres colores (Lema 1 de `../arreglos`: la unión de los `T_p` es `{1,2,3}`). Absurdo. Eso da (i).
(ii) es el caso `u ∈ G_p`, `v ∈ G_q`, `w ∈ G_r` con `p, q, r` distintos. ∎

Esto confirma y refuerza el esbozo del coordinador: no hace falta Fano para (i). Vale en todo espacio lineal.

**Corolario 1 (probado).** Bajo (H), los coloreos `φ_F` forman un tipo que certifica `(N, a)` para todo `a` entero con `a ≥ g`, con `g_p = |G_p|`.
Lo llamo **tipo universal en el cono** `a ≥ g`.

## 2. Teorema 1: la forma fuerte es falsa

**Teorema 1 (probado).** Ningún arreglo con asignación cumple (H) para `N` = Fano. Tampoco para `N` = no-Fano.
Prueba (Fano). Por el Corolario 1, hay un tipo universal en el cono `a ≥ g`.
Afirmación de la Prop. 4.2 de `../general`: todo coloreo sobreyectivo de Fano sin recta tricolor tiene una clase de un punto.
(Control: `cono.py` lista los 126 coloreos; todos tienen tamaños 1, 2, 4.)
Tomá `M ≥ max_p g_p` y `a = (M, …, M)`. Entonces `n = 7M` y `max_L a(L) = 3M`.
`K_N = 1 + O(y^{4M})`. Luego `h_j = C(j+2, 2)` para `j < 4M`. En particular `Γ_A` contiene todos los monomios de grado `3M`.
El monomio `x^M y^M z^M` no está en ninguna caja. Cada cara tiene una clase `{p}` de masa `M`, y ese lado de la caja llega a `M − 1`. Absurdo.
Prueba (no-Fano). Igual. La Prop. NF de `../arreglos` prueba que el coloreo de tamaños 3, 2, 2 tiene recta tricolor.
Los otros tamaños posibles (5,1,1), (4,2,1), (3,3,1) tienen una clase de un punto. Las rectas de no-Fano tienen a lo sumo 3 puntos: `max_L a(L) = 3M`. ∎

Control (`cono.py`): con `a = M·(1,…,1)`, `M = 1, …, 8`, la unión de las cajas de los 126 coloreos falla en grado `3M`.
Tiene `C(3M+2,2) − 1` monomios contra `h_{3M} = C(3M+2,2)`. Coincide con la prueba.

**Teorema 1′ (probado salvo detalles).** Basta una hipótesis más débil que (H).
(H′) Hay `b_0 ≥ 0` y vectores `β_p ≥ 0`, no nulos, con soporte en `G_p`, tales que `b(λ) = b_0 + Σ_p λ_p β_p` realiza `(N, a(b(λ)))` para todo `λ ∈ Z_{≥0}^m`.
Prueba. El argumento del Lema 1 se corre con `λ_p = λ_q = λ_r = M`. Da: cada `supp β_p` es monocromo y el coloreo inducido no tiene recta tricolor.
Tomá `λ_p β_p(G_p) = M` para todo `p`. Los lados de la caja son `M·|clase| + O(1)`. El monomio `(M+C, M+C, M+C)`, con `C` mayor que los términos `O(1)`, tiene grado `< 4M − O(1)` y no está en ninguna caja. ∎
Detalle pendiente: escribir las constantes.

## 3. Teorema 2: sin coincidencias no hay realización

**Teorema 2 (probado).** Sea `a` cualquier vector de pesos de Fano. Ningún arreglo `A`, con ningún `b`, cumple `K_A(b) = K_N(a)` con `Φ_A = ι_*Φ_N` formal y `b(G_p) = a_p`.
Prueba. Por la Observación 1, la igualdad formal da (H). Aplicá el Teorema 1. ∎
Lectura: toda realización de Fano necesita **coincidencias de masas**: soportes distintos `Q ≠ Q'` en `Φ_A` con `b(Q) = b(Q')`.
Las coincidencias no vienen de `a`. Vienen de `b`, que es libre.

## 4. El caso literal con `a_p = 2^p`

Datos de `K_N` (`n = 127`, rectas `{0,1,3}, {1,2,4}, {2,3,5}, {3,4,6}, {4,5,0}, {5,6,1}, {6,0,2}`):
`K_N = 1 − Σ_L y^{127−a(L)} + 2 Σ_p y^{127−2^p} − 8 y^{127}`, con `a(L) ∈ {11, 22, 44, 88, 49, 98, 69}`.
Sea `μ(m) = #{vértices de masa m} − #{aristas acotadas de masa m}`. `K_A = K_N` equivale a:
`μ(a(L)) = 1` para las 7 rectas, `μ(2^p) = −2` para los 7 puntos, `μ(m) = 0` para las otras masas `1 ≤ m ≤ 126`, y `β_A = 8`.

**Teorema 3 (probado).** Si `b` tiene sumas parciales distintas, ningún arreglo realiza `(Fano, 2^p)`.
Prueba. `μ(2^p) = −2 ≠ 0`. Luego cada `2^p` es una suma parcial de `b`.
Paso 1: `b = (1, 2, 4, …, 64)`. Inducción: si `b ⊇ {1, …, 2^k}`, las sumas de esos elementos cubren `0, …, 2^{k+1} − 1`.
Un elemento `c < 2^{k+1}` fuera de ellos repite una suma. Luego `2^{k+1}` usa un elemento `c ≥ 2^{k+1}`, o sea `c = 2^{k+1}`.
Entonces `b ⊇ {1, …, 64}`. Como `b(E) = 127`, `b` es exactamente eso. El arreglo tiene 7 rectas.
Paso 2: `Q ↦ b(Q)` es inyectiva. Luego `Φ_A = Φ_N` vía la biyección recta de peso `2^p` ↔ punto `p`.
(Los vértices y aristas tienen soporte no vacío. `Φ_N(E) = 0` porque `E` no es recta.)
El Teorema B′ de `../arreglos` da un tipo universal de Fano. Contradice la Prop. 4.2 de `../general`. ∎
Es el caso del coordinador (`b = a`). El Paso 1 dice que es el único caso sin coincidencias.

**Teorema 4 (probado).** Ningún arreglo en posición general realiza `(Fano, 2^p)`.
Prueba. En PG con `|E| ≥ 4`, `Φ_A = Φ_{N'}` para el espacio lineal `N' = N_A`, con rectas de 2 o 3 puntos (Teorema B).
`β = 1 − k + Σ_L (|L| − 1) = 8`, con `k = |E|`. Con `t` ternas: `β = 1 − k + C(k,2) − t`.
`k ≤ 5`: `β ≤ 6`. `k = 6`: `t = 2`. `k = 7`: `t = 7`, o sea Fano, que no está en PG. `k ≥ 8`: hace falta `t = C(k,2) − k − 7`, más que el máximo `k(k−1)/6`.
Queda `k = 6`, `t = 2`. Grados: punto en dos ternas, `d = 3`; en una, `d = 4`; en ninguna, `d = 5`.
Masa 1: ninguna recta tiene masa 1. Hace falta `Σ_{b_q = 1} (d_q − 1) = 2`. Solo sirve un punto de peso 1 con `d = 3`. Las ternas comparten ese punto.
Masa 2: no hay recta de masa 2 (un solo punto de peso 1). Los puntos de peso 2 aportan 3 o 4 cada uno. No suman 2. Absurdo. ∎

**Teorema 5 (probado; los casos de 7 y 8 puntos por cómputo exhaustivo).** Sea `(N', b)` un espacio lineal con pesos enteros positivos.
Si `K_{N'}(b) = K_{Fano}(2^p)`, entonces `N'` es Fano y `b` es `(1, 2, …, 64)` en algún orden compatible.
Corolario: ningún arreglo con `Φ_A` matroidal realiza `(Fano, 2^p)`. Matroidal: `Φ_A = Φ_{N'}` para un espacio lineal `N'` sobre `E`.
Eso incluye la PG y los arreglos con haces de la regla del haz. Prueba del corolario: `N'` sería Fano. El Teorema B′ da un tipo universal de Fano. Contradice la Prop. 4.2.
Prueba del Teorema 5. Sea `k` la cantidad de puntos de `N'`. `β(N') = 8`.
Cota: borrar un punto `e` sin bajar el rango da `β(N') = β(N'∖e) + d_e − 1` (C5 en grado máximo). Con `d_e ≥ 2`, `β ≥ k − 2`. Luego `k ≤ 10`.
Un punto con `d_e = 2` obliga a dos rectas por `e` que cubren todo, más rectas de dos puntos. Entonces `β = m_1 m_2`, con `m_i + 1` los tamaños de esas rectas.
- `k ≤ 5`: `β ≤ 6`.
- `k = 6`: dos ternas. Es el caso del Teorema 4. Cómputo: 100 espacios etiquetados, 0 soluciones.
- `k = 7`: Fano o "recta de 5 puntos más una terna". Cómputo: 135 espacios etiquetados. Las 5.040 soluciones son las de Fano (30 Fanos etiquetados × 168).
- `k = 8`: cómputo exhaustivo: no hay espacio lineal de 8 puntos con `β = 8`.
- `k = 9`: `β = k − 1`. Si algún `e` tiene `d_e = 2`: `m_1 m_2 = 8` y `m_1 + m_2 = 8`. No hay enteros.
  Si no, el primer borrado aporta 2 y `N'∖e` tiene `β = 6 = 8 − 2`. Igualdad en la cota: `N'∖e` es casi-pluma (recta `ℓ` de 7 puntos y un punto `r`).
  Si `e ∈ ℓ`, `N'` es casi-pluma y `β = 7`. Si `e ∉ ℓ`, las rectas por `e` cortan `ℓ` en puntos distintos: `d_e ≥ 7 > 3`. Absurdo.
- `k = 10`: `β = k − 2`. Igualdad: todo `e` borrable tiene `d_e = 2`, y `m_1 m_2 = m_1 + m_2 − 1` da casi-pluma.
  Casi-pluma: `r` con coeficiente 8; los 9 puntos de la recta larga con coeficiente 1; las rectas tienen coeficiente −1.
  Cada masa `2^p` pide `+2`. Fuera de la masa de `r`, eso pide dos puntos de la recta larga con peso `2^p`. Seis masas piden 12 puntos. Hay 9. Absurdo. ∎
Igualdad en la cota: `β(N') = k − 2` obliga a `d_e = 2` en cada paso, o sea casi-pluma (o triángulo con `k = 3`).
Programa: `matroidal.py` (generador validado con los conteos a mano de 6 y 7 puntos: 90 + 10 y 30 + 105). Registro: `matroidal.log`, `m8.txt`.
Las corridas de 9 y 10 puntos del programa se cortaron por tiempo (`m9.txt`, `m10.txt`). Esos casos quedan por la prueba a mano.

**Qué queda (abierto).** Arreglos con `Φ_A` no matroidal y coincidencias de masas (como `../arreglos`, sección 5.3, o el hallazgo de `(1,1,2,2,3,3,4)` abajo).
Para ellos no veo una reducción finita: la cantidad de rectas y los pesos `b` son libres.

**Pueden aparecer coincidencias aritméticas (evidencia).** Con pesos chicos repetidos, las realizaciones halladas son todas de este tipo.
`literal.py` (recocido de `../realizar/busqueda.py`, sin cambios) y `phi.py` (suma formal):

| `a` (Fano) | resultado | rectas `b` | lectura de `Φ_A` |
|---|---|---|---|
| (2,1^6) | hallado (prueba del programa; salida no guardada) | 6 rectas | control |
| (1,1,1,1,2,2,3) | hallado, 0,2 s | 7 rectas, `b` permutación de `a` | soportes distintos de igual masa se cancelan |
| (1,2,1,3,1,2,4) | hallado, 0,9 s | 7 rectas, `b` permutación de `a` | ídem |
| (1,1,2,2,3,3,4) | hallado, 0,3 s | 6 rectas, `b = (1,4,5,2,3,1)` | ternas `{0,2,5}` y `{0,3,5}` comparten un par: no es espacio lineal |
| (1,2,…,7) | no hallado (2 × 100 s) | – | mejor distancia 3 |
| (1,2,4,…,64) | no hallado (100 s) | – | la búsqueda no escala a masa 127 |

Cada hallazgo pasó el control `hilbert(arr) = h`. Registro: `literal.log`.
Lectura: la función de Hilbert no ve la incidencia. Con pesos repetidos sobran coincidencias. Con pesos genéricos la búsqueda no decide nada.

## 5. Respuesta a las preguntas

1. Con asignación y (H): `Φ_A = ι_*Φ_N` y las caras dan coloreos de los puntos sin recta tricolor (Lema 1). **Probado.**
2. Fano: no hay arreglo con asignación para todos los pesos (Teorema 1). Para `a = 2^p` fijo no hay arreglo sin coincidencias de masas (Teoremas 2 y 3), ni en PG (Teorema 4), ni con `Φ_A` matroidal (Teorema 5).
   Con coincidencias, el caso queda **abierto**. El esbozo del coordinador ("cada punto es un grupo de rectas") no vale sin asignación: `b` es libre y produce coincidencias que `a` no tiene.
3. Conclusión **(b)**. Versiones de la conjetura:
   - **AR universal (falsa):** un arreglo fijo con asignación realiza `(N, a)` para todo `a`. Falla en Fano y no-Fano. Para estas `N` equivale a pedir un tipo universal.
   - **AR literal (abierta):** para cada `(N, a)` hay un arreglo. Prueba pendiente para `(Fano, 2^p)`.
   - **AR con pesos uno (abierta, evidencia):** vale para todo vector `h` de masa 5 a 9 (`../realizar`).
   - **AR sin coincidencias (falsa):** pedir `Φ_A = ι_*Φ_N` es la forma universal (Observación 1).
   Pedido de prueba más fino: decidir `(Fano, 2^p)` sobre arreglos con `Φ_A` no matroidal (sección 4).

## 6. Caso intermedio: arreglo fijo, `b` dependiente de `a` (abierto)

Arreglo fijo, asignación fija, `b = b(a)` para `a` en un conjunto Zariski-denso.
El conjunto de `b` buenos es una unión finita de piezas relativamente abiertas de subespacios racionales.
Alguna pieza `W ⊆ V` cumple que `a: V → R^m` es sobreyectiva. Sobre `V` vale `π_*Φ_A = π_*ι_*Φ_N`, con `π(Q) = b(Q)|_V`.
El Lema 1 pide pesos `a` concentrados en una recta. El cono `a(W)` puede no contenerlos. Los lados de las cajas son formas en `V` que pueden no factorizar por `a`.
Con (H′) (escala por grupos) el argumento sí funciona (Teorema 1′). El caso general queda **abierto**.

## 7. Archivos

- `cono.py`: `h(Fano, a)` por `K_N/(1−y)^3`; los 126 coloreos; criterio de cajas en el cono `a = M·1`.
- `literal.py`: búsqueda de arreglos con `Hilb = h(Fano, a)`. Usa `../realizar/busqueda.py` y `nucleo.py`.
- `phi.py`: suma formal `Φ_A` de los hallazgos (usa `../arreglos/arreglo.py`). Muestra las masas con varios soportes.
- `matroidal.py`: espacios lineales con `β = 8` y pesos con `K = K_{Fano}(2^p)`. Salidas: `matroidal.log`, `m8.txt`, `m9.txt`, `m10.txt`.
- `literal.log`: salidas.
