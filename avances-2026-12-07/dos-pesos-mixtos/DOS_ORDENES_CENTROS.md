# Dos órdenes alternados para un grafo arbitrario de centros

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Teorema

En un matroide simple de rango tres con pesos enteros positivos hay una base $Q$ de $n\ge1$ puntos de peso común $w$ y un conjunto no vacío $T$ de centros. Ninguna recta contiene tres centros. Toda recta mixta de al menos tres puntos es una terna. Se permiten rectas arbitrarias en $Q$.

Designamos un último centro de peso libre. Sea $B$ el peso mínimo de los demás centros, suponiendo que quede alguno. Sea $D$ la máxima diferencia entre sumas de pesos de dos subconjuntos de esos centros con **igual tamaño a lo sumo $n$**.

**Teorema.** Si
$$
 D\le w,\qquad B\ge3w+D, \tag{1}
$$
el vector $h$ del dual de la expansión es una O-sucesión pura. Con un solo centro no hacen falta condiciones.

En particular sirve la franja $[4w,4w+w/n]$ para todos los centros salvo el último. El número de centros y el número de pesos distintos son arbitrarios. Se permiten todas las aristas entre centros marcadas por puntos de $Q$, junto con todas las ternas de un solo centro, compatibles con las hipótesis geométricas. La prueba es a mano.

[Marcas por discrepancia](MARCAS_POR_DISCREPANCIA.md) da un umbral que puede crecer con $n$ sin pedir (1) sobre la dispersión. [Sitios unitarios](SITIOS_UNITARIOS.md) baja el umbral a $w$ con una condición de coloración. Aquí se cambian simultáneamente los centros de todas las posiciones entre filas. Para otros usos de órdenes y posiciones desplazados véanse [Bloques móviles](BLOQUES_MOVILES.md), [Amplitud de parejas](AMPLITUD_PAREJAS.md) y [Tres parejas desplazadas](TRES_PAREJAS_DESPLAZADAS.md).

## 2. Palabras y zonas

Los centros se insertan por peso no decreciente salvo el último. En la fila de un centro hay $m$ letras de centros anteriores y $n$ unidades ordinarias de $Q$. Usamos unidades de $w$ para todas las masas y escribimos $b=B/w$ y $d=D/w$. Una pareja mixta reúne un centro anterior con una unidad. Una pareja ordinaria reúne dos unidades. Las parejas son las dadas por las ternas que completa la fila y se tratan como bloques indivisibles. Sean $h,p$ las cantidades de mixtas y ordinarias de esa fila. Entonces $h\le m$ y $h+2p\le n$.

Al pasar a la fila siguiente se agrega el centro anterior $g$ de peso normalizado $W$. Toda letra presente pesa a lo sumo $W$, y $W\ge b\ge3$. Solo una pareja mixta puede exceder $W$. Por el [lema de zonas](G2_CON_PESOS.md), para cada una de masa $u+1$ en la palabra nueva e inicio $s$ basta evitar cortes viejos en
$$
 (s,s+u+1-W)\subseteq(s,s+1).
$$
En toda palabra la distancia entre dos cortes es cero, uno o al menos dos. Por eso una pareja mixta en el primer lugar es segura. También es segura en el último lugar por reflexión, que cambia un avance $v$ por $W-v$.

## 3. Las primeras filas

Trabajamos primero hasta $m=n+1$ inclusive, o hasta el final si éste llega antes. Damos a cada uno de los primeros $n+1$ centros que puedan figurar como letras un sitio propio entre $n+1$ sitios ordenados. Se conserva el sitio desde la llegada. En cada fila las $h$ mixtas usan una unidad en su sitio. Entre los otros sitios se omite la unidad del primero y se da una a cada uno de los demás. De esos últimos agrupamos los primeros $2p$ de dos en dos y escribimos la pareja en el primero de cada par. Las unidades que quedan van sueltas. Esta regla es la de [Un sitio más](N_MAS_UN_SITIOS.md), aquí con letras más pesadas.

Después de los primeros $j$ sitios se han escrito $j-1$ o $j$ unidades para $1\le j\le n+1$. El único posible exceso después de la omisión procede de una pareja todavía no compensada. Para una mixta en destino, leemos desde el lado en que $g$ no precede a su sitio, invirtiendo si hace falta. El número de unidades en los sitios anteriores en esa lectura difiere a lo sumo en uno entre las dos filas, también por complementos. La masa de centros anteriores en esa lectura es la misma. Por tanto el corte antiguo de entrada al sitio es $s$, $s+1$ o $s-1$. En cualquiera de los tres casos la separación de cortes de §2 excluye toda la zona.

