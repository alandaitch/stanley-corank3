# Revisión del Lema de transporte, del Teorema NUC y de la fila G2

Fecha: 3 de diciembre de 2026.
Revisión hecha por una IA. Ningún humano revisó este texto.
Objeto: `RESULTADO.md` de esta carpeta, §4 y fila G2 de §0. Referencia: §2 de `H4R` (Lema de fichas).
Tomé como probados los Hechos 1 a 3, el Lema INS, el Corolario de rango (con "Cámaras") y el Teorema G1.
No leí los `.py`. Usé un script propio de 20 líneas para la enumeración de la pregunta 3.

---

## Pregunta 1. Lema de transporte

**Etiqueta: correcto salvo detalles de redacción.**

**Biyección de posiciones.**
- Las posiciones del núcleo son las de las rectas `{x, y}` con `x, y ∈ C`.
- Dos rectas distintas comparten posición sii comparten un punto de `L`. Eso es estar en un mismo grupo de fusión. Un fantasma es propio de una sola recta.
- `g` permuta los pares de `C`. Si `g` lleva cada grupo dentro de un grupo, es inyectiva sobre grupos. Hay finitos grupos: es biyectiva sobre grupos.
- Luego `g` lleva pares no fusionados a pares no fusionados.
- Entonces `pos(x, y) = pos(x', y')` sii `pos(gx, gy) = pos(gx', gy')`. La biyección está bien definida.
- Que una posición sea un punto de `L` o un fantasma no importa. `(F)` y `(NA)` solo ven la igualdad de posiciones. Esto es la consecuencia "intersección ausente = fantasma" del Lema de fichas.
- Los puntos libres de `L` y las posiciones de rectas con puntos de `Q` no están en el `ω` del núcleo. El lema no las necesita. Entran después: los puntos libres en cualquier lugar (Lema de fichas), las posiciones de `Q` por el Lema INS.

**Identidad de `D_s`.**
- `(gσ)_t = g r_t`. La ficha `t` de `gσ` en la etapa `s` está en `pos(g r_s, g r_t) = g·pos_s(t)`.
- `gω` es `ω` con cada entrada cambiada por su imagen. Luego `P` es segmento inicial de `ω` sii `gP` es segmento inicial de `gω`.
- Con `a'(gx) = a(x)`, cada término coincide. Los índices `s`, `s + 1` y el corte `t > s`, `t > s + 1` son los mismos.
- El lado derecho de `(F)` es `a'(g r_{s+1}) = a(r_{s+1})`.

**(NA).** El ancla de la ficha `g r_t` en el hueco `s` es `g·pos_s(t)`. El segmento anterior en `gω` es `g S_s(t)`. Se transporta.

**Cámaras.** Si `a(o_1) ≥ … ≥ a(o_k)`, entonces `a'(g o_1) ≥ … ≥ a'(g o_k)`. La correspondencia `a ↦ a'` es biyectiva entre las dos cámaras cerradas.
La validez de las filas es en el conjunto `a(r_2) ≥ … ≥ a(r_k) ≥ 0` con `a(r_1)` libre, que es más grande que la cámara de `o`. Ese conjunto también se transporta.

**Forma.** `σ = (r_1, o ∖ r_1)` da `gσ = (g r_1, g·o ∖ g r_1)`. La forma "primer punto libre, resto decreciente" se conserva.

**Detalles de redacción.**
- R1. Escribí que `g` lleva grupos a grupos y por eso pares no fusionados a pares no fusionados.
- R2. Enunciá el lema para un **isomorfismo** `g : C → C'` entre núcleos, no solo para un automorfismo. En G2 el `C` real es una copia de un núcleo de la tabla, con otras etiquetas. La prueba es la misma.
- R3. Decí que la validez es en el conjunto con `a(r_1)` libre, no solo en la cámara de `o`.
- R4. Aclará que `ω` ordena solo las posiciones del núcleo, y dónde entran las demás.

---

## Pregunta 2. Teorema NUC

**Etiqueta: correcto salvo detalles de redacción.** La prueba de 2 líneas es completa una vez escritos los pasos de abajo.

**(i) Empates.** Sea `o` un orden estricto que refina los pesos de `C`. Los pesos reales cumplen `a(o_1) ≥ … ≥ a(o_k)`. Están en la cámara cerrada de `o`. La fila de `o` vale ahí, porque vale en toda la cámara cerrada. Correcto.

**(ii) Dirección.** Sea `h` un automorfismo con `h·o = o*`, y `o*` en la tabla. Transportá con `g = h^{-1}`. La fila de `o*` va a una fila válida en la cámara de `h^{-1}·o* = o`. Es coherente porque el grupo es cerrado por inversos. El texto dice "trae la fila de vuelta" sin nombrar `g = h^{-1}`. Detalle de redacción.

