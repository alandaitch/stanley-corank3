# Orugas con el tamaño menor impar y el mayor par

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado

**Teorema.** En el marco de [Orugas impares](ORUGAS_IMPARES.md), se puede tomar $\min(b,c)$ impar y $\max(b,c)$ par. El vector $h$ del dual de la expansión es una O-sucesión pura.

Las clases $B,C$ tienen pesos $\beta\ge\gamma$ y cada centro pesa al menos $\beta$. Las rectas de cuatro puntos o más están en $C$ y no hay ternas de tres centros. En cada componente no aislada del grafo de centros se orienta un camino de una punta a otra, con todas las demás aristas salientes hacia hojas. El camino puede tener un solo vértice. Las aristas que salen de un vértice llevan una misma marca, sin restricción entre distintos vértices. En particular se admiten todos los caminos con cambios de marca arbitrarios.

Sea $2n+1=\min(b,c)$, con $n\ge0$. Quitamos de la clase mayor parejas hasta que queden $2n+2$ letras de ella. Son la cola fija de [Marcas pares, §1](MARCAS_PARES.md). En todas las palabras se permiten las aperturas necesarias de parejas puras $L=[BB]$, $S=[CC]$. Se conservan las mixtas $X=[BC]$.

Usamos el índice $j=\#aBC$ en los centros y $j=k$ en la entrada inferior de [EC, §5](MATCHING_EXTERIORES.md). Si no hay mixtas superiores usamos directamente la frontera de EC, §7. El intervalo de centros de esa frontera admite las orugas colocando cada progenitor en el borde de su marca al pasar a su primer hijo y manteniéndolo allí durante los demás. Al cambiar de progenitor se abre el pago anterior. El argumento del orden maestro sigue siendo válido porque los únicos cierres nuevos usan letras inferiores o el punto entrante. Si el mismo progenitor sigue tocando la reserva, no se pierde ningún corte que estuviera disponible. En adelante hay alguna mixta superior. Entonces $k\le2n$ por EC, §5, salvo que permitimos $k=1$ si $c=1<b$.

## 2. Patrones y orden del recorrido

Se usan los signos por residuos de [Marcas impares, §3](MARCAS_IMPARES.md). El valor en un corte de longitud $m$ es $z=2d-m$, con $d$ letras de $B$. Las palabras regulares siguen, con las puras abiertas, el patrón de la fila correspondiente.
$$
\begin{array}{c|rrrr}
 m\bmod4 &0&1&2&3\\\hline
 c>b &0&-1&-2&-1\\
 b>c &0&-1&0&1
\end{array}
$$
Ambos patrones dan pasos de tamaño uno. Entre palabras regulares se admiten los dos signos porque cada longitud ausente en la llegada tiene disponibles ambas vecinas. Con $+$ se conserva la longitud con variación de $z$ de 0 o 2 o se aumenta una letra con variación $\pm1$. Con $-$ se cambian 2 y el avance de una letra por $-2$ y el retroceso de una letra.

Recorremos cada componente según Orugas impares, §3. Tras cada vértice del camino se colocan sus hojas adicionales y después el siguiente vértice del camino. Son precisamente sus hijos. Los aislados y las primeras filas de componente se llaman raíces. Un vértice que recibe y emite aristas se llama interior. Todas las demás filas no iniciales son hojas, incluida la última punta del camino si no tiene hijos.

Usamos reserva inicial para $C$ y final para $B$. El paso a un primer hijo exige $-$ para $C$ y $+$ para $B$. El centro que se inserta se cierra con la letra reservada. Para los demás hijos se puede escoger el signo que sirva a la base porque su progenitor se mantiene tocando la reserva, como en [Estrellas, §2](ESTRELLAS.md). Se inserta por fuera de él si se usa su mismo lado. En todo interior hay disponibles al menos dos letras libres en el emparejamiento del centro con la base, una de la marca entrante y otra de la saliente. Son distintas incluso si las marcas coinciden, por unicidad de la recta por cada par.

Abreviamos para $0\le j\le2n+1$
$$
 h=n-\lfloor j/2\rfloor,\qquad W=X^j,\qquad T=(SL)^h,\qquad U=(LS)^h .