Cuando existe la fila $m=n+1$ debemos obtener en ella la forma H del apartado siguiente. Elegimos de antemano el orden de los $n+1$ sitios poniendo primero los $h$ centros que reciben las mixtas en esa fila y los demás después. En esa única fila escribimos las $h$ mixtas al inicio y adoptamos el resto de H tal como se indica abajo, sin exigir la regla de la omisión para ese resto. La comprobación anterior sigue valiendo para las mixtas. En efecto, en el sitio $j\le h$ hay $j-1$ unidades antes y $j$ hasta el final del sitio. En la otra lectura se usan sus complementos. Fuera de esos sitios no hay zonas que verificar.

## 4. Alternancia a partir de $n+1$ letras de centro

La forma H se usa para $m=n+1,n+3,\ldots$ y la forma L para $m=n+2,n+4,\ldots$. En estas filas se dispone de todos los centros individuales necesarios. Usamos $X$ para una mixta, $U$ para un centro individual, $q$ para una unidad y $Y$ para una pareja ordinaria. Las letras de centro de las $X$ son exactamente las exigidas en la fila. Los $U$ pueden ordenarse libremente. No se conserva su orden entre filas.

**H.** Escribimos
$$
 X^h\ (YUU)^p\ (qU)^{n-h-2p}\ U^{m-n}.
$$
Si un corte de H tiene $k\le n$ centros y $c$ unidades, contando las que llevan las mixtas, se cumple
$$
 k\le c\le k+2. \tag{2}
$$
En efecto después de las mixtas cada bloque de la forma $YUU$ o $qU$ aumenta los dos totales por igual y temporalmente puede adelantar las unidades en dos. Tras esos bloques solo importa para (2) la frontera de $n$ centros.

**L.** Si $h<n$, escribimos
$$
 UU\ X^h\ (UYU)^p\ (Uq)^{n-h-2p}\ U^{m-n-2}.
$$
Si $h=n$ escribimos
$$
 UU\ X^{n-1}\ U^{m-n-2}\ X.
$$
La última mixta queda en el extremo. Para todo corte con $1\le k\le n$ se cumple
$$
 k-3\le c\le k-1. \tag{3}
$$
Tras el adelanto inicial de dos centros, cada bloque $UYU$ o $Uq$ restablece la diferencia dos y durante el bloque la diferencia vale de uno a tres. Las letras finales añadidas después de completar los bloques ya están más allá de $k=n$. En el caso $h=n$, antes de la cola de individuales ya se han escrito $n+1$ centros.

## 5. Comparación de zonas

Siempre que dos prefijos cuenten $k\le n$ centros, la diferencia absoluta de las masas aportadas por los centros es a lo sumo $d$. Si uno tiene un centro más, su masa de centros supera a la del otro en al menos $b-d$, siempre que el menor recuento sea a lo sumo $n$. Para esta última afirmación quitamos una letra del prefijo mayor. Por (1),
$$
 d\le1,\qquad b-d\ge3.
$$

**De H a L.** Queda por comprobar cada mixta del tramo tras $UU$. En su inicio hay $k$ centros y $k-2$ unidades con $2\le k\le n$. En efecto, se han dejado a lo sumo $n-1$ mixtas en ese tramo. Todo corte viejo con $k$ centros tiene al menos $k$ unidades por (2). Su masa supera a $s$ en al menos $2-d\ge1$. Todo corte viejo con $k-1$ centros tiene a lo sumo $k+1$ unidades. Su masa es a lo sumo
$$
 s-(b-d)+3\le s .
$$
Todos los cortes con menos o más centros quedan del lado respectivo por monotonía. Existen cortes con ambos recuentos intermedios porque ningún bloque contiene dos centros.

**De L a H.** La primera mixta es segura. En el inicio de cada otra hay $k$ centros y $k$ unidades con $1\le k\le n-1$. Un corte viejo con $k$ centros tiene a lo sumo $k-1$ unidades por (3), así que mide a lo sumo $s-1+d\le s$. Uno con $k+1$ centros tiene al menos $k-2$ unidades. Por tanto mide al menos
$$
 s+(b-d)-2\ge s+1.
$$
Otra vez se descartan todos los cortes por monotonía. Esto prueba cada transición, incluso en saturación y en igualdad en (1).

## 6. Entrada

El inicio es el de [Marcas por discrepancia, §5](MARCAS_POR_DISCREPANCIA.md). Antes de dilatar, la proyección del ideal monocromo de la base, de grado máximo $n-3$ en rango tres, cabe en la escalera de cualquier orden de unidades y parejas ordinarias. Para rango inferior se usa el vacío. Las palabras de centros usan exactamente las masas de los rayos de cada contracción. Las ventanas permiten agregar todas las losas con su pureza y serie por el [Teorema 1 de la raíz](../../RESULTADO.md). $\square$

[Revisión independiente](REVISION_DOS_ORDENES_CENTROS.md).
