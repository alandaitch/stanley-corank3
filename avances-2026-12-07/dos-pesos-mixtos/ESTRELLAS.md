# Estrellas de centros con un mismo color en las aristas

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Teorema asistido por cómputo

Sean $B,C$ clases no vacías de tamaños $b,c$ y pesos enteros positivos $\beta\ge\gamma$. Agreguemos una cantidad arbitraria de centros de pesos propios, cada uno al menos $\beta$. Sea $N$ simple de rango tres sobre esos puntos, con rectas de cuatro puntos o más contenidas en $C$. Suponemos que no hay ternas de tres centros. Formamos un grafo sobre los centros con una arista por cada terna que contiene a dos de ellos. Fijamos uno de los colores $U=B$ o $U=C$.

**Teorema.** Supongamos que todas las aristas tienen su tercer punto en $U$ y que todas las componentes son estrellas. Entonces el vector $h$ del dual de la expansión es una O-sucesión pura.

En el enunciado básico toda estrella tiene al menos una arista. Se permiten también puntos aislados si, en cada uno, las ternas con dos puntos de la base dejan sin usar por lo menos un punto de $U$. El caso sin aristas, incluso sin esa condición, está en [Exteriores con pesos propios](EXTERIORES_PESOS.md), en adelante EP.

No hay cota fija en el número de hojas por estrella. Las hojas y las raíces pueden tener pesos diferentes. Las aristas de una estrella usan puntos de $U$ distintos por unicidad de la recta por cada par. En estrellas distintas pueden usarse los mismos puntos. Las ternas con un solo centro pueden formar cualquier emparejamiento sobre $B,C$ permitido por la geometría y la condición indicada para aislados.

En [Emparejamientos de centros](MATCHING_EXTERIORES.md), en adelante EC, se permiten ambos colores a la vez pero los grados son a lo sumo uno. Usaremos sus dos signos. Las estrellas de [Fronteras de grupos, §4.2](FRONTERAS_GRUPOS.md) son sobre el grafo de parejas pesadas en otra construcción. Aquí se trabaja con los perfiles de todos los centros sobre dos clases, incluso con muchas parejas mixtas por fila.

## 2. Una reserva que se usa muchas veces

Sea $s_a$ la cantidad de ternas $aBC$ y $s_*=\max_a s_a$. Cada centro reserva una suelta del color $U$ en su palabra de base. En efecto, en un extremo de arista el punto de $U$ de la terna de esa arista no puede estar emparejado en otra recta por el mismo centro. Para un aislado es una hipótesis. Así $s_a\le\min(b-[U=B],c-[U=C])$. Usamos corchetes para los indicadores.

En la palabra de base escribimos $X=[BC],L=[BB],S=[CC]$. Las palabras a construir tendrán exactamente $s_a$ parejas $X$, la reserva indicada y el máximo posible de $L,S$ en lo restante. Se pueden abrir las puras sobrantes. Tomamos las filas de cada estrella consecutivas, primero su raíz y después las hojas. Los centros anteriores van sueltos a los lados de la palabra de base, excepto que en las filas de las hojas la raíz se fusiona con la reserva de $U$ de cada una. Es la misma posición en todas las filas de las hojas, aunque la identidad del punto de la reserva pueda cambiar. Para una arista sola se elige una raíz cualquiera.

Como en EP, para cada corte viejo con las puras abiertas pedimos un corte nuevo con las puras cerradas. Escribimos $(n,d)$ para los incrementos de longitud y de cantidad de letras $B$ en los prefijos de base. El signo $+$ pide $n,d\in\{0,1\}$ y el signo $-$ pide $n,d\in\{0,-1\}$. Las diferencias locales de masa son $\gamma n+(\beta-\gamma)d$. Al pasar un centro de peso $w$ a la palabra siguiente, lo insertamos a la derecha de la base para $+$ y a la izquierda para $-$. Así el desplazamiento sobre la base es cero o $w$ y los avances globales están entre cero y $w$.

Usaremos una misma posición de reserva en todo el recorrido, la primera letra (I) o la última (D). La única transición con signo obligado en cada estrella es la de la raíz a su primera hoja. En I debe usar $-$ y en D debe usar $+$. En esa transición el centro que pasa queda tocando la reserva y se cierra la pareja. El cierre es válido por [EC, §2](MATCHING_EXTERIORES.md).

En los pasos de una hoja a otra se deja la raíz tocando a la reserva. Al insertar otra letra del mismo lado se inserta **por fuera** de la raíz. Sigue siendo posible cualquiera de los dos signos que sirva a la palabra de base. En efecto, para I el único corte de base perdido en la palabra nueva es el cero local. El antiguo cero local ya faltaba y para todo prefijo positivo de masa $t$ que hubiese usado el cero se puede usar el primer corte de masa $v$ de la base nueva, con $v$ el peso de $U$. Se tiene $v\le t\le\beta$ en el caso de signo $-$, y el signo $+$ no necesita el cero para un corte positivo. Para D se razona desde la derecha. Los cortes en las listas por fuera de la raíz se mantienen o avanzan en $w$. El extremo exterior de la pareja de la raíz sigue siendo corte. Al pasar a la estrella siguiente se libera la raíz, de modo que el destino vuelve a tener los dos cortes extremos de la base.

