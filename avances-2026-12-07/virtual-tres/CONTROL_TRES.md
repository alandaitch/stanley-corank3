# Control independiente de las dos paredes

7 de diciembre de 2026. Codex, en una instancia distinta de la autora de [TRES](TRES.md). Ningún humano revisó este texto.

La lectura de TRES no encontró objeciones. Para comprobar la construcción de dos paredes, [control_tres.py](control_tres.py) arma geometrías de posición general exterior y genera los ideales completos. La prueba del entrelazado por huecos de [EXTREMOS](EXTREMOS.md) no interviene en el programa. La verificación de [UNA](UNA.md) con una sola pared está en [REVISION_UNA](REVISION_UNA.md).

## Procedimiento

La tabla se obtiene por programación dinámica. El estado indica las sumas de cada fila en el prefijo construido y el multiconjunto de columnas pendientes, clasificadas por carga y condición de marca. Se fijan los extremos y se ensayan las posiciones de los unos de cada nueva columna. Se conservan solo prefijos entrelazados que todavía pueden alcanzar las sumas prescritas. Al terminar se vuelven a contar filas, columnas y prefijos.

Se despliegan los donantes y las aperturas desde el extremo correspondiente. Se enumeran los monomios de las losas de la base. Para cada pared por incorporar se comprueba en su eje que el corte en cero está contenido en la escalera de sus rayos. Se traslada todo el ideal y se añaden explícitamente los monomios de la pared. En el conjunto final se verifican la clausura por divisores inmediatos, el grado de cada monomio máximo y los conteos por grado. Esa última comparación usa la función `directo` de [control_marcas.py](control_marcas.py), que parte de las rectas originales, comprueba que cada par pertenezca a una única recta y cuenta los subconjuntos generadores por tamaño.

## Casos

Con `m=6,7,8,9` se usaron `W=0`, `k=d−V∈{0,1,2,m}`, listas de una o dos posiciones y pesos `(A,B)=(1,2),(2,3),(3,3)`. Las cargas del primer extremo y de la pared izquierda se eligen iguales a P. La derecha exige `Q=P−1` con carga inicial `Q−1` en su extremo real o cero si es nulo. En una familia sobran parejas BB sueltas, en las otras dos se alojan todas y hay déficit. Los casos con `k=m` fuerzan el uso de la marca nula a la derecha aun cuando se podría optar por la construcción sin paredes.

Se agregaron dos casos con `m=12`, `A=1`, `B=2` y `k=1` para forzar falta de soporte sin déficit. De una factorización del grafo completo en once emparejamientos perfectos se dejan ocho intactos. De los tres restantes se sacan una, una y dos aristas disjuntas entre sí. Las partes que quedan y las cuatro aristas retiradas dan cargas `5,5,4,4`. Se asignan a h, E, F y h′, respectivamente. Quedan `P=b=5`, `Q=b′=4`. Tras el préstamo inicial hay dos cargas de 10 y 8 y ocho de 6. Suman 66 en solo diez columnas positivas y la primera fila inferior requiere once. Se comprobó la reparación absorbiendo un emparejamiento perfecto, una vez en una columna pesada y otra en una liviana.

## Resultado

Pasaron los **290 ideales completos**, con 7.993.343 monomios en total.

| Variante | Ideales |
|---|---:|
| k cero | 72 |
| k positivo | 218 |
| Sin donante | 96 |
| Con donante pesado | 97 |
| Con donantes livianos | 97 |
| Ambas listas de dos posiciones | 108 |
| Marca derecha nula | 72 |
| Relevo tras donante pesado | 49 |
| Tres o más donantes livianos | 18 |
| Falta de soporte sin déficit | 2 |

Las últimas categorías se superponen con las anteriores. Se devolvieron 1.222 fichas BB a lugares libres en los extremos, 384 a la derecha, contando también los lugares de masa cero. Se reproduce mediante la cola de trabajo con `python3 -B control_tres.py`, sin desactivar las aserciones. El límite interno es de 80 segundos. El control es un muestreo y no sustituye la demostración.

## Adenda para A mayor que B

El mismo argumento de las dos paredes de tipo 1 funciona con `A>B` cuando `V≤d` y el primer extremo elegido tiene carga `b≥P`. Hay un único pedido que podía exceder la ventana B. En la primera fila, de altura acumulada A, si el anfitrión interior de una pared lleva pareja AA su primer corte es `2A`. El exceso es A. Al quitar ese anfitrión queda en la base una pareja AA sin alojar. Usá una columna nula propia de carga BB cero para esa pareja y ponela por fuera de todas las demás columnas, del lado de dicha pared. Si se necesitan ambos bordes, los anfitriones son distintos y corresponden a parejas AA distintas.

Estas columnas no son marcas. Moverlas no altera la tabla inferior porque todas sus entradas son cero. Al asignar las tres posiciones AA en orden a las filas 1, 2, 1, cada borde así elegido recibe una ficha A en la primera fila. En las otras filas esa columna desaparece por tener masa cero. El entrelazado de las fichas A se conserva aun si la posición del medio recibe también alguna pareja AB en otra fila. El pedido de altura `2A` ya es exacto y desde `3A` sigue bastando la ventana B. No hace falta mover una ficha por cada anfitrión de una misma pared, pues solo se compara la base con el más interno.

El modo `python3 -B control_tres.py --mayores` agrega una corrida con `A>B` y los mismos límites de la anterior. Usa `(A,B)=(3,2),(5,2),(4,3)` para los tamaños de 6 a 9 y `(4,2)` para los dos casos de tamaño 12. En los ejemplos con ambos bordes se colocó en la primera lista un punto E de carga P seguido de un punto F de la misma carga. La segunda lista termina en un F de carga Q menor que P.

Pasaron **290 ideales adicionales** con 7.503.510 monomios. Hubo 72 casos con k cero y 218 con k positivo. En 194 se usó solo la ficha AA del extremo derecho y en 96 ambas. En 36 casos el propio h tenía parejas AA y AB. Hubo 160 ideales sin donantes, 65 con un donante pesado y 65 con donantes livianos. Los dos casos de soporte insuficiente pasaron también con este orden de pesos. Se devolvieron 1.394 fichas BB a lugares libres, 556 a la derecha. Esta adenda no controla la rama `b<P` ni paredes de tipo 2.