**(iii) Corolario de rango.** Pide `(σ', ω')` insertable con `a(r_2) ≥ … ≥ a(r_n)` para los pesos concretos.
- La fila transportada tiene la forma `(g r_1*, resto en el orden o)`.
- Los pesos concretos están en la cámara cerrada de `o`. Luego el resto es decreciente.
- La fila es insertable para esos pesos: `(F)` y `(NA)` valen en toda la cámara.
- El Corolario conserva la forma. Cada inserción deja una fila de la forma pedida para la siguiente.
- `a(r_1)` no entra en (I1). El peso de un punto de `Q` frente a `r_1` es indiferente. Correcto.

**(iv) Privacidad.** "Privado" es respecto de `R = C ∪ Q`. Un punto `e` es privado sii no está en ninguna recta fusionada: es la definición de §1 reescrita. Luego "ningún punto de `Q` está en una recta fusionada" equivale a "todo punto de `Q` es privado". La privacidad se hereda a los subconjuntos (Corolario, "Repetición"). Correcto.
Además, como `Q` es privado, el patrón de fusiones de `C` dentro de `N` es el del núcleo abstracto. Ninguna recta con un punto de `Q` cae en una posición de `C`. Conviene escribirlo.

**(v) Casos de borde.**
- `C` con puntos fuera de toda fusión: NUC lo permite si hay tabla para ese `C` (ejemplo: `paralelogramo` más un privado). Para G2 basta tomar `C` = puntos fusionados.
- `C` vacío: NUC no se aplica. Una fila necesita `r_1`. El caso sin fusiones necesita otra base (ver pregunta 4).
- `|R|` menor que el núcleo: imposible si `C ⊆ R`. Con `|R| ≤ 3` no hay fusiones: una fusión pide dos pares disjuntos, cuatro puntos.

**Detalles de redacción.**
- R5. Nombrá `g = h^{-1}`.
- R6. Pedí `C ≠ ∅` en el enunciado.
- R7. Decí que las posiciones libres de `L` van en cualquier lugar de `ω`, y que `|L|` es arbitrario por el Lema de fichas. El enunciado dice "todo peso y todo `|Q|`". Omite "todo `|L|`".
- R8. Decí que el patrón de `C` en `N` no depende de `Q`.

---

## Pregunta 3. Lista de núcleos

**Etiqueta: correcto.**

**Una recta en las dos fusiones.** Imposible. Una recta tiene una sola posición. Si está en las dos, las dos fusiones están en el mismo punto de `L`. Eso es una sola fusión de 3 o 4 rectas, excluida.
**Misma posición.** Por lo mismo, las dos fusiones tienen posiciones distintas. Las cuatro rectas son distintas.
**Pares de una fusión.** Son disjuntos. Dos rectas por un mismo punto de `R` se cortan solo en ese punto. No comparten un punto de `L`.
**Realizabilidad como matroide.** Las rectas de 3 puntos son `{x, y, p}`. Dos de ellas comparten a lo sumo un punto, porque los pares son distintos. Todos los patrones dan una matroide simple de rango 3.

**Enumeración propia.** Sea `A = {A_1, A_2}`, `B = {B_1, B_2}` y `M_ij = |A_i ∩ B_j| ∈ {0, 1}`. El número de puntos es `8 − ΣM`.
- `ΣM = 4`: `B_1 = {0, 2}`, `B_2 = {1, 3}`. **paralelogramo**.
- `ΣM = 3`: un solo cero; todas las matrices son equivalentes. **n5** `01|23, 02|14`.
- `ΣM = 2`, unos en una misma fila o columna: **n6a** `01|23, 02|45`. Fila y columna se cambian al intercambiar las fusiones.
- `ΣM = 2`, unos en diagonal: **n6b** `01|23, 04|25`.
- `ΣM = 1`: **n7** `01|23, 04|56`.
- `ΣM = 0`: **d8** `01|23, 45|67`.

Para cada matriz la realización es única salvo isomorfismo.
El script propio recorrió todos los pares `B_1, B_2` sobre 8 puntos y redujo por permutaciones. Da 6 clases. Sus formas canónicas son exactamente las 6 de la tabla de §4.
Coherencia con `|G| × órbitas = k!`: `|Aut|` vale 8, 8, 2, 4, 4, 8, 128 para `una`, `paralelogramo`, `n5`, `n6a`, `n6b`, `n7`, `d8`. Lo comprobé a mano para `una`, `n7` y `d8`.
La lista completa es: sin fusiones, `una`, y los seis. La tabla de §4 omite el caso sin fusiones. Es correcto omitirlo de una tabla de núcleos, pero G2 debe cubrirlo aparte.

