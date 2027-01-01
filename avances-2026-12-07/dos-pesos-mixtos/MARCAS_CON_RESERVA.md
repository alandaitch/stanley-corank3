# Reposición de mixtas en marcas arbitrarias

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.** No hay prueba general.

## 1. Enunciado y alcance

En $N$ filas de [Tres sobre dos, §§3–5](TRES_SOBRE_DOS.md) permitimos cualquier número de letras superiores. Fijamos un corte de bloques en cada fila. Llamamos $n_i,d_i$ a los aumentos al pasar de la marca en la fila $i-1$ a la de la fila $i$ en las coordenadas de longitud y de letras fuera de $C$, respectivamente. Pedimos que sean bits y que se cumpla en las marcas el resto del test de dominancia de [Filas fijas, §2](FILAS_FIJAS.md). Suponemos que el peso de cada centro que determina una ventana es al menos $\beta\ge\gamma>0$, los dos pesos de las letras inferiores $B,C$. Exigimos el **test fuerte de dominancia** tanto en las filas originales como en las marcas elegidas. Separamos formalmente los niveles $C,B$ y el conjunto de niveles superiores en ese orden, incluso cuando haya pesos empatados. Para cada corte original del origen ha de existir un mismo testigo de todos los avances permitidos, incluido el aumento en longitud de cero o uno. Entre las marcas exigimos esos mismos avances. La ventana de masa por sí sola no asegura esta hipótesis.

Usamos $L=[BB]$, $S=[CC]$, $X=[BC]$. Fijemos enteros $t_i\ge0$ y $M=\max_i t_i$. En las marcas necesitamos agregar, para cada fila $i$, exactamente
$$
 2t_i\ X,\qquad (M-t_i)\ L,\qquad (M-t_i)\ S.
$$
Se admite además una **reserva común** de $p$ bloques $X$ y $q$ parejas $S$ por fila. La reposición se hará comparando las puras abiertas en el origen con las puras cerradas en el destino. Cada reserva pura puede computarse entre los cierres exigidos.

**Lema.** Para cualesquiera marcas como arriba, basta alguna reserva con $0\le p,q\le N-1$. Si hay más cantidad común de $X$ o $S$ también sirve. El tamaño de la reserva no depende de $M$. Para $N\ge2$ y $n_i=d_i$ en toda transición basta $p=0$, $q\le N-2$, o la misma cantidad de $L$ en lugar de $S$. Para $N=1$ no se necesita reserva.

Las cantidades del lema se descuentan de los inventarios reales antes de formar el núcleo. Si se exige contacto con una suelta en la primera fila, basta conservarlo dentro del núcleo sin poner la marca entre esa suelta y su vecina. Las condiciones de existencia del núcleo y de los inventarios disponibles permanecen. No se afirma la existencia de una pila en ausencia de ambos.

## 2. Cambiar los avances en las marcas

Dentro de lo agregado a cada fila solo varían las coordenadas de longitud y de letras fuera de $C$. Todas las demás diferencias de dominancia quedan como en las marcas. Abreviamos el segundo avance por $d_i$ incluso cuando lo vayamos actualizando. El primero seguirá siendo $n_i$. Los cortes originales estrictamente anteriores a la marca conservan testigos a más tardar en la marca siguiente, pues la longitud aumenta a lo sumo en uno. Los posteriores tienen testigos desde la marca siguiente en adelante, pues la nueva marca avanza a lo sumo en uno. La masa total que se agregará es idéntica por fila. Basta pues verificar los nuevos cortes y sus fronteras. Las comparaciones originales afectadas por las marcas siguen sirviendo.

Para pasar de un vector de bits $d$ a cualquier otro $d'$ usamos $A_0=0$ y
$$
 A_i-A_{i-1}=d'_i-d_i,\qquad U=\max_i A_i,\quad V=-\min_i A_i.
$$
En la fila $i$ ponemos $X^{A_i+V}S^{U-A_i}$. Cada fila recibe $U+V$ bloques. Tras los primeros $k$ bloques el aumento en la segunda coordenada es
$$
 d_i+\min(k,A_i+V)-\min(k,A_{i-1}+V).
$$
Es $d_i$ o $d'_i$. La primera coordenada conserva su aumento $n_i$. Los bloques $X$ no se abren. En un bloque $S$ abierto del origen, tras su primera $C$ usamos la frontera final del bloque correspondiente si $n_i=0$ y la inicial si $n_i=1$. La cuenta de letras fuera de $C$ del corte abierto sigue siendo la de cualquiera de las fronteras del $S$. Esto comprueba toda la transición, incluidas las comparaciones $S$ con $X$.

Se pueden concatenar tantos cambios de vector como haga falta. Si al final se restablece el vector original, la suma de los $A_i$ de todos los cambios es cero para cada $i$. Por tanto cada fila emplea exactamente $p=\sum V$ bloques $X$ y $q=\sum U$ bloques $S$. Las cantidades intermedias pueden variar entre filas, pero solo las fronteras finales han de recuperar los avances exteriores.

Este costo es óptimo para una sucesión prescrita de cambios realizada por tramos de igual número de bloques $X,S$ en cada fila, entendiendo por igual número el total de ambos tipos. En cada tramo las cantidades de $X$ tienen diferencias forzadas $A_i-A_{i-1}$. Hay que sumar a $A_i$ al menos $V$ para que no sean negativas. Las de $S$ son de la forma constante menos $A_i$ y la constante debe ser al menos $U$.

