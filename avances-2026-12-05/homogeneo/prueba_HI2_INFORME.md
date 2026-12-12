6 de diciembre de 2026. Autor: Claude Opus 5.5 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.

# Conjetura HI, segundo intento: los privados no importan, criterio U1, D2 casi entera y GHI falsa

Carpeta: `avances-2026-12-05/homogeneo/`. Uso la notación de `RESULTADO.md` (§1 a §4) y de `prueba_HI_INFORME.md`.

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| HI | Conjetura HI para todo `k` | **Abierta.** No hallé prueba ni contraejemplo |
| R | **Lema R**: para `σ` fijo, los lugares privados no importan. `σ` sirve si y solo si los lugares fusionados se disparan en el "proceso libre" | **Probado** (§2). Control: 264.840 pares `(patrón, σ)`, 0 desacuerdos |
| U1 | **Teorema U1**: si en cada sitio termina a lo sumo un tramo de lugar fusionado, `σ` sirve | **Probado** (§3.2). Control: 957.009 familias; la secuencia de la prueba se arma y se valida en todas |
| E | **Lema E**: correr el final de un tramo un sitio a la derecha, sin juntarlo con el tramo siguiente, no rompe nada | **Probado** (§3.3) |
| U1+ | **Teorema U1+**: si los finales de tramo se pueden correr a sitios distintos, `σ` sirve | **Probado** (§3.4). Control: 1.168.824 familias; 149.034 secuencias explícitas validadas |
| B | **Corolario B**: si el grafo de pares fusionados es un bosque, sirve el orden "hijos antes que padres" | **Probado** (§3.5), sale de U1. Control: 3.000 patrones |
| DP | **Teorema DP**: un procedimiento recursivo (Lemas L, E y G) prueba que `σ` sirve en cada caso donde termina | **Probado** (§4.3). Control: 241.594 corridas de la prueba validadas. Termina en el 99,7 % de los casos de grado fusionado `≤ 2` al azar |
| P2 | **Conjetura P2**: toda familia con cada sitio `s` en a lo sumo `min(2, k − s)` conjuntos se dispara. Implica D2 | **Evidencia** (§4.2): exhaustivo hasta 7 sitios (`k = 8`, 1.967.762 familias); 5 millones de familias al azar; 0 fallas |
| D2 | Conjetura D2 (grado fusionado `≤ 2` ⇒ todo `σ` sirve) | **Abierta**. Sale de P2. DP cubre casi todo |
| BT | Bosque de fusionados ⇒ **todo** `σ` sirve | **Evidencia** (§4.4): 105.000 pares `(patrón, σ)`, 0 fallas |
| GHI | Versión para grafos con coloreo propio | **Falsa, probado por cómputo** (§5): hay contraejemplo con 6 vértices. Es una sola clase de isomorfismo |
| TP | Las reglas TP, U1 y U1+ como regla general para `σ` | **Probado por cómputo que no alcanzan** (§6): sirven en 160 de 524 clases de 6 puntos y en ninguna 1-factorización de `K_8` probada |
| ES | Familias con estructura nuevas: todas tienen solución | **Probado por cómputo** (§7) |

Lectura corta.
- Para `σ` fijo, el problema se reduce a los lugares fusionados. Los privados se absorben solos. Es el Lema R.
- Con esa reducción salen criterios para todo `k`: el Teorema U1 y su versión con corrimientos, U1+.
- U1 da un caso general nuevo: si los pares fusionados forman un bosque, HI vale, con `σ` explícito.
- D2 queda reducida a un enunciado sobre familias de conjuntos (P2). Probé un procedimiento que la resuelve en el 99,7 % de los casos.
- La versión para grafos (GHI) es falsa. No sirve como camino a HI.
- Ninguna familia con estructura nueva dio contraejemplo a HI.

---

## 1. Notación

`σ = (v_1, …, v_k)`. Las **etapas** son `1, …, k`. Los **sitios** son `1, …, n` con `n = k − 1`.
Para un lugar `u`, `S(u)` es el conjunto de etapas de los primeros puntos de sus pares (`RESULTADO.md` §1).
Un **tramo** de un conjunto `S` es un intervalo máximo `[p, q] ⊆ S`. Su **fuente** es el sitio `p − 1` (si `p ≥ 2`). Su **final** es el sitio `q`.
Una **escalera** es un vector `h_1, …, h_k` con `h_k = 0` y `h_s − h_{s+1} ∈ {0, 1}`. Escribo `F_s = k − s`: es la escalera más alta.
El sitio `s` está **ocupado** en `h` si `h_s − h_{s+1} = 1`.
Para `h` escalera y `S` conjunto de etapas, "`S` se dispara desde `h`" quiere decir que `h + 1_S` también es escalera. Equivale a: la fuente de cada tramo está ocupada y su final está vacío (`RESULTADO.md` §3.1).

