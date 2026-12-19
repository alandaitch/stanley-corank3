# Intersecciones en tres letras de peso intermedio

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Extensión

En [Giros para intersecciones de tres puntos](RECTAS_MIXTAS.md) se puede **suprimir la hipótesis de una terna mixta**. En particular, en el teorema para ternas de [Árboles con rectas compartidas](ARBOLES_RECTAS.md), en cada bolsa basta que haya tres puntos colineales de peso mínimo **o** un máximo único. Se conservan las demás hipótesis, incluidas las cotas sobre los pesos.

En efecto, por §2 de Árboles con rectas compartidas todos los puntos de cualquier intersección pesan menos que el máximo de la bolsa. Si éste es único y no hay tres mínimos colineales, fuera del máximo $f$ necesariamente hay dos clases de pesos $B,C$ con $\beta>\gamma$, de tamaños $b,c$. El caso que faltaba estaba caracterizado por la ausencia de ternas $CCC,BCC,BBC$. Todo enlace tiene tres letras $B$, y
$$
 b\ge3,\quad c\ge1,\quad F=\#BBB\ge1 .
$$
Escribimos $s=\#fBC$, $K$ para el peso de $f$, $L=[BB]$, $X=[BC]$. Las filas $R_j$ de $B$ tienen $j$ letras $B$ anteriores y todas las letras $C$. En ellas solo se paga $F$ con parejas $L$. La fila de $f$ se llama $P$ y contiene el perfil real con sus $s$ mixtas, las parejas puras y las letras restantes. Al escribir potencias de $C$ en $P$ se cierran las parejas necesarias. En toda la nota las parejas puras sobrantes se pueden abrir.

Por (2) de Árboles con rectas compartidas, con $r=3\beta$ y $\tau\in[\rho,\sigma]$,
$$
 3\beta-\gamma\le M=K+r-\tau\le3\gamma .
 \tag{1}
$$
En particular $\beta\le4\gamma/3$.

## 2. La rotación inicial

Usamos el giro de [Giros para BB, §6](BB_GIROS.md) con $y,z,x,y$ como ejes respectivos de los espesores de $R_0,R_1,R_2$ y las filas siguientes. Las tres primeras filas son
$$
 R_0=C^c,\qquad R_1=C^c B,\qquad R_2=C^c L .
$$
Los prefijos de $R_1,R_2$ se miden en $y$, y la pareja de $R_2$ se cierra. Si $b=3$ se puede usar la misma lista $P$ de aquella nota para $s=0,1,2,3$, pues $F=1$ y no puede haber pareja $BB$ en $P$. Para $b\ge4$ tomaremos
$$
 R_3=B C^u B C^{c-u} B,\qquad 0\le u\le c ,
 \tag{2}
$$
con prefijos en $z$ y sin ninguna pareja cerrada. Esta forma recibe la proyección de las tres primeras filas. En efecto, los cortes tras la primera $B$ y antes de la última dan anchuras $\beta,c\gamma+2\beta$ en uno y otro orden, suficientes para las cajas de $R_1$ y $R_2$. En la pieza inicial de $R_0$, trasladada en $z,x$ por $\beta$, se requiere para cada $1\le j\le c-1$ un corte de masa entre $\beta+j\gamma$ y $2\beta+j\gamma$. Tras la $j$-ésima $C$ se tiene precisamente una de esas dos masas. La base anterior a $R_0$ ya proyectaba en su escalera. Desde $R_3$ bastan las ventanas habituales.

## 3. Cuatro letras intermedias

Para $b=4$ se tiene $F=1$ y en $P$ cabe a lo sumo una pareja $BB$. En efecto toda pareja contenida en la terna de tres puntos ya está usada y las demás pasan por el cuarto.

Con $s=0,1,2,3$, respectivamente, elegimos $u=c$ en (2) y ponemos
$$
 P=B C^c L B,\qquad X C^{c-1} L B,\qquad X C^{c-2} X L,\qquad X C^{c-3}XX B .