## 3. Elegir avances para las reposiciones

Para una máscara arbitraria de unos y ceros en las filas queremos agregar $XX$ en los unos y $LS$ en los ceros. Usamos el avance auxiliar $1$ en cada subida de cero a uno, $0$ en cada bajada de uno a cero, $n_i$ en ceros consecutivos y cualquier bit en unos consecutivos. Lo comprueba la tabla de [Tres sobre dos, §5](TRES_SOBRE_DOS.md). En particular cada máscara con cualquier multiplicidad positiva se puede agregar en cualquier marca, cambiando al vector auxiliar por §2 y volviendo al original. Los cambios se pagan una sola vez, sea cual sea la multiplicidad.

Para todas las demandas simultáneas tomamos las máscaras $[t_i\ge j]$ en orden $j=1,\ldots,M$. Omitimos esta construcción cuando $M=0$. En la transición $i$, si $t_i\ne t_{i-1}$ elegimos como avance auxiliar el bit $[t_i>t_{i-1}]$ hasta $j=\max(t_i,t_{i-1})$ inclusive. Después elegimos $n_i$. Si $t_i=t_{i-1}$ elegimos siempre $n_i$. Se cumplen las condiciones anteriores. Cambiamos de vector solo cuando haga falta, volviendo al original después de la última máscara.

Cada coordenada recorre a lo sumo el bit inicial, el de la comparación estricta, $n_i$ y el bit inicial otra vez. Por tanto cambia como máximo una vez en cada sentido. En un cambio, $U$ está acotado por la cantidad de bits que aumentan y $V$ por la cantidad de bits que disminuyen. Resulta $p,q\le N-1$. El exceso de una reserva común puede añadirse al final del añadido, pues los bloques $S$ comunes y los $X$ comunes admiten cualquier par de avances. Esto demuestra la primera afirmación. La elección de los umbrales puede sustituir a cualquier lista original de máscaras cuando lo que se prescribe es la cantidad total por fila.

## 4. Eliminar las mixtas de reserva

Basta incluso la condición
$$
  d_i=n_i \quad\text{si}\quad \max(t_i,t_{i-1})<M. \tag{1}
$$
Se usan $M$ posiciones de dos letras de cada color. Las primeras $t_i$ están activas con $XX$. Las demás tienen una sola orientación común, $LS$ o $SL$, que podrá cambiarse por la identidad literal de [Reserva por valles, §2](RESERVA_POR_VALLES.md).

Para cada transición estricta exigimos la orientación $LS$ en una bajada con $d_i=0$ o una subida con $d_i=1$. Exigimos $SL$ en los otros dos casos. La orientación se aplica a todas las posiciones inactivas en la comparación. Las que entran o salen de actividad satisfacen así la tabla local. Si una posición sigue inactiva se aplica (1). Cada pareja de reserva $S$ conservada admite cualquier avance en las dos coordenadas. Los empates dejan las palabras sin cambio.

La primera orientación es gratuita. Si las orientaciones de dos transiciones estrictas sucesivas son distintas, en la fila intermedia, de altura $r$, reagrupamos el sufijo de posiciones inactivas. Para $r=M$ es vacío. Para $r<M$ usamos
$$
 S(LS)^{M-r}=(SL)^{M-r}S
$$
o la igualdad inversa. Esto traslada una reserva desde la frontera $r$ a la frontera $M$ o viceversa. Si se intercalan otras reservas se aplica la identidad por subtramos, conservando las cantidades de reservas en las fronteras interiores. Se trata de las mismas letras y cortes. Inicialmente basta situar en cada frontera una reserva por traslado que parta de ella. Incluso basta el máximo sobre los prefijos de la lista de traslados de las salidas menos las entradas en esa frontera, contando el prefijo vacío. Al haber a lo sumo $N-1$ transiciones estrictas hay a lo sumo $N-2$ traslados para $N\ge2$. Si $n_i=d_i$ en todas las transiciones también sirve $L$ en lugar de $S$, con $(LS)^k L=L(SL)^k$ y movimientos opuestos.

Si falla (1), una opción intermedia es poner $d'_i=n_i$ solo donde falla y $d'_i=d_i$ en lo demás. Usando §2 antes y después de §4 se pagan $U+V$ mixtas y $U+V$ parejas $S$ por fila además de las reservas puras de §4. Así la cantidad común de mixtas puede ser mucho menor que $N-1$.

### Por qué hace falta mirar la condición de las marcas

Si dos filas consecutivas tienen $t_{i-1}=t_i=0$, $M>0$, $p=0$ y $d_i\ne n_i$, ninguna cantidad de parejas puras comunes da una solución interior de este tipo. En cada frontera de bloques del origen el único testigo de la longitud correcta, con el destino cerrado, es la correspondiente frontera del destino. Los recuentos locales fuera de $C$ son pares en ambas filas. Si se quiere un avance de cero o uno, deben ser iguales en toda frontera. Se fuerza pues la misma palabra de bloques puros. En un bloque $L$ del origen abierto, su corte interior exige la frontera final para $n_i=0$ y la inicial para $n_i=1$. El avance de letras fuera de $C$ vale respectivamente $d_i+1$ y $d_i-1$, incompatible con $d_i\ne n_i$. Hay por lo menos un $L$ porque $M>0$. Esta obstrucción solo afecta a estas marcas y al test de apertura simultánea.

[Revisión independiente](REVISION_MARCAS_CON_RESERVA.md).