Hecho básico. Para un segmento inicial `P` de `ω`, sea `a_s(P) = |T_s ∩ P|`. Vale `a_k = 0`. La condición (E1) dice exactamente que `a(P)` es una escalera para todo `P`. Al final `a = F`.
Un lugar privado de etapa `s` sube solo `a_s`. Un lugar fusionado `u` sube `a` en `1_{S(u)}`.
Sea `f_s` la cantidad de lugares fusionados con `s ∈ S(u)`. Hay `π_s = F_s − f_s` lugares privados de etapa `s`.

---

## 2. Lema R: los lugares privados no importan

**Lema de la red.** Sean `a ≤ b` dos escaleras. Hay escaleras `a = c_0 < c_1 < … < c_m = b` tales que cada una tiene una sola coordenada más que la anterior, y en una unidad.

*Prueba.* Sea `D = {s : a_s < b_s}`. Si `D = ∅`, listo. Si no, elegí `s ∈ D` con `a_s` mínimo y, entre esos, el menor `s`. Subo `a_s` en 1. Hay que ver dos cosas.
- `a_{s−1} ≥ a_s + 1` (si `s ≥ 2`). Si `s − 1 ∈ D`: vale `a_{s−1} ≥ a_s`, y no hay igualdad por la elección de `s`. Si `s − 1 ∉ D`: `a_{s−1} = b_{s−1} ≥ b_s ≥ a_s + 1`.
- `a_s = a_{s+1}`. Si no, `a_{s+1} = a_s − 1`. Si `s + 1 ∈ D`, contradice el mínimo. Si no, `b_{s+1} = a_s − 1` y `b_s ≥ a_s + 1`: `b` no es escalera.
El resultado es escalera y sigue debajo de `b`. Se repite. Como `a_k = b_k = 0`, nunca se sube la coordenada `k`. ∎

**Proceso libre.** Estado: una escalera `h`, que empieza en `0`. Dos movimientos, siempre que el resultado sea escalera:
- paso libre: subir una coordenada en 1;
- disparo: subir `h` en `1_S` para un conjunto `S` de la familia, una sola vez por conjunto.
La familia **se dispara** si hay una corrida que dispara todos sus conjuntos.

**Lema R.** Fijá `σ`. Sea `𝓕` la familia de los `S(u)` de los lugares fusionados (con repeticiones). Hay `ω` con (E1) si y solo si `𝓕` se dispara en el proceso libre.

*Prueba.* (⇒) Tomá `ω` válido. Recorrelo de atrás para adelante y mirá `h = F − a`. Es escalera: `h_s − h_{s+1} = 1 − (a_s − a_{s+1})`. Empieza en `0` y termina en `F`. Cada lugar privado sube una coordenada; cada lugar fusionado sube `1_{S(u)}`. Es una corrida del proceso libre.
(⇐) Tomá una corrida que dispara todo. Termina en una escalera `h ≤ F`. Por el Lema de la red, la extiendo con pasos libres hasta `F`. Ahora la coordenada `s` subió `F_s` en total. Los disparos aportan `f_s`. Entonces hay exactamente `π_s` pasos libres en `s`. Le asigno a cada uno un lugar privado distinto de etapa `s`.
Leo la corrida al revés con `a = F − h`: es un orden `ω` de todos los lugares, con `a` escalera en cada paso. Es (E1). ∎

Lectura. Los lugares privados nunca son el problema. Su cantidad sale sola. La dificultad está solo en los fusionados.
Con `|𝓕| = 0` sale de nuevo que sin fusiones todo `σ` sirve.

**Control por cómputo** (`prueba_HI2_lemaR.py`, registro `prueba_HI2_lemaR.log`). Decisión completa con privados (`particulas.py`) contra la búsqueda completa de la forma reducida (`prueba_HI2_lib.py`, función `reducido`).
Con 5 puntos, todos los patrones y todos los `σ`: 39.840 casos. Con 6 puntos: 216.000 casos al azar. Con 7 puntos: 9.000. Total 264.840 casos, 0 desacuerdos.
En cada caso válido, el programa arma `ω` siguiendo la prueba y lo controla con `control_F`: 196.796 de 196.796.