## 3. El cambio en la fila máxima

Necesitaremos dos familias de palabras, llamadas primera y segunda. En una de ellas, para parámetros en aumento se admite $-$ y en descenso $+$. En la otra se admite $+$ en aumento y $-$ en descenso. Ambas admiten los dos signos en los empates. Deben coincidir en $s_*$. La primera familia será la que usa $-$ en aumento. Se pasará de una familia a otra en una fila de parámetro $s_*$. Las transiciones anteriores a esa fila usan la primera, las posteriores la segunda.

Veamos por qué basta esto. Clasificamos cada estrella según el paso de su raíz a una primera hoja elegida. Es ascendente o descendente, asignando los empates a voluntad. Si hay un aislado de máximo se lo usa como fila de cambio, poniendo primero las ascendentes, luego ese aislado y después las descendentes, con posición I. En otro caso elegimos una estrella que contenga un máximo.

- Si su raíz alcanza el máximo, la hacemos descendente. Colocamos primero todas las ascendentes, luego esa estrella y después las otras descendentes. La fila de cambio es la de esa raíz. Usamos I. Toda transición obligada usa entonces $-$.
- Si la raíz no lo alcanza, elegimos una hoja de máximo como primera hoja de esa estrella, que así es ascendente. La colocamos última entre las ascendentes y después ponemos todas las descendentes. La fila de cambio es la de esa primera hoja. Usamos también I. El cambio ocurre **después** del paso obligado de la estrella elegida.

Los demás aislados se ponen al principio o al final. El paso entre estrellas no tiene signo obligado. En particular, aun si el máximo está en una hoja, no hay que volver a insertar la raíz al cambiar de familia. El apartado muestra que **solo hace falta I**.

## 4. Dos familias con una fila común

Tomamos $M=\min(b,c)$ y $h=\max(0,\lfloor(M-2)/2\rfloor)$. Hacemos $h$ paquetes ordinarios de dos letras de cada color. Si los tamaños son distintos separamos además parejas fijas del color mayor en cantidad hasta que la diferencia sea uno o dos, conservando su signo. Sean $p,r$ los tamaños restantes de $B,C$ y $m=\min(p,r)=M-2h$. El terminal usará estas $p,r$ letras. Tenemos $1\le m\le3$, $|p-r|\le2$ y, si $m=1$, $h=0$.

En la fila de parámetro $s$ ponemos
$$
 t(s)=\min(h,\lfloor s/2\rfloor),\qquad e(s)=s-2t(s),\qquad
 T=t(s_*),\quad e_*=e(s_*).
$$
Entonces $0\le e(s)\le E=\min(p-[U=B],r-[U=C],\max(1,e_*))$. En efecto, si $t(s)<h$ el resto es cero o uno, y en caso contrario vale la cota por los tamaños. Quitar parejas fijas no disminuye el máximo disponible para mixtas pues se conservó el signo estricto de la diferencia. Si $t(s)<h$ los dos colores del terminal tienen al menos dos letras.

Usamos el terminal al principio, luego los ordinarios en un orden fijo y al final las parejas fijas. Los primeros $t(s)$ ordinarios son $XX$. Entre los siguientes, hasta $T$ inclusive, usamos $LS$ en la primera familia y $SL$ en la segunda. Después de $T$ usamos $LS$ en ambas. Por tanto los ordinarios coinciden en la fila de cambio. Al pasar de un $s$ a otro, cada ordinario admite el signo de §3. En efecto $LS$ abierto a $XX$ admite $-$, y $XX$ a $LS$ admite $+$. Al invertir las palabras se invierten los signos. La conservación de un paquete admite ambos.

El terminal de cada familia lleva la reserva $U$ al principio, $e=e(s)$ parejas $X$ y el máximo de parejas puras del resto. Usaremos dos listas $A_0,\ldots,A_E$ y $D_0,\ldots,D_E$, con $A_{e_*}=D_{e_*}$. El subíndice es la cantidad de $X$. Para que se combinen con los ordinarios exigimos en la primera lista las siguientes comparaciones.

- Entre índices cero y uno se admiten los dos signos en cada sentido.
- Para $i<j$ con $j\ge2$, de $i$ a $j$ se admite $-$ y de $j$ a $i$ se admite $+$.

En la segunda lista se invierten los signos. Esto basta, ya que $e\ge2$ solo ocurre cuando $t=h$. Cada paquete conserva su masa y así se concatenan los testigos. La tabla de §6 proporciona las dos listas. Incluye condiciones de entrada solo para la primera.

## 5. Cómo se usa la entrada de la tabla

Usamos el entero $k$ mínimo con $bk-\binom{k+1}2\ge\#BBC$, como en EC. La última fila $R$ de $B$ usa $b-1,c$ letras de base y $k$ mixtas. Debe admitir el máximo de parejas puras y, si $k>0$ y hay una suelta de $C$, esta debe tocar una $X$. La excepción a los cupos se indica abajo.

