# Revisión adversarial del Lema de inserción (`RESULTADO.md`, §1 a §4)

Fecha: 3 de diciembre de 2026.
Revisión hecha por una IA. Ningún humano revisó este texto.
Documento revisado: `RESULTADO.md` de esta carpeta. Referencia: `H4R` = `avances-2026-11-30/herramientas/RESULTADO_4.md`.
No leí ni usé los `.py` de esta carpeta. Mis programas empiezan con `revision_`.

## Ítem 1. Hechos 1, 2 y 3

**Veredicto: correcto.**

Hecho 1.
- En la etapa `s`, cada posición lleva a lo sumo una ficha. Dos rectas distintas por `r_s` tienen posiciones distintas.
- En `pos_s(t)` está solo `r_t`. La ficha que muere, `r_{s+1}`, está en `pos_s(s+1) ≠ pos_s(t)`.
- `r_t` se va: `pos(r_{s+1}, r_t) ≠ pos(r_s, r_t)`, porque son dos rectas distintas por `r_t`.
- La hipótesis excluye que llegue otra ficha. Entonces el salto de `D` en esa posición es `+a(r_t)`.
- La igualdad `D_s(P) = D_s(S) + a(r_t)` vale. Usa `(F)` en `P`. El enunciado lo da por supuesto.

Hecho 2.
- Si `t'' = t`, las rectas `{r_s, r_t}` y `{r_{s+1}, r_t}` comparten `r_t`. No tienen la misma posición.
- Luego `s, s+1, t, t''` son distintos y hay fusión. La consecuencia sobre `(NA)` vale.

Hecho 3.
- Ninguna ficha llega a `d_s = pos(r_s, r_{s+1})`: toda recta `{r_{s+1}, x}` comparte `r_{s+1}` con ella.
- `(F)` en `S ∪ {d_s}` da `D_s(S) ≤ 0`. `(F)` en `S` da `D_s(S) ≥ 0`. Correcto.

Comprobación numérica: ver la sección de cuentas al final.

Detalle de redacción (menor). La frase de §2 "Sin fusiones, toda solución es insertable (Hecho 1)" usa también el Hecho 2. Sin fusiones, ninguna ficha llega a un ancla.

## Ítem 2. Construcción del Lema INS

**Veredicto: correcto salvo detalles de redacción.**

- Posiciones nuevas distintas entre sí: las rectas `{e, x}` son rectas distintas por `e`. Correcto.
- Distintas de las viejas: es la definición de privado. Con posición general, una recta `{e, x}` y una recta `{x, y}` comparten `x` y nunca coinciden en posición. Privado equivale a "ninguna `f_x` es posición de una recta de `R'`".
- La privacidad es hereditaria: si `e` es privado en `R`, lo es en todo `R'' ⊆ R` que lo contenga. Esto importa en el Corolario (ítem 5).
- Anclas vecinas en `ω'`: cada posición vieja recibe a lo sumo una `f` delante. Queda `… f_1, A_1, f_2, A_2 …`. No hay ambigüedad.
- `f_x` que ya era punto libre de `L` en `ω'`: "sacalas de ω'" lo resuelve. Un punto libre no aparece en `D'`. Sacarlo no cambia `(F)` ni `(NA)` de `(σ', ω')`.
- `f_x` fantasma: no estaba en `ω'`. La instrucción "sacalas" es vacía para ella. Correcto.
- `j = n`: no hay `t > j`. `ω = (B, ω')`. Coincide con el Lema de absorción de `H4R`.
- `n = 1`: `σ = (r_1, e)`, `ω = (f_{r_1}, ω')`. La única transición da `D(P) = a(e)[f_{r_1} ∈ P]`. Correcto.

Detalles de redacción.
- Conviene decir que `ω'` restringido a las posiciones viejas no cambia al sacar las `f_x` libres.
- Conviene escribir la propiedad que usa todo el resto: el sucesor inmediato de cada `f_{r_t}` (`t > j`) es su ancla, una posición vieja.

## Ítem 3. (T1) a (T4)

**Veredicto: correcto salvo detalles de redacción.**

Lista de etapas de `σ`. Las etapas `r_i` con `i ≤ j` son las de `σ'` más la ficha `e` en `f_{r_i}`. La etapa `e` tiene cada `r_t` (`t > j`) en `f_{r_t}`. Las etapas `r_i` con `i > j` son las de `σ'`. Las transiciones son `j − 1` de tipo (T1), una (T2), una (T3) y `n − j − 1` de tipo (T4). Están todas.