---

## 3. Criterios para todo `k`

### 3.1 Lema L: borrar el sitio 1

Sea `𝓕` una familia de subconjuntos no vacíos de `{1, …, n}`. Clasifico cada `S ∈ 𝓕` por `S ∩ {1, 2}`:
- **productor**: `1 ∈ S`, `2 ∉ S` (un tramo termina en el sitio 1);
- **consumidor**: `2 ∈ S`, `1 ∉ S` (un tramo toma su partícula del sitio 1);
- **neutro**: los demás.
La familia vieja `𝓕'` sobre `{1, …, n − 1}` es `S' = {s − 1 : s ∈ S, s ≥ 2}`, sin los vacíos.

**Lema L.** Si `𝓕` tiene a lo sumo un productor y `𝓕'` se dispara, `𝓕` se dispara.

*Prueba.* Tomá una corrida de `𝓕'` con alturas `h`. Armo una corrida de `𝓕` con alturas `g`:
`g_{s+1} = h_s` para `s ≥ 1`, y `g_1 = g_2 + δ`, con `δ ∈ {0, 1}` (el sitio 1 nuevo).
`g` es escalera si y solo si `h` lo es. Las diferencias de `g` en los sitios `≥ 2` copian las de `h`. La del sitio 1 es `δ`, y `g_1` solo puede subir.
Traducción, evento por evento de la corrida vieja:
- paso libre viejo en `s ≥ 2`: paso libre nuevo en `s + 1`. `δ` no cambia;
- paso libre viejo en `1`: sube `g_2`, entonces `δ` baja 1. Si `δ = 0`, antes hago un paso libre en `1` ("relleno");
- disparo viejo de `S'`: disparo nuevo de `S`. Si `S` es consumidor, `δ` baja 1 (relleno antes si `δ = 0`). Si es productor, `δ` sube 1. Si es neutro, `δ` no cambia;
- si el productor es `S = {1}` (sin parte vieja), lo disparo al principio.
Cada evento deja `g` escalera si `δ` queda en `{0, 1}`. Un relleno se hace solo con `δ = 0` y va pegado a su consumidor. Entonces `δ = 1` solo entre un relleno y su consumidor, o después del productor.
El único productor encuentra `δ = 0`. Cada consumidor encuentra `δ = 1`. ∎

### 3.2 Teorema U1

**Teorema U1.** Si cada sitio es el final de a lo sumo un tramo, contando todos los tramos de todos los conjuntos de `𝓕` con repeticiones, `𝓕` se dispara.

*Prueba.* Inducción en `n`. Con `n = 0` la familia es vacía. Los productores de `𝓕` son los conjuntos con un tramo que termina en el sitio 1: hay a lo sumo uno.
Los finales de tramo de `𝓕'` son los de `𝓕` corridos en uno, sin el sitio 1. Entonces `𝓕'` cumple la hipótesis. Vale el Lema L. ∎

**Corolario U1 para patrones.** `σ` sirve si para cada etapa `s` hay a lo sumo un lugar fusionado `u` con un par de primer punto `v_s` y ningún par de primer punto `v_{s+1}`.
Sale de U1 y del Lema R. Con cada punto en a lo sumo un par fusionado (Corolario D1 de `RESULTADO.md`) la hipótesis vale para todo `σ`.

**Control por cómputo** (`prueba_HI2_u1.py`, registro `prueba_HI2_u1.log`): 957.009 familias al azar que cumplen U1. La búsqueda completa las dispara a todas. Además el programa arma la corrida de la prueba (recursiva, con rellenos) y la valida paso a paso: 957.009 de 957.009.

### 3.3 Lema E: correr un final

**Lema E.** Sea `S ∈ 𝓕` con un tramo `[p, j − 1]`, con `j ∉ S`, `j + 1 ∉ S` y `j ≤ n`. Sea `𝓕*` la familia con `S ∪ {j}` en lugar de `S`. Si `𝓕*` se dispara, `𝓕` se dispara.

*Prueba.* Basta reemplazar el disparo de `S ∪ {j}` desde `g` por el disparo de `S` y un paso libre en `j`, con el mismo resultado `g + 1_S + 1_j`.
Que `S ∪ {j}` se dispare desde `g` dice: las fuentes están ocupadas y los finales vacíos; en particular el sitio `j` está vacío.
- Sitio `j − 1` vacío en `g`: disparo `S` (su tramo `[p, j − 1]` termina en un sitio vacío; lo demás es igual). Después paso libre en `j`: la partícula pasa de `j − 1` a `j`, que sigue vacío porque `j, j + 1 ∉ S`.
- Sitio `j − 1` ocupado: primero paso libre en `j` (de `j − 1` a `j`). Ahora `j − 1` está vacío y disparo `S`. Ningún tramo de `S` usa el sitio `j` como fuente o final, porque `j, j + 1 ∉ S`. ∎

