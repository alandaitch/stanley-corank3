# Anfitriones con varios tipos de pareja

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

Los exteriores están en posición general. Escribimos `m_B` para la multiplicidad exterior de un peso B y ordenamos los pivotes por peso decreciente. Extendemos el [teorema por tipos de pareja](RESULTADO.md).

## Marcas comunes por menor peso

**Proposición.** Supongamos que todas las parejas alojadas por un mismo anfitrión tienen el mismo menor peso B. Para cada B, si la unión de los anfitriones de tipos `A,B` con `A>B` tiene a lo sumo `m_B` elementos, vale Stanley. Se admiten parejas BB en cualquiera de esos anfitriones. También se pueden combinar distintos recursos para distintos bloques B: donde vale la hipótesis de un solo tipo de [RESULTADO](RESULTADO.md), se puede usar directamente su tabla.

Ordená los bloques de menor peso B de menor a mayor. Dentro de B marcá todas las columnas que alojan un tipo `A,B` con `A>B` y completá a `m_B` marcas con lugares nulos. Armá la tabla de B con esa fila prescrita y las cargas BB. En cada fila de cualquier grupo de pivotes de peso superior poné una ficha B por marca. Para cada A, asigná las fusiones de tipo `A,B` de cada anfitrión a otras tantas filas del grupo A, a lo sumo una por fila. Es posible porque su cuota por anfitrión es a lo sumo `m_A`. Dejá suelta cada ficha restante, como `[g,B]` en una marca de base g. Esta regla conserva también las cuotas de las parejas sin anfitrión.

Entre dos filas previas al grupo B, todos los bordes de columna del bloque B coinciden. Si un corte inferior abre una marca que estaba fusionada arriba, el final de esa marca le da un testigo con exceso B. La ventana pesa al menos B. Si las dos filas abren, el mismo corte coincide. El último pivote anterior a B es un refinamiento de la fila prescrita y conserva sus testigos para empezar las filas BB. Dentro del grupo B se usa el entrelazado de su tabla. En la transición global solo el bloque del peso del pivote siguiente pierde una ficha, de esa masa. Los bloques de menor peso conservan sus masas, y los de mayor peso ya no contienen fichas. Por tanto los testigos locales son también testigos globales. La corrección de Tutte por peso de base y tipo de pareja cierra el argumento. ∎

## Repartir anfitriones por peso de base

La geometría original puede alojar parejas de menores pesos distintos en un mismo anfitrión. Para cada peso g de L, sean `n_g` su multiplicidad, `M_(g,A,B)` el número de parejas alojadas de tipo `A,B` con `A>B`, y `Q_(g,B)` las de tipo BB. Definí

```
r_(g,B) = max_(A>B) ceil(M_(g,A,B)/m_A),
s_(g,B) = max(r_(g,B), ceil(Q_(g,B)/floor(m_B/2))).
```

El máximo vacío y el cociente de cuota cero por capacidad cero valen cero. Si `Σ_B s_(g,B)≤n_g` para cada g y `Σ_g r_(g,B)≤m_B` para cada B, también vale Stanley. Reservá `s_(g,B)` anfitriones de base g para el bloque B. Dentro de ellos elegí `r_(g,B)` marcas. Para cada A repartí sus `M_(g,A,B)` fusiones con capacidad `m_A` por marca. Repartí las `Q_(g,B)` fusiones ordinarias entre las `s_(g,B)` columnas, con capacidad `⌊m_B/2⌋` por columna. Los dos repartos son independientes: usan grupos de pivotes distintos. Las columnas sobrantes quedan sin ficha. La identidad de Tutte conserva el vector h porque las parejas preservan simultáneamente su tipo y su peso de base. Se aplica la primera proposición. ∎

## Columnas saturadas y columnas de un solo tipo

Se puede mezclar el recurso de marcas comunes con el de un solo tipo dentro del mismo bloque B. Supongamos que cada anfitrión que mezcla tipos en ese bloque aloja `m_A` parejas `A,B` para **cada** peso superior `A>B`. Esas columnas pueden alojar además parejas BB. Las restantes columnas alojan un solo tipo. Vale Stanley aunque el número total de anfitriones mixtos supere `m_B`.

Cada columna saturada lleva exactamente una ficha fusionada B en cada fila anterior al grupo B. Sea s la cantidad de saturadas. En el último grupo que precede a B, repartí cíclicamente las `m_A(m_B−s)` fichas restantes en sus columnas propias y nulas. Las `m_B−s` columnas privadas activas en la última fila de ese grupo, junto con las s saturadas, son las marcas prescritas de la tabla BB. Las marcas privadas tienen carga BB cero, por lo que se puede conservar el orden relativo que les dio el reparto cíclico, renombrándolas en las posiciones de carga cero de la tabla. Las demás columnas privadas de ese grupo se insertan entre sus marcas conservando su orden. Las saturadas se mantienen en las posiciones de la tabla BB; no intervienen en el ciclo privado.

Para incorporar hacia arriba cada grupo A, mirá las posiciones privadas activas de la primera fila inferior que ya se construyó en ese bloque. Insertá inmediatamente antes de cada una la columna que lleva la ficha correspondiente a la última fila de A en su reparto cíclico. Mantené el orden de las otras columnas privadas de A, colocándolas entre sus propias columnas seleccionadas. Las columnas saturadas aportan la misma ficha en ambas filas. Las otras fichas de la transición quedan alternadas, primero la superior de cada par. Los prefijos dentro de un mismo grupo tienen diferencias cero o una ficha por el ciclo, y los prefijos entre grupos tienen esa misma propiedad por la alternancia. Insertar una columna privada en el orden conserva los cortes anteriores en las filas donde no lleva ficha. Al combinar los bloques, solo el del pivote siguiente pierde masa. La misma corrección por pareja concluye. ∎

## Reasignar una corrección entre pesos de pares

En la identidad de Tutte, la pérdida de una pareja AB alojada en una base g vale `[A]_x[B]_x[g]_x`. Se puede conservar cada corrección por la terna **no ordenada** de pesos, y esto permite incluso cambiar qué peso hace de base. Por ejemplo, una unidad de cuota del par VW en base U puede trasladarse al par UW en base V si aún hay un par UW disponible y hay una columna de base V que lo admite. El par VW reemplazado queda libre. Esto usa que el término inicial, con todas las secantes sin anfitrión, depende de las multiplicidades exteriores y de L, y no de las cuotas trasladadas.

En cualquiera de los criterios anteriores se puede usar un nuevo reparto que conserve esas ternas, siempre que el número de parejas alojadas de cada tipo AB no exceda la cantidad total de parejas exteriores de dicho tipo. No hace falta que las ternas se sigan realizando como las mismas secantes, pues la pila es virtual. Esta opción es adicional a compactar anfitriones de una misma masa.

Por ejemplo, con cuatro exteriores de pesos 1, 2, 3 y 4, un anfitrión de masa 2 puede alojar las parejas de pesos 1 y 4, y 2 y 3. Si hay un punto libre de masa 4, trasladá la primera corrección a la pareja de pesos 1 y 2 en ese punto. Sigue siendo la terna de pesos 1, 2 y 4. El anfitrión de masa 2 conserva la pareja de pesos 2 y 3. Quedan dos anfitriones de un solo tipo.