(T1). `P ∩ viejas` es un segmento inicial de `ω'`: `ω` restringido a las viejas es `ω'`. En las etapas `i` e `i+1 ≤ j`, las `f_{r_t}` con `t > j` no llevan fichas. La única ficha nueva es `e`, en `B`. La fórmula es `D(P) = D'_i(P ∩ viejas) + a(e)([f_{r_i} ∈ P] − [f_{r_{i+1}} ∈ P])`. El segundo término vale `a(e)` solo si `P` termina en `f_{r_i}`. Entonces `P ⊂ B` y `D'_i(∅) = 0`. (I1) con `i + 1 ∈ [2, j]` da la cota. Correcto.

(T2). `D(P) = a(e)[f_{r_j} ∈ P] + Σ_{t>j} a(r_t)([anc_t ∈ P] − [f_{r_t} ∈ P])`. Como `f_{r_t}` va justo antes de `anc_t`, cada término vale `−a(r_t)` si `P` termina en `f_{r_t}` y `0` si no. `P` termina en una sola posición: a lo sumo un término es no nulo. Correcto. (I2) da `D ≥ 0`.

(T3). Comparo término a término con la transición `r_j → r_{j+1}` de `σ'`. Las posiciones de la etapa `r_{j+1}` son viejas e iguales en los dos casos. La diferencia es `Σ_{t ≥ j+1} a(r_t)([f_{r_t} ∈ P] − [anc_t ∈ P])`. Cada término vale `a(r_t)` justo cuando `P` termina en `f_{r_t}`. El término `t = j + 1` está incluido, porque `r_{j+1}` es ficha en la etapa `e`. La fórmula es correcta.
- Si `P` termina en `f_{r_t}`, entonces `P ∩ viejas` son las viejas anteriores a `f_{r_t}`. Como nada viejo queda entre `f_{r_t}` y `anc_t`, es `S_j(t)` de `σ'`. Correcto.
- `t > j + 1`: la cota es exactamente `(NA)` de `σ'` en el hueco `j`. `t = j + 1`: `anc_{j+1} = d'_j`, y el Hecho 3 da `D = a(r_{j+1})`. Correcto.

(T4). En las etapas `r_i` con `i > j`, `e` ya murió. Las posiciones nuevas no llevan fichas. Correcto.

Detalles de redacción.
- (T3) dice "Si `P` no termina en una posición nueva, `D(P) = D'_j(P)`". La división correcta es otra: "si `P` no termina en ninguna `f_{r_t}` con `t ≥ j + 1`". Si `P` termina dentro de `B`, también vale `D = D'_j(∅) = 0`. El texto no nombra ese caso, pero la fórmula lo cubre.
- (T3) no escribe por qué `P ∩ viejas = S_j(t)`. Falta la frase "entre `f_{r_t}` y su ancla no hay posiciones viejas".
- La notación `D'_j(P)` aplica `D'` a un segmento de `ω`. Debería ser `D'_j(P ∩ viejas)`.

Las tres hipótesis son necesarias para esta construcción. Con pesos concretos, violar una sola rompe `(F)` en el 100 % de mis casos (ver cuentas). Es lo esperable: (T1), (T2) y (T3) alcanzan exactamente la cota de cada hipótesis.

## Ítem 4. Segunda prueba: "sigue insertable"

**Veredicto: correcto salvo detalles de redacción.**

Huecos de `σ` (largo `n + 1`): `1, …, n`. La prueba cubre `1..j−1`, `j`, `j+1` y `j+2..n`. No falta ninguno. El último hueco no tiene fichas.

- Hueco `(r_i, r_{i+1})`, `i < j`. Fichas: las viejas `t > i + 1` y `e`. Para una vieja, `S_i(t)` contiene todo `B` y el término de `e` se anula. Las `f` intercaladas no llevan fichas. Para `e`: ancla `f_{r_i}`, segmento sin fichas, condición `a(e) ≤ a(r_{i+1})` = (I1). Correcto.
- Hueco `(r_j, e)`. Fichas: todas las `r_t` con `t > j`, incluida `r_{j+1}`. El segmento anterior a `anc_t` termina en `f_{r_t}`. `D = a(e) − a(r_t)`. Condición `a(e) ≤ a(e)`. Correcto.
- Hueco `(e, r_{j+1})`. Fichas `t > j + 1`, ancla `f_{r_t}`. La ficha `r_{j+1}` muere: no necesita `(NA)`. Su ancla `f_{r_{j+1}}` solo se usa en (T3).
- Hueco `(r_i, r_{i+1})`, `i > j`. Igual al de `σ'`. Correcto.