$$
Cuando $h\ge1$ ponemos $Z=(SL)^{h-1}$. En las tablas se distinguen los dos colores en orden de entrada y salida.

## 3. Cuando $c>b$

La parte activa tiene $2n+1,2n+2$ letras de $B,C$. Si $j=2n+1$ se usa siempre $CW$ de patrón regular. Solo puede haber aristas de marca $C$. La letra inicial basta para el pago entrante. Si también hay una salida, la segunda $C$ requerida en el perfil real se obtiene al abrir una pareja en la cola, que necesariamente existe porque en ese caso la cantidad de $C$ libres es impar y al menos tres.

Para $j<2n+1$ se usan estas palabras.

| Función | $j$ par | $j$ impar |
|---|---|---|
| Raíz | $TSBW$ | $TCW$ |
| Interior $BB$ | $SBWBZSB$ | $CWBZSB$ |
| Interior $BC$ o $CB$ | $CWCUB$ | $CWBZSB$ |
| Interior $CC$ | $CWCUB$ | $CCLZCW$ |
| Hoja $B$ | $WTSB$ | $CWBZSB$ |
| Hoja $C$ | $CWCUB$ | $CWT$ |

El interior $BB$ con índice par exige $j\le 2n-2$, así que $Z$ está definido. Por suma, cada palabra tiene el inventario indicado, con las $j$ mixtas. Para la raíz hay una única suelta. Para un interior hay las dos sueltas exigidas por sus marcas y una suelta adicional. En las hojas hay que precisar la paridad. Fuera de la reserva queda una cantidad par de letras y hay cero o dos sueltas, a lo sumo una de cada color. Se alcanza el máximo de puras fuera de las reservas. Se abren las puras sobrantes para realizar el emparejamiento.

Todas las palabras son regulares salvo posiblemente la hoja $B$ de índice par y la hoja $C$ de índice impar. En las regulares, las mixtas se recorren en longitudes impares con valor $-1$. Desde residuo 0 la pareja de bloques $SL$ recorre $-1,-2,-1,0$, y desde residuo 2 los bloques $LS$ recorren $-1,0,-1,-2$. Esto verifica la tabla, incluidas las rachas vacías.

En la hoja $B$ de índice par el tramo $W$ da valores cero en las longitudes pares, coincidentes con el patrón o dos unidades por encima. El resto sigue el patrón. En la hoja $C$ de índice impar se llega tras $CW$ a longitud $3\bmod4$ con valor $-1$. Los bloques $SL$ que siguen recorren $-2,-3,-2,-1$, con valores del patrón o dos unidades por debajo. En ambas hojas se admite el signo de primera llegada desde cualquier regular y el inverso para salir a cualquier regular. Para comprobar las longitudes vecinas basta ver que la discrepancia en la primera hoja ocurre en residuo 2 con ambos vecinos regulares de valor $-1$. En la segunda hoja, en residuo 1 se tiene siguiente valor regular $-2$, que sirve tanto para salir con $+$ como para llegar con $-$ desde ese corte siguiente. Al abrir $S$ aparece también la discrepancia en residuo 0, donde el valor $-2$ usa el siguiente regular $-1$ al salir. En la llegada esos cortes faltan y se usa el anterior de valor $-1$.

Entre hojas de una misma marca de las casillas excepcionales, el índice creciente permite $+$ y el decreciente $-$. Para verlo basta reemplazar copias de $SL$ por $XX$ o viceversa, conservando los extremos.

## 4. Cuando $b>c$

La parte activa tiene $2n+2,2n+1$ letras de $B,C$. Si $j=2n+1$ se usa siempre $WB$, de patrón regular, con la misma observación sobre la cola si concurren dos aristas de marca $B$.

Para los demás índices usamos estas palabras.

| Función | $j$ par | $j$ impar |
|---|---|---|
| Raíz | $W C U L$ | $W B T$ |
| Interior $BB$ | $W C U B B$ | $W B Z S B B$ |
| Interior $BC$ | $W C U B B$ | $C L Z C W B$ |
| Interior $CB$ | $C B W B T$ | $C L Z C W B$ |
| Interior $CC$ | $C L C W C L Z$ | $C L Z C W B$ |
| Hoja $B$ | $W C U B B$ | $W U B$ |
| Hoja $C$ | $C W U L$ | $C L Z C W B$ |