Si $s_*=0$ no hacen falta terminales. Usamos la entrada de [EC, §7](MATCHING_EXTERIORES.md) con la reserva en la frontera de los dos colores. En el intervalo de la frontera mantenemos la raíz junto a la letra de su color hasta acabar sus hojas, insertando cada hoja por fuera de esa raíz. El orden inferior es fijo. Los antiguos cierres de la raíz se conservan hasta el final de la estrella, y el nuevo centro se inserta sin romperlos. Los demás cierres nuevos solo usan letras inferiores o el centro que entra. El argumento del orden maestro de EC da todas las ventanas. Al abrir la pareja pura de borde del color par que requiere la reserva no se pierde capacidad necesaria. Esto prueba el caso.

Si $s_*>0$ se tiene $k<M$, salvo que $c=1<b$ permite también $k=1$, por [EC, §5](MATCHING_EXTERIORES.md). Las parejas fijas se copian al final de $R$. Para entrar a cualquier $A_e$ junto con sus ordinarios distinguimos dos casos.

**Entrada corta.** Si $k<m$, o si $m=1$, la tabla da una palabra inferior de inventario $p-1,r$ con $k$ mixtas que llega a $A_e$ con signo $+$. El contacto se exige en esa palabra. Si $k=0$ se permite también la excepción de EC, §6, con $CLC,CLCL,CLCS$ arriba y $CBC,CBCL,CBCS$ abajo respectivamente. En ella $c$ es par y se pierde una sola pareja de $C$ en $R$, recuperada al retirar la primera $B$ en el descenso. La cuenta $2\#BCC+\sum_a s_a\le bc$ garantiza la holgura necesaria. Después del terminal se pone $LS$ abajo en cada ordinario. La ventaja de la palabra superior es ya $\beta$, por lo que admite $LS$ o $XX$ arriba.

**Entrada larga.** Si $k\ge m\ge2$ entonces $h\ge1$. Tomamos $j=m$ o $m+1$ con la paridad de $k$ y $u=(k-j)/2$. Se tiene $0\le u\le h-1$. Para cualquiera de los dos estados $Z=LS,XX$ del ordinario de índice $u+1$, la tabla da una palabra inferior $V W$ con $p+1,r+2$ letras y $j$ mixtas. Da el contacto dentro de una de las partes $V,W$, las máximas puras y el signo $+$ hacia $A_e Z$. En las marcas entre $V,W$ y entre $A_e,Z$ se exige ventaja superior cero o $\gamma$, con diferencias de longitud y número de $B$ respectivamente $(0,0)$ o $(1,0)$.

Se intercalan en esas marcas los primeros $u$ ordinarios con $XX$ abajo y sus estados reales arriba. Cada bloque doble añadido admite el avance inicial indicado. En efecto a mitad de $XX$ se agrega localmente cero hacia $XX$ o $\beta-\gamma$ hacia $LS$. Los cortes anteriores y posteriores a la marca conservan sus testigos del mismo lado. Esto se sigue del desfase de longitud cero o uno, como en [Tres sobre dos, §5](TRES_SOBRE_DOS.md). Los restantes ordinarios, después del de índice $u+1$, se añaden con $LS$ abajo y ventaja inicial $\beta$. El contacto no se rompe.

## 6. Comprobación finita y conclusión

El control recorre los quince pares $p,r$ con $1\le m\le3$ y $|p-r|\le2$, los dos colores $U$ y cada $e_*$ entre cero y $\min(p-[U=B],r-[U=C])$. Pide por separado las dos entradas de §5, omitiendo la larga cuando $m=1$. Para cada caso se comprueba la existencia de dos listas de §4, con la entrada solicitada para **todos** los índices de la primera. Pueden depender del caso de entrada, pero no del valor concreto de $k$ dentro de ese caso.

Con estas palabras, la bajada de $R$ de [EP, §5](EXTERIORES_PESOS.md) y la entrada de [Extremos](EXTREMOS_TIPOS.md) dan las filas de base. Por la cuenta de [pilas virtuales](TODOS_LOS_TIPOS.md) cada terna exterior a $C$ se paga con sus pesos correctos. Las aristas se pagan al llegar a las hojas y las otras ternas superiores se pagan según sus emparejamientos con la base. La serie y la pureza dan el resultado. $\square$

El [control de las listas](control_estrellas.py) y su [registro](control_estrellas.log) dan 72 casos de entrada corta y 58 de entrada larga. Se verifican 394 y 552 entradas respectivamente. La [revisión independiente](REVISION_ESTRELLAS.md) incluye [otro programa](rev_estrellas.py) y su [registro](rev_estrellas.log) con las palabras de entrada y las marcas.

**Actualización del 19 de diciembre.** La [extensión a aislados arbitrarios](AISLADOS_ESTRELLAS.md) elimina el requisito de reserva en los centros aislados.