$$
Como siempre se omiten los términos con exponentes negativos. Desde el corte tras $B C^i$ se procede para la primera lista por la misma posición en $C^c$ o la siguiente si se cerró una pura. En las demás se llega desde $B$ a $X$ y con $1\le i\le c-s+1$ se llega a $X C^{i-1}$ o al siguiente corte de la potencia si se cerró una pareja. Para $s=2$ el índice $c$ usa el final de la segunda $X$, con avance $\beta$. Para $s=3$ los índices $c-1,c$ usan ese mismo final, con avances $\beta,\beta-\gamma$. El corte tras la penúltima $B$ de (2), de masa $2\beta+c\gamma$, alcanza un corte de masa $3\beta+c\gamma$ en las opciones $s=0,1,3$ y el de su misma masa en $s=2$. El extremo total se sirve por el extremo total.

Si $s=4$, tomamos $u=2$ en (2) y $P=XX C^{c-4}XX$. La parte inicial $BCCB$ se compara con $XX$ por los avances $\gamma,0,\beta,0$. En la potencia intermedia sirven la misma posición o la siguiente. Al final $CCB$ llega a $XX$ con avances $\beta,\beta-\gamma,\beta$. En cada caso se han ofrecido todas las puras que puede exigir $P$.

## 4. Desde cinco letras, con $s<b$

Usamos desde $R_4$ hacia arriba las palabras de [Máximos locales, §5](ARBOLES_MAXIMO_LIBRE.md) para $J=k=0$, $s<b$. Recordemos por qué al invertir todo ese tramo se dispone en $R_4$ de la forma
$$
 C^r B B C^{c-r} L,\qquad 0\le r\le c ,
 \tag{3}
$$
donde $r$ es ahora un índice de la palabra. La cola superior se obtiene de $B^{b-s}X^s C^{c-s}$ abriendo las mixtas de dos en dos como $BCCB$ y, si queda una, como $BC$. Hay al menos dos letras $B$ antes de la primera $C$. El transporte de la referencia lleva cada cuenta $j$ de letras $B$ anteriores a una $C$ a $\min(2\lfloor j/2\rfloor,b-1)$. Al bajar hasta cuatro letras $B$ borrando por la derecha y siendo $b-1\ge4$, las cuentas posibles son exactamente un subconjunto de $\{2,4\}$. Tras invertir queda (3) y se puede abrir la primera pareja de letras $B$. A partir de $R_5$ se mantiene la oferta de $\lfloor j/2\rfloor$ parejas en la fila $R_j$.

En (2) ponemos $u=c$. Para el corte después de $B C^i$ con $i\ge r$ usamos el final de $C^r BB C^{i-r}$, con avance $\beta$. Para $i=r-1\ge0$ usamos la primera $B$ de (3), con avance $\gamma$. Para $i\le r-2$ usamos $C^{i+2}$, con avance $2\gamma-\beta\in[0,\beta]$. El corte antiguo tras la segunda $B$ es el de (3) anterior a $L$. Así se entra en (3).

## 5. Desde cinco letras, con $s=b$

Tomamos $P=C^{c-b}X^b$, cerrando las parejas reales de la potencia de $C$. Para $b=5$ usamos
$$
 R_4=C^{c-5} C B C L C C B C .
$$
Para $b\ge6$ ponemos
$$
 R_{b-1}= C^{c-b}
 \begin{cases}
 (CLC)^q C & b=2q+1,\\
 (CLC)^q C B C & b=2q+2.
 \end{cases}
$$
Después de la potencia inicial de $C$, la lectura con todas las $L$ abiertas es una sucesión de $b-1$ parejas $CB$ o $BC$ y una última $C$ suelta. Comparando con $X^b$, cada pareja llega a una mixta con avance interno $\beta$ o $\gamma$ y final cero. La última $C$ llega a la última mixta con avance $\beta$. Esto verifica la ventana a $P$, incluida la posibilidad de puras en su prefijo.

Bajamos borrando una $B$ por paso. Conservamos en $R_j$ la oferta de $\lfloor j/2\rfloor$ parejas para $j\ge5$. Si $b\ge7$, en una lista con más de seis letras $B$ se elimina la individual cuando el número es impar, y una letra de una pareja cuando es par. Llegamos a seis letras en tres parejas. Para pasar a cinco abrimos la primera y quitamos una de sus letras. Para pasar a cuatro quitamos una de la última pareja. Si $b=6$, en $R_5$ ya hay dos parejas y una individual al final de la lista de $B$, y para $R_4$ se retira una de la primera pareja. El paso en sentido creciente cumple la ventana. En las palabras abiertas se agrega una $B$ con avance cero o $\beta$, y si el corte alcanzado divide una pareja superior se toma el fin o el principio respectivamente.

