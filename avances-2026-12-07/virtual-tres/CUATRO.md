# Cuatro excepciones y más. Paredes con una pareja mixta

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

Sea N simple de rango tres, L una recta y los exteriores en posición general. Hay a exteriores de peso A y m de peso B, con `A≥B`, `a≥3`, `m≥1`. Los pesos en L son enteros positivos arbitrarios. En un punto de L llamamos t al número de parejas AB y p al de parejas BB.

## Caso de cuatro excepciones

**Proposición.** Para `a=4` vale Stanley si a lo sumo m puntos de L tienen `t≥2`.

Se aplica el resultado general de abajo. En efecto, en un punto con una sola pareja AB quedan tres extremos A disponibles y cabe a lo sumo una pareja AA. No hace falta contar cuántos puntos de L alojan una sola pareja AB. Otra familia con cuatro excepciones se trata en [CUATRO_T2](CUATRO_T2.md).

## Orientación de las aperturas

En la construcción de [MARCAS](MARCAS.md) se puede elegir libremente la orientación de cada apertura en la primera fila A y propagar las demás de arriba abajo. Hay una elección que permite anteponer una fila B en el orden de [ORDINARIO](ORDINARIO.md), si se dispone de sus dos filas entrelazadas de igual tamaño y de a fichas A libres en la primera B.

Escribí X para las marcas de las filas A e Y para las posiciones BB en esa primera B. Supongamos que `#X−#Y` en cada prefijo vale cero o uno. Poné en la primera B una ficha A suelta al comienzo. Las otras `a−1` imitan cada ficha A de la primera fila A, como ficha suelta después de la base correspondiente y de la posible ficha B unida a ella. La diferencia al entrar a una marca es `δ=A` o `δ=A−B`. Los bordes de columna tienen siempre testigo. Si la primera fila A abre la marca de base g, con una posible ficha A indicada por ε, elegí el orden siguiente.

* Con `δ=A`, usá `B,g+εA`. El borde anterior de la primera B cubre el corte interior con exceso `A−B`.
* Con `δ=A−B`, la posición de X también pertenece a Y para no exceder el retraso de una ficha. Si `g≤B`, usá `B,g+εA`. El corte después de `g+B` en la primera B da exceso `A−B+g≤A`. Si `g>B`, usá `g+εA,B`. El borde final de la columna en la primera B da exceso A.

En particular sirve siempre B primero si todas las marcas pesan a lo sumo B. Cuando la primera o la última ficha Y se desplaza desde su marca a un donante inmediatamente posterior como en ORDINARIO, la diferencia antes de esa marca es A. En la primera no se vio ninguna marca y antes de la última ya se vieron todas menos una de cada fila. Por tanto sigue sirviendo B primero. Este argumento local no presupone que el orden con una B adelantada proporcione también los anchos para una pared determinada.

## Extensión a cualquier cantidad de excepciones

**Teorema.** Vale Stanley para todo `a≥3` cuando se cumplen ambas condiciones.

* A lo sumo m puntos de L alojan dos o más parejas AB cada uno.
* Cada punto que aloja exactamente una pareja AB aloja a lo sumo una AA.

**Prueba.** Si `m≤2` basta [GENERAL](../virtual-extension/GENERAL.md) intercambiando los grupos. Si hay a lo sumo m puntos mixtos basta [MARCAS](MARCAS.md). En lo que sigue hay más de m mixtos. Se borran primero los a puntos A y después los m ordinarios. No hace falta adelantar ningún B.

**Elección y cargas.** Aplicá [DEFICIT, §§1 a 3](DEFICIT.md), contando como un solo conjunto a todos los puntos de tipo `t≥2`. Conservá ese conjunto y todos los de tipo 0. Si el conjunto tiene menos de m puntos conservá además un tipo 1 de carga máxima, como primer extremo h. En caso de igualdad elegí h de carga máxima entre los tipos de al menos dos parejas mixtas. Completá las m marcas con lugares nulos y elegí h′ de carga máxima entre las marcas restantes.

Entre los puntos a quitar, E y F son ahora los de tipo 1 con cero y una AA, respectivamente. Formá las mismas una o dos listas de DEFICIT, con cargas máximas P y Q. Esta partición solo usa que F lleva una AA, sin cota sobre el número de sus integrantes. En cada lista la carga p crece débilmente y una vez que aparece una pareja AA ya no se vuelve a los dos sueltos.