El interior $CC$ con índice par necesita al menos dos letras $C$ libres, lo que asegura $h\ge1$. En los índices impares de la tabla también $h\ge1$. Los inventarios y las capacidades se verifican como en §3. Las mixtas en las palabras regulares se recorren en longitudes pares con valor cero. Desde residuo 1 los bloques $LS$ recorren $0,1,0,-1$, y desde residuo 3 los bloques $SL$ recorren $0,-1,0,1$.

Las posibles excepciones son la hoja $B$ de índice impar y la hoja $C$ de índice par. En la primera se entra en $U$ con residuo 2 y valor cero, y se recorren $1,2,1,0$ en cada $LS$. Las discrepancias con el patrón están dos unidades por encima, en residuos 0 y 1. Los valores regulares anteriores en esos dos casos son respectivamente 1 y 0. En la segunda hoja, $W$ mantiene valor $-1$ en las longitudes impares, dos unidades por debajo del patrón en residuo 3. El corte regular siguiente tiene valor cero. Se concluye como antes para la llegada desde una regular y el regreso.

Entre hojas de una misma marca de estas casillas excepcionales se admite $-$ al aumentar el índice y $+$ al disminuir, pues ahora se sustituyen copias de $LS$ por $XX$.

## 5. Orden de las hojas y cierres

Tras cada progenitor se colocan primero todas sus hojas de la casilla excepcional en orden de índice no decreciente, luego sus demás hojas. Cuando hay un siguiente vértice del camino que es interior, se coloca al final de estos hijos. Si el siguiente vértice no tiene hijos propios se considera una hoja más y se puede reordenar con las otras.

La primera llegada usa el signo obligado. Entre hojas excepcionales se usa el signo que corresponde al aumento de índice. Al volver a una palabra regular se usa el inverso del signo de primera llegada, permitido pues el progenitor sigue colocado si aún quedan hijos, o se lo libera si cambia la componente. Entre palabras regulares ambos signos sirven. Todas las componentes comienzan en una palabra regular.

Para cerrar con una $C$ a la izquierda, el primer bloque de la palabra de origen pesa al menos $\gamma$. Para cerrar con una $B$ a la derecha, toda raíz o interior que emite aristas de esa marca termina en $B,L$ o $X$, de modo que su último bloque pesa al menos $\beta$ aun con las puras abiertas. Se aplica [Orugas impares, §4](ORUGAS_IMPARES.md), abriendo el pago anterior en el origen. Así se respetan las ventanas y se paga exactamente cada arista.

## 6. Entrada inferior

Ponemos $j=k$ en las abreviaturas de §2. La palabra inferior tiene una $B$ menos. Si $c>b$ se usa $SWU$ para $k$ par y $CWBZS$ para impar. En el caso par los valores de $W$ se mantienen en $-2$ en longitudes pares, iguales al patrón o dos unidades por debajo, y la siguiente longitud regular tiene valor $-1$. El resto del caso par y toda la palabra impar siguen el patrón.

Si $b>c$ se usa $WCUB$ para $k$ par y $WT$ para impar. Esto incluye $k=c=1$. La palabra par sigue el patrón. En la impar el tramo final $T$ recorre $-1,-2,-1,0$ desde residuo 2. Las discrepancias en residuos 3 y 0 están dos unidades por debajo del patrón, cuyos valores en las longitudes siguientes son respectivamente 0 y $-1$.

Se obtiene el signo $+$ hacia toda raíz. En cada caso se alcanza el máximo de puras y la eventual $C$ suelta toca una $X$ si $k>0$. Se aplican la proyección y el descenso de las referencias y la cuenta de serie y de pureza de Orugas impares. $\square$

El [control](control_orugas_minimo_impar.py) revisa las comparaciones y los inventarios para $0\le n\le2$. La prueba es independiente de ese control.

[Revisión independiente](REVISION_ORUGAS_MINIMO_IMPAR.md) y [registro del control](control_orugas_minimo_impar.log).