En todos los casos se obtuvo una lista
$$
 R_4=C^r B C^v L C^l B C^q,\qquad r+v+l+q=c.
$$
Los exponentes son no negativos. Usamos (2) con $u=r+v$. Para $B C^i$ con $i\le u$ y $i\ge r$ usamos el corte después de $C^r B C^{i-r}$ de igual masa. Los casos $i<r$ se sirven como en §4. Tras la segunda $B$ de $R_3$, con un total de $j$ letras $C$ leídas, se usa lo siguiente.

- Para $u\le j\le u+l$ se llega a $C^r B C^v L C^{j-u}$ con avance $\beta$.
- Para $j=u+l+1\le c$ se llega al corte anterior a la última $B$ de $R_4$ con avance $\beta-\gamma$.
- Para $u+l+2\le j\le c$ se llega al corte tras la última $B$ con un total de $j-2$ letras $C$ leídas en $R_4$, con avance $2\beta-2\gamma$ entre cero y $\beta$.

Así se alcanza $R_4$ manteniendo cerrada la pareja central si se necesita.

## 6. Oferta de parejas y caras

Para $b\ge5$ las filas ofrecen en total
$$
 1+0+1+\sum_{j=5}^{b-1}\lfloor j/2\rfloor
 =\left\lfloor (b-1)^2/4\right\rfloor-2 .
$$
Se necesita dejar cerrada la pareja de $R_2$ y esto es posible porque $F\ge1$. Para $b=5$ hay a lo sumo dos ternas en $B$, pues dos ternas distintas deben cortarse en un punto y no cabe una tercera. Para $b=6$ se tiene $3F\le6\lfloor5/2\rfloor$ por las incidencias en cada letra. Para $b\ge7$ la oferta alcanza al menos $\binom b2/3$. Con $b=2p+1$ la diferencia multiplicada por tres es $p^2-p-6\ge0$, y con $b=2p$ es $p^2-2p-6\ge0$. Basta contar los pares usados por las ternas. Por tanto se pueden abrir todas las puras sobrantes, sin tocar $R_2$.

Comprobamos las caras como en los §§3 y 5 de Giros para intersecciones. Antes de las losas desde $R_3$ la masa es $D_0=3\beta+c\gamma$. La palabra emitida fuera del enlace comienza por $K$ seguido de las $c$ letras $C$. Se dispone de los cortes efectivos $M+i\gamma$ para $0\le i\le c$, entendiendo siempre que se toma $\tau=r$ para la cara por $z$. Aquí $r=3\beta$ vuelve a ser la masa del enlace.

- Para una caja de $R_1$ con $y<j\gamma$ se tiene $z<\beta$ y $x<2\beta+(c-j)\gamma$ por el traslado de $R_2$. Para $R_2$ se intercambian $x,z$. Con $1\le j\le c$ sirve $M+(c-j)\gamma$, pues $2\beta\le M\le3\beta$.
- En la losa de $R_0$ se tiene $y<\beta$ y $x,z<\beta+(c-1)\gamma$. Sirve $M+(c-1)\gamma$ por $2\beta\le M\le3\gamma\le2\beta+\gamma$.
- En la base dilatada, las coordenadas de un maximal trasladado son $x+1=\beta+(i+1)\gamma$, $z+1=\beta+(j+1)\gamma$, $y+1=\beta+(l+1)\gamma$ con $i+j+l=c-3$. Para el primer eje sirve $M+i\gamma$ porque $\beta+\gamma\le M\le3\gamma$ y $(i+3)\gamma\le2\beta+(i+j+2)\gamma=D_0-y-1$. Para el otro eje se usa $M+j\gamma$.

El resto de las filas tiene al menos tres letras anteriores y sirve la comparación (6) de Árboles con rectas compartidas. El empalme de las ramas es el de esa nota. $\square$

[Revisión independiente](REVISION_RECTAS_MIXTAS.md) y [registro del control](rev_rectas_mixtas.log).