Detalle de redacción en el hueco `(e, r_{j+1})`. La frase "el segmento anterior no termina en una posición nueva" es **falsa en general**.
- Si `anc_t` es la primera posición vieja de `ω'`, el segmento anterior a `f_{r_t}` es `B`. Termina en `f_{r_j}`, que es nueva.
- Lo que vale, y lo que se usa: el segmento no termina en ninguna `f_{r_{t'}}` con `t' ≥ j + 1`. El sucesor de cada `f_{r_{t'}}` es su ancla vieja, así que ninguna `f_{r_{t'}}` precede a otra `f_{r_t}`.
- Con esa frase la conclusión `D = D'_j(S_j(t))` vale. Si el segmento es `B`, ambos lados valen `0`.
- Mi prueba E encontró `21.779` casos con `f_{r_t}` precedida por `B`. Ninguna falla.

## Ítem 5. Corolario de rango

**Veredicto: correcto salvo detalles de redacción.**

- (I1) y (I2) valen por la elección de `j`. Las desigualdades son débiles: con empates, `e` puede ir a cualquier lado del bloque de pesos iguales.
- Si `e` es más pesado que todos los `r_i` con `i ≥ 2`, `j = 1`. (I1) es vacía. `e` pasa a ser el segundo punto. Correcto.
- (I3) vale porque `(σ', ω')` es insertable en todos los huecos.
- La forma "primer punto libre, resto decreciente" se conserva. `e` nunca va primero.
- Repetición: la segunda parte del Lema INS da insertable otra vez. Cada punto de `Q` es privado en todo subconjunto que lo contenga. La inducción funciona en cualquier orden.
- Cámaras. La construcción depende solo de `j`, y `j` depende solo del orden de los pesos. Fijado un orden total de `C ∪ Q`, la fila final es fija. Para cada peso de la cámara cerrada de ese orden valen (I1), (I2), (I3). Luego la fila vale en toda la cámara. Lo comprobé en forma simbólica (Lema de cámara): `20.001` casos, `0` fallas.

Detalles de redacción.
- "El orden en que se insertan no importa para la validez" está bien, pero falta la frase sobre privacidad hereditaria.
- La fila final **sí depende** del orden de inserción. En `4.559` de mis núcleos, tres órdenes distintos dieron `ω` distintos. Conviene decirlo para que nadie compare filas esperando unicidad.
- El Corolario trabaja con pesos concretos. La validez en cámara es una observación adicional. Conviene escribirla, porque NUC la necesita para usar tablas por cámara.
- "Sale el Teorema T" (línea 126): sale **un** orden válido sin fusiones, no el `ω` de `H4R`. Conviene decir "sale una versión del Teorema T".

## Ítem 6. Teorema G1

**Veredicto: correcto salvo detalles de redacción.**

Verifiqué a mano los 15 valores. Con `ω' = (u_{ps}, u_{qs}, A, u_{qr}, u_{pr})`:
- `p → q`: `a(s), 0, a(q), a(q) − a(r), a(q)`.
- `q → r`: `0, a(s), 0, a(r), a(r)`.
- `r → s`: `0, 0, a(s), a(s), a(s)`.

Coinciden con el texto. Con pesos `(q, r, s) = (9, 5, 2)` el programa da `[2, 0, 9, 4, 9]`, `[0, 2, 0, 5, 5]`, `[0, 0, 2, 2, 2]`. `a(p)` no aparece: `p` nunca es ficha.

`(NA)` en el núcleo, cuenta directa (no solo por Hecho 2):
- Hueco `(p, q)`: ficha `r`, `D(S) + a(r) = a(q) − a(r) + a(r) = a(q)`. Ficha `s`, `0 + a(s) ≤ a(q)`.
- Hueco `(q, r)`: ficha `s`, `0 + a(s) ≤ a(r)`.
- Hueco `(r, s)`: sin fichas.

El argumento del texto por Hecho 2 también es correcto.

Nombres. "`q` el más pesado, `p` su pareja, `a(r) ≥ a(s)`" siempre se puede elegir. Con empates, cualquier elección sirve. Cubre todo vector de pesos. Los privados más pesados que `q` entran con `j = 1`, después de `p`.

Casos borde.
- Si las rectas `{p, q}` y `{r, s}` no se cortan en un punto de `N ∩ L`, sus posiciones son fantasmas distintos. No hay fusión: es el Teorema T.
- Los `u` siempre existen: son puntos de `L` o fantasmas. Si no son puntos de `L`, la prueba no cambia.
- `u_{ps}` y `u_{qr}` son rectas disjuntas. Si coincidieran, habría una segunda fusión. El enunciado lo excluye.

Detalle de redacción **que hay que corregir en el enunciado**. "Exactamente una fusión: las rectas `{p, q}` y `{r, s}`" debe decir "y ninguna otra recta de `R` pasa por `A`". Con una fusión triple `{p,q},{r,s},{x,y}`, `x` e `y` no son privados y la prueba no aplica. El texto lo da a entender, pero la definición de fusión de §1 admite "dos o más" rectas.