También vale correr un comienzo de tramo a la izquierda (`S ∪ {p − 1}` con `p − 2 ∉ S`). La prueba es la misma. No lo uso.

### 3.4 Teorema U1+

Para cada tramo `r = [p, q]` de un conjunto `S`, sea `lím(r)` el comienzo del tramo siguiente de `S` menos 2, o `n` si `r` es el último.

**Teorema U1+.** Si se pueden elegir sitios `e(r) ∈ [q, lím(r)]` distintos para todos los tramos de `𝓕`, `𝓕` se dispara.

*Prueba.* Corro cada final `q` hasta `e(r)` de a un sitio, con el Lema E. En cada paso el sitio siguiente al nuevo final no está en el conjunto, porque `e(r) ≤ lím(r)`. La familia final cumple U1. ∎

La elección es una asignación de puntos distintos a intervalos. Se decide con el barrido de "primero el que vence antes" (Hall para intervalos).
**Control por cómputo**: 1.168.824 familias que cumplen U1+, todas disparadas por la búsqueda completa (`prueba_HI2_u1.log`). En 149.034 que cumplen U1+ y no U1, la corrida explícita (U1 sobre la familia extendida y cada disparo extendido reemplazado según el Lema E) se valida paso a paso (`prueba_HI2_u1mas_explicito.py`, registro `prueba_HI2_u1mas_explicito.log`).

### 3.5 Corolario B: bosques

**Corolario B.** Si el grafo de los pares fusionados (los pares de lugares con 2 pares o más) es un bosque, HI vale. Sirve cualquier `σ` que ponga cada punto antes que su padre, en cada árbol con una raíz cualquiera.

*Prueba.* Con ese `σ` cada punto tiene a lo sumo un vecino fusionado posterior: su padre. Entonces cada etapa está en a lo sumo un `S(u)` fusionado, y cada sitio es final de a lo sumo un tramo. Vale U1 y el Lema R. ∎

Es un caso general nuevo. Contiene al Corolario D1 (emparejamiento). Permite puntos con muchos pares fusionados y lugares de cualquier tamaño.
**Control por cómputo** (`prueba_HI2_bosque.py`, registro `prueba_HI2_bosque.log`): 3.000 patrones con bosque de fusionados, de 6 a 14 puntos, grado fusionado hasta 5. El `σ` del corolario sirve en los 3.000 (decisión completa y `control_F`).
Su control negativo (invertir `σ`) no falló nunca. Eso llevó a la observación BT de §4.4.

---

## 4. Conjetura D2

### 4.1 Reducción

D2 pide: con grado fusionado `≤ 2`, todo `σ` sirve. Con el Lema R, para un `σ` dado alcanza con disparar la familia de los `S(u)` fusionados.
En esa familia cada etapa `s` está en a lo sumo `f_s ≤ 2` conjuntos: los pares fusionados de `v_s` hacia adelante. Además `f_s ≤ k − s`.
Entonces D2 sale de:

**Conjetura P2.** Toda familia de subconjuntos no vacíos de `{1, …, n}` con cada sitio `s` en a lo sumo `min(2, n + 1 − s)` conjuntos se dispara en el proceso libre.

P2 dice más que D2. Pide solo "a lo sumo 2 pares fusionados con primer punto `v_s`", que depende de `σ`. Daría: si el grafo de fusionados es 2-degenerado, HI vale.
Con multiplicidad 3 P2 es falsa: la familia `{1,3,5}, {1,3,6}, {2,3,5}` con `k = 7` no se dispara. Sale de un patrón de grado fusionado 3.

### 4.2 Evidencia para P2

`prueba_HI2_p2.py`, registro `prueba_HI2_p2.log`.