Los límites de carga siguen siendo `2p+t≤m`, pues cada pareja AB usa un ordinario y cada BB usa dos. Las marcas distintas de h tienen carga a lo sumo `⌊(m−2)/2⌋`. Si la carga de h es menor que P, todas las marcas son reales de tipo al menos dos y h tiene carga máxima entre ellas. Estos son exactamente los datos usados para financiar las cargas BB en DEFICIT y en los apartados de [TRES](TRES.md) y [UNA](UNA.md) que allí se invocan. Se obtiene la tabla de m marcas y todas las filas ordinarias, incluidos los eventuales bloques de donantes. Del lado de cada lista el ancho es al menos B en las primeras `2P` o `2Q` filas ordinarias. Basta que la última fila A tenga en cada marca su ficha B y que, tras desplegar los donantes, estos queden inmediatamente hacia el interior de la marca correspondiente. Los bloques BB se verifican desde esa última fila A sin usar el número a.

**Filas A.** Conservá las cargas AA verdaderas de cada punto de la base y agregá una columna nula individual por cada AA libre. Del lado de cada lista cuyo punto más interno lleva AA, colocá la columna nula de esa pareja por fuera de todo el orden. Si se requieren los dos bordes se trata de parejas distintas. Todas esas columnas son ajenas a las marcas, con carga BB cero. No alteran la tabla de B.

En el orden ya desplegado construí la tabla de fichas A de [MARCAS, §2](MARCAS.md), con filas de tamaños `a−1,…,0`. Hay entrelazado en cualquier orden y las cargas AA reales son a lo sumo `⌊a/2⌋`. Cada columna nula extrema de carga uno recibe su ficha en la primera fila. Para el extremo izquierdo esto se lee directamente en el primer prefijo. Para el derecho se restan los prefijos que omiten la última columna de las sumas totales de las filas. En ambos casos las entradas de la columna no crecen al bajar.

En una marca real con t parejas mixtas y u parejas AA se cumple `2u+t≤a`. Se pueden elegir t filas sin ficha A en la columna para fusionar B, incluyendo siempre la última. Las demás se abren según [MARCAS, §3](MARCAS.md). No se requiere que las fusiones sean un sufijo. En la última fila A los dos bordes pesan al menos B, pues llevan B aun si la base de una marca es nula. Las columnas nulas de AA agregadas en los extremos ya desaparecieron.

La reflexión del extremo derecho no exige abrir siempre hacia afuera. Para comprobar las ventanas dentro de las filas A se puede leer ese extremo desde la derecha, complementando los cortes y cambiando el exceso δ por `A−δ`. Si arriba hay fusión y abajo apertura, con diferencia inicial cero en ese sentido, abajo no hay ficha A. Se puede poner la base primero y cubrirla con la clase fusionada, con exceso B. También se puede poner B primero si la base pesa a lo sumo A. Con diferencia inicial A sirve B primero, pues lo cubre el borde anterior. Si ambas filas abren, se repite la orientación. Las aperturas de préstamos BB de las filas ordinarias sí se orientan hacia el borde correspondiente como en DEFICIT.

**Paredes.** Usá `a−1` sueltos A, reuniendo los dos primeros en `2A` cuando hay pareja AA. Siguen `A+B`, las p parejas BB, los B sueltos y la clase residual de L. Al avanzar por una lista solo se pierden cortes. Hasta la altura `(a−1)A` todas las alturas de las filas A son exactas, salvo eventualmente la primera. En ese caso el corte `2A` sirve para A por la columna nula extrema de peso A en la primera fila. En `aA` sirve `aA+B` por la marca de la última fila A. En las alturas posteriores `aA+jB` faltan solo los índices pares hasta el doble de la carga máxima de la lista. La tabla ordinaria da el ancho B para el índice siguiente.

Las cuotas de AA, AB y BB se conservaron por peso de base. La [corrección por pareja](../virtual-extension/APLICACION.md) da la serie del ideal de la base. Se agrega una lista o dos por [CW″](../../avances-2026-12-05/cubrimiento/RESULTADO.md) como en DEFICIT, con la misma convención de filas vacías cuando queda un solo punto de L. ∎
