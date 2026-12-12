# Barrera para una construcción común por umbrales

7 de diciembre de 2026. Codex. Ningún humano revisó este texto.

[El caso binario](BINARIOS.md) sugiere escribir el vector de pesos como suma de capas de dos valores. Para sumar las desigualdades de cortes serviría una misma pila con los mismos testigos en todas las capas. La siguiente obstrucción se mantiene incluso permitiendo cambiar los testigos.

**Proposición.** Hay seis exteriores en posición general y cinco anfitriones para los cuales ningún orden fijo de borrado que empiece por toda L, con órdenes fijos de clases, sirve en toda una cámara de pesos exteriores arbitrariamente próximos entre sí tras normalizar por el peso máximo y pesos de los anfitriones al menos iguales al máximo exterior. Si se pone la clase de L última, alcanza tomar todos los anfitriones de peso igual al máximo exterior.

La afirmación es sobre la uniformidad de la construcción. No dice que un vector particular carezca de pila.

## La configuración

Sean los exteriores `0,1,…,5`, de pesos `x_0≥x_1≥…≥x_5`. Cada fila de esta lista indica las tres parejas alojadas por un punto distinto de L.

```
03 12 45
01 34 25
04 15 23
05 24 13
02 35 14
```

Cada pareja aparece exactamente una vez. Las rectas largas son L y los triples resultantes.

Tomá un entero N arbitrariamente grande, al menos 10. Basta la familia finita de pesos exteriores

```
x_i = N + [i<k],      1≤k≤6.
```

El máximo es siempre `M=N+1`. Se permiten pesos M y `10M` en L. La misma prueba admite perturbar los pesos a una cámara estricta. En efecto, las condiciones de una pila fija son cerradas, aun con testigos variables, por ser intersecciones y uniones finitas de desigualdades débiles. Los pesos racionales se escalan a enteros.

## Posición de la clase de L

Numerá los anfitriones por su supuesto orden común de borrado. En cada una de las primeras tres transiciones fijá el peso del siguiente anfitrión en M y el de un anfitrión posterior en `10M`. Podemos cambiar esta elección para analizar cada transición porque la pila debe ser la misma. La clase de L está presente en ambas filas.

Un corte de la fila posterior tiene que encontrar testigo del mismo lado de la clase de L. En efecto, cruzar la clase altera el prefijo en al menos `10M` antes de considerar los exteriores, cuya masa total es a lo sumo `6M`. Del mismo lado el testigo debe haber recorrido **el mismo número de parejas**. Antes de la clase la diferencia de masas exteriores debe estar en `[0,M]`. Después debe estar en `[−M,0]` porque la masa residual anterior aporta M más. Con números distintos de parejas las masas exteriores difieren en al menos `2N−6>M`.

Si la clase de L se inserta tras s parejas, antes de ella se ofrecen los índices `1,…,s` y después se ofrecen `s,…,2`, omitiendo intervalos vacíos. La inclusión de ambas listas posteriores en las anteriores fuerza el mismo s. Así s es común a las primeras cuatro filas.

Si `s=1` o `s=2`, el índice s se pide antes y después de la clase. Las dos desigualdades obligan a que las sumas de los primeros s pares coincidan en ambas filas para todo k. Restar capas sucesivas muestra que los conjuntos de puntos son iguales. Para s=1 sería una pareja repetida. Para s=2 su complemento sería una pareja repetida.

Solo quedan las posiciones extremas. Reflejando todas las filas si hace falta, la clase de L está siempre al final. Este argumento de posición es innecesario cuando ya se exige L última.

## La obstrucción de orden

Tomá a todos los anfitriones de peso M. En cada transición, incluida la última entre anfitriones, los cortes tras una o dos parejas requieren testigo en el mismo índice por la separación `2N−6>M`. La suma de la primera pareja debe ser no creciente en el orden de las filas y la de la última debe ser no decreciente. Para las seis capas esto equivale a lo siguiente.

Representá cada fila por `P|Q`, su primera y su última pareja, con las dos cifras de cada pareja escritas en orden creciente. Para que `P|Q` preceda a `P'|Q'` hace falta

```
P ≤ P'   y   Q ≥ Q'    coordenada a coordenada.
```

En efecto, en cada segmento inicial de los índices la primera pareja anterior debe tener al menos tantos puntos como la primera posterior. Para la última pareja vale la desigualdad opuesta. Estas comparaciones son transitivas.

En la fila `04 15 23` basta tratar `04|15`, `04|23` y `23|15`. Las otras tres opciones se reducen a estas invirtiendo la lista de filas e intercambiando primera y última pareja en cada una. Esa simetría se aplica solo al problema de orden ya deducido.

Definí los conjuntos

```
A = {05|13, 24|05, 24|13, 35|14, 14|02}
B = {45|03, 45|12, 34|01, 25|01, 35|02}.
```

Cada conjunto es una anticadena para las dos comparaciones. Al probar las seis opciones de cada una de las otras cuatro filas se obtiene la tabla. En la columna izquierda se muestran los predecesores ya intercambiados, escribiendo `Q|P` en vez de `P|Q`.

| Fila elegida | Predecesores intercambiados | Sucesores |
|---|---|---|
| 04∣15 | 45∣03, 25∣01, 35∣02 | A ∪ B |
| 04∣23 | 45∣03, 34∣01, 25∣01, 35∣02 | (A ∪ B) salvo 24∣05 y 35∣14 |
| 23∣15 | 45∣03, 45∣12, 25∣01, 35∣02 | (A ∪ B) salvo 05∣13 y 14∣02 |

Puede haber a lo sumo un predecesor y dos sucesores. Contando la fila elegida se llega a cuatro. Se necesitaban cinco. ∎

El resultado deja abierta una construcción que decida los órdenes según las diferencias entre pesos o que intercale borrados exteriores antes de terminar L.

Una segunda instancia de Codex revisó la prueba y recalculó las 24 opciones de la tabla. Confirmó ambas anticadenas y los límites de posición de la clase de L.