| Prueba | Familias | Sin disparo |
|---|---|---|
| Exhaustivo, sitios `1..n` con `n = 2, …, 6` (`k = 3, …, 7`) | 96.033 (8, 49, 440, 5.482 y 90.054) | 0 |
| Exhaustivo, `n = 7` (`k = 8`) | 1.871.729 | 0 |
| Al azar, conjuntos de tamaño `≥ 1`, `k ≤ 11` | 751.129 | 0 |
| Al azar, conjuntos de tamaño `≥ 2`, `k ≤ 11` | 4.237.887 | 0 |
| Patrones con `≤ 2` pares fusionados por primer punto (`σ` dado), `k` de 7 a 14, decisión completa con privados | 68.631 (353 en `prueba_HI2_p2.log`, 68.278 en `prueba_HI2_p2c.log`) | 0 |

En sesión, antes de los registros, otras 1.145.467 familias al azar con tamaño `≥ 2`: 0 fallas.

### 4.3 Teorema DP: un procedimiento que prueba casi todos los casos

**Lema G (dos productores gemelos).** Suponé que `𝓕` tiene exactamente dos productores, `P_1` y `P_2`, los dos contienen al 3, y ningún otro conjunto contiene al 1. Sea `𝓕^` la familia con `P_2 ∪ {2}` en lugar de `P_2`. Si `(𝓕^)'` se dispara, `𝓕` se dispara.

*Prueba.* En `𝓕^` el único productor es `P_1`. `P_2^ = P_2 ∪ {2}` es neutro. El Lema L da una corrida de `𝓕^`. Reemplazo el disparo de `P_2^` por el de `P_2` y pasos libres.
Sea `b` la ocupación del sitio 2 nuevo (el sitio 1 viejo). `P_2` pide el sitio 1 vacío y el sitio 2 ocupado (fuente de su tramo que empieza en 3). Según `(δ, b)` justo antes:
- `(0, 1)`: disparo `P_2` y después paso libre en 2. Mismo resultado que `P_2^`;
- `(1, 0)`: paso libre en 2 y después `P_2`. Mismo resultado;
- `(0, 0)`: relleno, paso libre en 2, `P_2`. Queda una unidad de más en la coordenada 1 ("`δ` de más");
- `(1, 1)`: imposible de resolver; muestro que no ocurre.
Llamo **evento consumidor** a todo evento de la corrida que baja `δ`: un consumidor, o un paso libre viejo en 1 (incluido el que prepara la fuente de un conjunto).
Hecho 1. Lo único que ocupa el sitio 1 viejo (`b = 1`) es un evento consumidor. En efecto, lo ocupan un paso libre viejo en 1 o un conjunto con un tramo que termina en el sitio 1 viejo, o sea con `2 ∈ S` y `3 ∉ S`. Si además `1 ∉ S`, es consumidor. Si `1 ∈ S`, sería `P_1` (no tiene al 2) o `P_2^` (tiene al 3), o un tercer conjunto con el 1, que no existe.
Hecho 2. Con "`δ` de más" la corrida sigue igual, salteando el relleno del primer evento consumidor posterior. Antes de ese evento solo molestaría un productor.
Sean `τ_1` y `τ_2` los momentos de `P_1` y de `P_2^` en la corrida vieja.
- Caso `τ_1 < τ_2`. Después de `P_1`: `δ = 1` y `b = 0`, porque el tramo de `P_1` que empieza en 3 se lleva la partícula del sitio 2. Por el Hecho 1, mientras `δ = 1` el sitio 2 sigue vacío: el evento que lo ocupa baja `δ`. Entonces `(1, 1)` no ocurre en `τ_2`. Si sale `(0, 0)`, uso "`δ` de más". Ya no quedan productores (Hecho 2).
- Caso `τ_2 < τ_1`. En `τ_2` vale `δ = 0`. Si `b = 1`, es `(0, 1)`. Si `b = 0`, uso "`δ` de más". `P_1` pide `b = 1`. Por el Hecho 1, entre `τ_2` y `P_1` hay un evento consumidor. Ese evento gasta la unidad de más, y `P_1` encuentra `δ = 0`. ∎

Nota. En una primera versión usé también una segunda salida con una unidad de más en el sitio 2. No hace falta. El control explícito la tiene como reserva y no la usó nunca.

**Teorema DP.** El procedimiento `bueno(n, 𝓕)` de `prueba_HI2_d2.py` borra el sitio 1 una y otra vez. En cada paso:
- con a lo sumo un productor, usa el Lema L;
- si a lo sumo un productor contiene al 3, extiende con `∪ {2}` los que no contienen al 3 (Lema E, `j = 2`), salvo uno cuando ninguno contiene al 3. Queda un solo productor y usa el Lema L;
- con dos productores que contienen al 3, ninguno más y nadie más con el 1, usa el Lema G;
- si no, contesta "no sé".
Si contesta "sí", `𝓕` se dispara. Prueba: inducción con los tres lemas. Puede probar varias elecciones; cualquier rama que termine sirve.