Control: `3.000` instancias de G1 con `4 ≤ |R| ≤ 12`, empates frecuentes, puntos libres y chequeo directo del Lema 4 con pesos de `L` al azar. `0` fallas.

## Ítem 7. Teorema NUC

**Veredicto: hueco de redacción, reparable.** No es un error matemático.

- La hipótesis pide una fila para **cada** orden de los pesos de `C`. Las tablas de §5 dan una fila por órbita del grupo de automorfismos. Falta el lema de transporte: si `φ` permuta `C` y preserva el patrón de fusiones, `(φσ, φω)` cumple `(F)` y `(NA)` en la cámara imagen. La prueba es una línea: `(F)` y `(NA)` solo leen qué pares comparten posición. Hay que escribirlo.
- Empates: hay que decir "cámara cerrada" y fijar un orden estricto que refine los pesos, como en `H4R` §4. Con eso los empates no dan problema.
- "Válida en toda la cámara" debe aclarar que el peso del primer punto queda libre. La cámara es el orden de los demás.
- Debe decir que `C` contiene todos los puntos que están en alguna fusión. Si no, `Q` tendría puntos no privados.
- La lista de núcleos con a lo sumo 2 fusiones de dos rectas es completa. La reconstruí: cada fusión es un emparejamiento de 2 aristas; la unión tiene grado `≤ 2` y alterna colores. Salen el 4-ciclo, el camino de 4 aristas, camino de 3 + arista, dos caminos de 2, camino de 2 + dos aristas, y cuatro aristas disjuntas. Son las 6 filas de dos fusiones de la tabla.
- La Conjetura G incluye fusiones de tres rectas combinadas con otra fusión. NUC no las cubre sin núcleos nuevos. El documento lo admite en §5.

## Ítem 8. Coherencia con el Lema de fichas

**Veredicto: correcto.**

- `ω` es un orden total de todas las posiciones de `N`: viejas, nuevas, fantasmas y puntos libres. Los puntos libres no aparecen en `D`.
- La pila del Lema de fichas borra solo `R` y deja `L` intacta. La inserción no cambia eso.
- `(F)` no contiene pesos de `L` ni `a(r_1)`. Vale para todo `|L|`.
- Chequeo directo del Lema 4 (cortes entre etapas, con pesos de `L` al azar): `0` fallas en `1.500 + 59.223 + 63.575 + 3.000` instancias.

## Cuentas

Programas: `revision_ins.py` (definiciones, chequeo numérico de `(F)` y `(NA)`, búsqueda de `ω`, construcción INS, Lema 4), `revision_pruebas.py` (pruebas numéricas) y `revision_camara.py` (pruebas simbólicas).
Configuraciones combinatorias al azar: `4 ≤ |R'| ≤ 7`, 0, 1 o 2 fusiones de dos rectas, a veces una fusión triple; posiciones de `L` o fantasmas; puntos libres; `f_x` que reusan puntos libres.

| Prueba | Casos | Fallas |
|---|---:|---:|
| A. Hipótesis verdaderas, una inserción (semilla 1 / 2) | 1.500 / 1.500 | 0 / 0 |
| A. de ellos con `j = 1` / `j = n` (semilla 1) | 368 / 271 | 0 |
| B. Solo (I1) violada | 400 + 400 | `(F)` falla en todos |
| B. Solo (I2) violada | 400 + 400 | `(F)` falla en todos; `(NA)` en ninguno |
| B. Solo (I3) violada | 326 + 288 | `(F)` falla en todos |
| C. Hecho 3 / Hecho 1 | 390.719 / 581.566 | 0 / 0 |
| D. 1 a 5 privados, orden al azar, Lema 4 | 59.223 | 0 |
| E. Hueco `(e, r_{j+1})` con `f_{r_t}` precedida por `B` | 21.779 | 0 |
| G1 numérico con Lema 4 | 3.000 | 0 |
| Herencia de cámara, simbólico | 20.001 | 0 |

Contraejemplos de la parte B (reproducibles con la semilla 1). Ejemplo de (I3) violada: `σ' = (4, 0, 2, 5, 1, 3)`, una fusión `{1,4} = {0,2}`, pesos `a = {0:5, 1:2, 2:3, 3:1, 4:3, 5:2, 6:6}`, `e = 6`, `j = 1`. `(F)` falla en la transición `e → r_2` con `D = 7 > 5`. Muestra que (I3) es necesaria.

## Veredicto global

Lema INS, Corolario de rango y Teorema G1: **correctos**. No encontré contraejemplos. Hay detalles de redacción, listados arriba.
Teorema NUC: correcto como implicación, con un hueco de redacción reparable: el transporte por automorfismos y la convención de empates.