---

## Pregunta 4. Teorema G2

**Etiqueta: hueco (de redacción, no matemático).** La conclusión es verdadera con lo probado. Falta escribir la prueba de G2. §0 la atribuye solo a "INS y NUC, más las tablas", y eso no cubre todos los casos.

**Prueba que debería figurar.** Sea `C` el conjunto de puntos de `R` que están en alguna recta fusionada, y `Q = R ∖ C`.
- Todo punto de `Q` es privado (pregunta 2, iv).
- **Sin fusiones** (`C = ∅`, incluye todo `|R| ≤ 3`): Teorema T de `H4R` §3, para todo `|R| ≥ 1`. NUC no sirve: no hay núcleo de partida. La alternativa de §2 ("empezar con dos puntos") necesita `|R| ≥ 2`; con `|R| = 1` la condición `(F)` es vacía. El Teorema T cubre los dos casos.
- **Una fusión**: `C ≅ una`. Teorema G1, o NUC con la tabla de `una`.
- **Dos fusiones**: `C` es isomorfo a uno de los seis núcleos (pregunta 3). NUC con la tabla de ese núcleo, transportada por el isomorfismo (R2).

**Lema de fichas.** Lo usa bien.
- `(F)` no contiene pesos de `L` ni `a(r_1)`. Vale para todo `|L|` y todo peso de `L`.
- Los puntos libres de `L` van en cualquier lugar de `ω`.
- Una intersección ausente se trata como fantasma. Las posiciones `f_x` de INS pueden ser fantasmas o puntos libres de `L`. No cambia nada.
- La conclusión es una pila anidada en 1 eje con `(P1)`. Es la Conjetura A literal en la forma de `H4R`.

**Dependencias de G2.** Teorema T, Teorema G1 (o la tabla de `una`), Lema INS y Corolario de rango, Lema de transporte, Teorema NUC, las seis tablas de §5, el Lema de fichas. Las tablas son cómputo exacto verificado por un programa independiente. No es una prueba sin computadora.

**Reparación.** Agregá a §4 un párrafo "Teorema G2" con enunciado y la prueba por casos de arriba. Corregí la fila G2 de §0: "Probado: Teorema T (sin fusiones), G1 (una fusión), INS, NUC y las tablas de §5 (dos fusiones)".

---

## Pregunta 5. Afirmaciones más fuertes que lo probado

**Etiqueta: hueco (de redacción).** No hallé una afirmación falsa. Hallé estas imprecisiones.

1. §0, fila G2: "**Probado**: INS y NUC, más las tablas de §5". Falta el Teorema T para el caso sin fusiones. G2 no tiene prueba escrita en el cuerpo del texto. Ver pregunta 4.
2. §0, fila NUC: "alcanza una fila insertable por órbita de órdenes". El enunciado de §4 omite `C ≠ ∅` y "todo `|L|`". Menor.
3. §8: "Las tres hipótesis son necesarias para la construcción: violar una sola rompe `(F)` en todos sus casos (`800`, `800` y `614`)." Es evidencia por muestreo, no una prueba de necesidad. "En todos sus casos" con `614` no dice de cuántos casos. Proponé: "en las pruebas al azar, violar una sola hipótesis rompió `(F)` en `800`, `800` y `614` casos de los probados".
4. Fuera de §0 y §8, una inconsistencia: §0, fila EV, dice "`|R| ≤ 13`"; §6 dice "`|R| ≤ 12`". Con `d8` más 5 privados, `|R| = 13`. §6 está mal.
5. Fuera de §0 y §8: §5 dice "`|G| ×` órbitas `= k!`" como control de cobertura. Esa igualdad sola no prueba un representante por órbita: falta que las filas estén en órbitas distintas. Los datos del encargo dicen que el programa independiente lo verificó. Escribilo así en §5.
6. §0, "Lectura corta": "Con INS, la conjetura queda reducida a una lista finita de núcleos." Es verdadero como reducción. Para la Conjetura G completa, con fusiones de tres rectas, la lista finita no está resuelta (§9). Conviene decirlo en la misma línea.

---

## Resumen

| Pregunta | Etiqueta |
|---|---|
| 1. Lema de transporte | correcto salvo detalles de redacción |
| 2. Teorema NUC | correcto salvo detalles de redacción |
| 3. Lista de núcleos | correcto |
| 4. Teorema G2 | hueco de redacción: falta la prueba escrita y el caso sin fusiones (Teorema T) |
| 5. Afirmaciones de §0 y §8 | hueco de redacción: fila G2, frase de necesidad en §8, `|R| ≤ 12` en §6 |

No hallé errores matemáticos ni contraejemplos.