**Control por cómputo** (`prueba_HI2_d2.py`, registro `prueba_HI2_d2.log`): 502.883 familias al azar (puras con multiplicidad `≤ 2` y libres). El procedimiento dice "sí" en 264.535. La búsqueda completa dispara las 264.535: 0 falsos "sí".
**Control de la construcción** (`prueba_HI2_d2_explicito.py`, registro `prueba_HI2_d2_explicito.log`): para 241.594 familias con "sí", el programa arma la corrida que da la prueba (levantamiento con `δ`, reemplazos del Lema E, reemplazo del Lema G) y la valida paso a paso. Vale en las 241.594. Usó el Lema L 1.196.895 veces, el Lema E 122.887 veces y el Lema G 12.655 veces (7.497 con "`δ` de más").
**Cobertura de D2**: en 67.884 pares `(patrón de grado fusionado ≤ 2, σ al azar)`, de 6 a 14 puntos, el procedimiento termina en 67.661 (99,67 %). U1+ sola cubre 61.510. U1+ no agrega casos al procedimiento.
Sobre todas las familias de P2, en cambio, el procedimiento cubre poco: con `k = 7` termina en 27.155 de 90.054 (con `k = 3`, en 7 de 8). La diferencia son los conjuntos de un elemento y las familias muy densas, que los patrones de D2 casi no producen. Registro `prueba_HI2_d2.log`.
Los casos que quedan tienen dos productores en un sitio y un consumidor que debería ir entre ellos. El menor: `{1}, {1}, {2}` con `k = 3` (crear, saltar con `{2}`, crear). Ejemplo: `{1, 4}, {1, 5}, {2, 4}` con `k = 6`. Ahí hace falta controlar el orden de la corrida vieja, y el Lema L no lo da.

### 4.4 Observación BT (sin prueba)

En patrones cuyo grafo de fusionados es un bosque, todo `σ` sirvió: 45.000 pares `(patrón, σ)` al azar y 60.000 con estrellas y el centro primero, de 7 a 10 puntos. Grado fusionado hasta 5.
Si vale, D2 y "bosque" serían dos casos de un enunciado común. El menor patrón de 6 puntos con algún `σ` inválido es un cuadrángulo tipo Fano (tres lugares de 2 pares sobre 4 puntos) con todos los demás pares privados: 48 de 720 `σ` fallan (`prueba_HI2_todo_sigma.log`). Su grafo de fusionados es `K_4`.
En las 524 clases de 6 puntos, todas las clases con grado fusionado `≤ 2` (bosques o no) admiten todo `σ`.

---

## 5. GHI es falsa

**Enunciado probado.** GHI pide, para todo grafo con un coloreo propio de aristas, un `σ` y un `ω` con `|T_s ∩ P| − |T_{s+1} ∩ P| ∈ {0, 1}` para todo `s` y todo segmento inicial `P`. Con 6 vértices es falsa.

**Contraejemplo.** Vértices `0, …, 5`. Colores:
`{01, 23}`, `{02, 13}`, `{03, 12, 45}`, `{04, 35}`, `{05, 34}`.
Faltan las aristas `14, 15, 24, 25`. Son dos `K_4` con 1-factorización, `{0,1,2,3}` y `{0,3,4,5}`. Comparten la arista `03` y el color de `03`.

**Cómputo.**
- `prueba_HI2_ghi.cpp`: recorre todos los grafos etiquetados con coloreo propio. Con 2 a 5 vértices: 2, 8, 125 y 12.350 casos, 0 sin solución. Con 6 vértices: 14.578.423 casos, 14.506.063 sin vértices aislados, **45 sin solución**. Registro `prueba_HI2_ghi.log`. Usa el proceso de partículas, que vale igual sin pedir el estado final. Cada `ω` hallado se controla con (E1).
- Un vértice aislado va último y no cambia nada. Por eso alcanza con los grafos sin aislados.
- Control independiente (`prueba_HI2_ghi_control.py`, registro `prueba_HI2_ghi_control.log`): fuerza bruta pura sobre los 720 `σ` y las 120 permutaciones de colores, (E1) por definición. Los 20 casos impresos no tienen solución. Son isomorfos entre sí. La órbita del contraejemplo bajo `S_6` tiene 45 elementos: los 45 casos son esa órbita.
- Agregar cualquiera de las 4 aristas faltantes con un color propio da solución.

Consecuencia. Una inducción que borre aristas o colores y se apoye en GHI no puede funcionar. HI sí vale para este patrón completado con privados (exhaustivo de 6 puntos).

---

## 6. Reglas para `σ`

Programa `prueba_HI2_reglas.py`, registro `prueba_HI2_reglas.log`. Para cada patrón, ¿hay algún `σ` que cumpla TP (Teorema TP de `recta-liviana/regla_INFORME.md` §5.1, con pesos iguales), U1 o U1+? Cada `σ` hallado se controla con la decisión completa.

| Patrones | Total | Con `σ` TP | Con `σ` U1 | Con `σ` U1+ | Alguna |
|---|---|---|---|---|---|
| Las 524 clases de 6 puntos, todos los `σ` | 524 | 26 | 105 | 159 | 160 |
| 7 puntos al azar, todos los `σ` | 300 | 4 | 5 | 9 | 9 |
| 1-factorizaciones al azar de `K_8`, todos los `σ` | 60 | 0 | 0 | 0 | 0 |
| 10 puntos al azar, 20.000 `σ` al azar | 40 | 0 | 0 | 0 | 0 |

Lectura. Las tres reglas son criterios suficientes para todo `k`. No sirven como regla general: en patrones densos casi nunca hay un `σ` que las cumpla.
En una 1-factorización U1 pide `T_{s+1} ⊂ T_s` en cada paso. Eso deja cada `S(u)` en un intervalo: es el Lema I.

---

## 7. Contraejemplos con estructura

`prueba_HI2_estructura.py`, registro `prueba_HI2_estructura.log`. Búsqueda completa con poda (`buscar_sigma.py`); cada solución pasa `control_F`.

| Familia | Puntos | Patrones | Con solución | Sin solución | Cortadas |
|---|---|---|---|---|---|
| duro 5 (cuadrado latino al azar de orden 5) | 11 | 30 | 30 | 0 | 0 |
| duro 7 | 15 | 4 | 4 | 0 | 0 |
| steiner `S(2,4,13)` | 13 | 3 etiquetados | 3 | 0 | 0 |
| arco de `AG(2,11)`, 10 puntos | 10 | 20 | 20 | 0 | 0 |
| arco de `AG(2,13)`, 12 puntos | 12 | 10 | 10 | 0 | 0 |
| arco del plano de Hall de orden 9, 8 puntos | 8 | 40 | 40 | 0 | 0 |
| arco del plano de Hall, 9 puntos | 9 | — | — | — | corrida cortada a los 30 minutos sin imprimir resultado; ningún caso sin solución |
| tres, 10 puntos | 10 | 20 | 20 | 0 | 0 |
| tres, 12 puntos | 12 | 15 | 15 | 0 | 0 |

Los arcos de 8 puntos del plano de Hall están en `prueba_HI2_estructura_hall8.log`. La corrida de 9 puntos casi seguro se trabó armando arcos de 9 por codicia; no lo investigué.

Familias:
- **duro `m`**: generaliza el patrón duro de 7 puntos. Un punto `0`, lados `A` y `B` de `m` puntos, 1-factorizaciones al azar de `{0} ∪ A` y `{0} ∪ B`, y un cuadrado latino al azar (en general no de grupo) entre `A` y `B`.
- **steiner**: el sistema `S(2, 4, 13)` (`PG(2,3)`). Cada recta de 4 puntos da 3 lugares de 2 pares. Lugares de rectas distintas no se pueden fusionar: dos rectas se cortan.
- **arco `q`**: arcos al azar (sin ternas colineales) de `AG(2, q)`, no cónicas; el lugar es la pendiente.
- **hall**: arcos al azar del plano de Hall de orden 9 (plano de traslación no desarguesiano), con la recta del infinito. El programa controla que es un plano afín y que su cuasicuerpo no es distributivo a izquierda.
- **tres `k`**: patrones con casi todos los lugares de 3 pares.

---

## 8. Intentos que no funcionaron

- **Reglas codiciosas** para el orden de los fusionados en la forma reducida (por máximo, mínimo, altura mínima a la derecha, suma). Todas fallan en familias de P2 que sí se disparan (`prueba_HI2_codicia.py`, `prueba_HI2_explorar.py`; cómputo de sesión sin registro guardado).
- **Lema D con una regla fija** para ubicar los lugares nuevos (al principio, al final o al medio de su hueco): falla en el 4 % al 11 % de los casos de D2 (`prueba_HI2_insercion.py`; cómputo de sesión).
- **Techo cualquiera.** P2 con una escalera de techo cualquiera en vez de `F` es falsa: 59.770 fallas en 709.149 familias. La escalera completa `F` importa.
- **Fuentes distintas.** "Cada sitio es fuente de a lo sumo un tramo" no alcanza: `{2,3}, {1,2}, {1,3}, {1,2}, {1,4}` con `k = 5` no se dispara.
- **Mínimo único.** Las alturas finales mínimas alcanzables no son únicas (67 de 399 familias chicas), así que no hay un "estado final canónico" para inducir.

## 9. Ideas sin verificar

- **Hipótesis Sep.** Para `(patrón, σ)` válido y dos lugares `c_1, c_2` sin pares de `v_1`, hay `ω` válido con un lugar de `v_1` entre ellos. Con grado fusionado `≤ 3` no falló en 5.520 casos; en patrones libres falla (36 de 831). Con D2, Sep para el sufijo es justo lo que pide el Lema D. Falta una forma que se herede (`prueba_HI2_separar.py`, cómputo de sesión).
- **Lema L con buffer de capacidad 2.** El caso que DP no cubre es un sitio con dos productores y consumidores fijos en la corrida vieja. Una inducción que controle "un consumidor entre dos productores" cerraría P2.
- **Bosques.** BT diría que con bosque de fusionados todo `σ` sirve. U1 no alcanza: con `σ` cualquiera un punto puede tener muchos fusionados hacia adelante.

## 10. Archivos

Programas y registros nuevos, todos en esta carpeta:
- `prueba_HI2_lib.py`: forma reducida (`minima`, `reducido`), generadores.
- `prueba_HI2_lemaR.py`, `prueba_HI2_lemaR.log`: Lema R.
- `prueba_HI2_u1.py`, `prueba_HI2_u1.log`: Teoremas U1 y U1+, corrida explícita de U1.
- `prueba_HI2_u1mas_explicito.py`, `prueba_HI2_u1mas_explicito.log`: corrida explícita de U1+.
- `prueba_HI2_bosque.py`, `prueba_HI2_bosque.log`: Corolario B.
- `prueba_HI2_p2.py`, `prueba_HI2_p2.log`, `prueba_HI2_p2c.py`, `prueba_HI2_p2c.log`: Conjetura P2.
- `prueba_HI2_d2.py`, `prueba_HI2_d2.log`: Teorema DP y cobertura de D2.
- `prueba_HI2_d2_explicito.py`, `prueba_HI2_d2_explicito.log`: corrida explícita de la prueba de DP.
- `prueba_HI2_todo_sigma.py`, `prueba_HI2_todo_sigma.log`: clases de 6 puntos que admiten todo `σ`.
- `prueba_HI2_ghi.cpp`, `prueba_HI2_ghi.log`: GHI exhaustivo hasta 6 vértices.
- `prueba_HI2_ghi_control.py`, `prueba_HI2_ghi_control.log`: control por fuerza bruta del contraejemplo.
- `prueba_HI2_reglas.py`, `prueba_HI2_reglas.log`: reglas TP, U1, U1+.
- `prueba_HI2_estructura.py`, `prueba_HI2_estructura_correr.sh`, `prueba_HI2_estructura.log`, `prueba_HI2_estructura_hall8.log`: familias con estructura.
- `prueba_HI2_registros_correr.sh`: corre los registros por la cola.
- De exploración, sin registro: `prueba_HI2_explorar.py`, `prueba_HI2_codicia.py`, `prueba_HI2_insercion.py`, `prueba_HI2_separar.py`.

Cómo correr:
```
python3 prueba_HI2_lemaR.py 5 0 1 exhaustivo      # Lema R, 5 puntos, todos los patrones y sigma; segundos
python3 prueba_HI2_u1.py 200 7                     # U1, U1+ y cobertura; por la cola
python3 prueba_HI2_d2.py 120 4                     # Teorema DP: control y cobertura de D2
python3 prueba_HI2_d2_explicito.py 100 2           # Teorema DP: corrida de la prueba, validada
python3 prueba_HI2_p2.py 600 5                     # evidencia para P2; por la cola
g++ -O2 -o prueba_HI2_ghi.bin prueba_HI2_ghi.cpp && ./prueba_HI2_ghi.bin 6    # GHI, 6 vertices; 1 minuto
python3 prueba_HI2_ghi_control.py                  # control del contraejemplo de GHI
sh prueba_HI2_estructura_correr.sh                 # familias con estructura; por la cola
```
