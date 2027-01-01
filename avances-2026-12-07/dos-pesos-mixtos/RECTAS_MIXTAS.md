# Giros para intersecciones de tres puntos no monocromas

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Hipótesis

Tomamos el árbol de [Árboles con rectas compartidas](ARBOLES_RECTAS.md), con **todas** las intersecciones de tres puntos colineales. Usamos sus cotas (2) con $k_R=3$, que incluyen en particular el caso de sus cotas (1). Se conservan las hipótesis de tres pesos y de rectas largas. Queremos sustituir la exigencia local de tres puntos colineales en la clase mínima.

**Teorema.** En una bolsa en que falte esa terna, basta que se cumplan las condiciones siguientes.

- El máximo $K$ de la bolsa es único, en un punto $f$. Fuera de él hay $b$ letras $B$ de peso $\beta$ y $c$ letras $C$ de peso $\gamma$, con $\beta>\gamma$.
- Hay una terna de tipo $BCC$ o $BBC$.

Se pueden hacer estos reemplazos en cualquier número de bolsas. Así, por ejemplo, bajo las condiciones de peso indicadas se permiten ternas compartidas $BCC$ sin ninguna otra terna en su bolsa.

## 2. La parte inicial si hay una terna $BCC$

Por el §2 de la referencia ningún enlace contiene a $f$. En ausencia de $CCC$ todas las rectas tienen a lo sumo tres puntos y todo enlace tiene masa $r\ge\beta+2\gamma$. Los símbolos $x,y,z$ designan ejes, con altura $y$ en las caras. Escribimos $R_j$ para la fila de $B$ con $j$ letras $B$ anteriores y $P$ para la de $f$. Denotamos las parejas $[CC],[BC]$ por $S,X$.

Usamos las filas virtuales de [Máximos locales, §§4–5](ARBOLES_MAXIMO_LIBRE.md), incluyendo la variante de [BC completo](BC_COMPLETO.md). Esas construcciones permiten orientar $R_1$ con su única $B$ al final, sola o en una $X$, o bien usar $C^{c-1} B C$ con las puras permitidas en el prefijo. Si $b=1$, se lee $P$ por $R_1$ y se pone el bloque de la única $B$ al final. Las ventanas y los cupos desde esa fila quedan tal cual. Solo necesitamos una pareja $S$ cerrada al comienzo de $R_0$. Como hay al menos una terna $BCC$, $c\ge2$ y la capacidad de $R_0$ es $\lfloor c/2\rfloor\ge1$, podemos asignar una de las parejas a esa fila. Si se necesita más de una se agrupan las restantes dentro de las $c-2$ letras siguientes.

La base dilatada de las $C$ recibe $R_0$ con espesor en $x$, prefijos en $z$ y sufijos en $y$. De $R_1$ en adelante los espesores van en $y$ y los prefijos en $z$. La proyección en $x,z$ de la pieza inicial entra en $R_1$ por el giro de Máximos locales, §4, y BC completo, §2, intercambiando los nombres $y,z$ de esas pruebas. La posición de la $S$ cerrada en $R_0$ no cambia esa verificación, pues se usaba la cota $z<(c-1)\gamma$. El ideal resultante tiene la serie y la pureza requeridas por esas mismas construcciones. No conservamos las caras del enlace de dos letras de aquellas referencias.

## 3. Las caras si hay una terna $BCC$

Para un enlace $R$ y $\tau\in[\rho,\sigma]$ conservamos exactamente la palabra emitida por [Árboles con rectas compartidas, §4](ARBOLES_RECTAS.md). Es $K$ seguido de los pesos fuera de $R$ y de $f$ en orden no decreciente, pues al retener tres y leer en orden se puede elegir emitir en ese orden cuando se distinguen las tres letras de $R$. Precisamos esta identificación a continuación. Las primeras $c-\#(R\cap C)$ letras después de $K$ son de peso $\gamma$. Esto se sigue de que, al leer todas las letras $C$, si son al menos tres se emiten todas salvo tres. Las letras $C$ aún retenidas y ajenas a $R$ se emiten al completarse la lectura de las letras $B$ de $R$ si se leen éstas antes de las demás $B$. Si $c=2$ se lee una $B$ de $R$ entre las tres primeras. En todos los casos las $B$ ajenas al enlace se leen después de tener las tres letras de $R$ retenidas.

Para las losas de $R_1$ en adelante el control de las caras por (6) de esa referencia es válido porque ya hay $c+1\ge3$ letras anteriores. Falta la pieza inicial de masa $D_0=c\gamma+\beta$. Medimos $y$ antes de los traslados en el eje de ese nombre. Para la cara por $x$ con parámetro $\tau$ pedimos un corte $q$ con $x<q+r-\tau\le D_0-y-1$. Para la de $z$ se coloca $z$ en vez de $x$ y se usa $\tau=r$. Abreviamos $M=K+r-\tau$. Se tiene
$$
 \beta+\gamma\le r-\gamma\le M\le3\gamma .
$$
Disponemos de cortes efectivos $M+i\gamma$ para $0\le i\le c-2$, pues $R$ no es $CCC$.

En la losa $R_0$ todo corte propio tiene masa $j\gamma$ con $2\le j\le c-1$, por la pareja inicial. En su caja,
$$
 x<\beta,\qquad z<j\gamma,\qquad y<(c-j)\gamma .
$$
El corte efectivo $M+(j-2)\gamma$ es al menos $j\gamma$ y $\beta$ y a lo sumo $(j+1)\gamma\le j\gamma+\beta$. Sirve para ambas caras. Si $c=2$ esta losa es vacía.

Los maximales del tramo dilatado de las $C$ satisfacen
$$
 x+1=\beta+(i+1)\gamma,\qquad z+1=(j+1)\gamma,\qquad y+1=(l+1)\gamma,\qquad i+j+l=c-3.
$$
Para $x$ usamos $M+i\gamma$, que alcanza $x+1$ y no supera $(i+3)\gamma\le\beta+(i+j+2)\gamma=D_0-y-1$. Para $z$ usamos $M+j\gamma$ con $\tau=r$ y la misma cota con $i,j$ intercambiados. Quedan obtenidas ambas caras con sus condiciones sobre las primeras letras.

## 4. Si no hay $BCC$ pero hay $BBC$

Ponemos $J=\#BBC>0$, $F=\#BBB$ y $s=\#fBC$. Escribimos $L=[BB]$. Ahora $b\ge2$ y todo enlace tiene masa al menos $2\beta+\gamma$. Por las cotas (2) de Árboles con rectas compartidas,
$$
 2\beta\le M=K+r-\tau\le3\gamma .
$$
En particular $\beta\le3\gamma/2$. Ninguna fila $R_j$ necesita parejas $S$.

La base de las $C$ recibe $R_0=C^c$ con espesor en $x$ y luego $R_1=C^{c-1}X$ con espesor en $z$, prefijos en $y$ y sufijos en $x$. Para $R_0$ podemos tomar prefijos en $z$ y sufijos en $y$. De $R_2$ en adelante se toman espesores en $y$ y prefijos en $z$. Si $b=2$ se lee $P$ por $R_2$. Es el segundo giro de [Giros para BB, §2](BB_GIROS.md) intercambiando $y,z$. Las condiciones de proyección en ese giro sirven para las palabras siguientes de la fila con dos letras $B$:
$$
 X C^{c-2}X,\qquad X C^{c-1}B,\qquad X C^{c-2}BC,\qquad
 B C^p B C^{c-p}\quad(p=c\ \text{o}\ c-1).
 \tag{1}
$$
Se ignoran los exponentes negativos. Para la cuarta palabra los cortes $\beta+i\gamma$, $0\le i\le p$, incluyen el primero, el último necesario y los de todos los intervalos intermedios del segundo giro. En $P$ se permiten los cierres de $CC$ dentro de la potencia de $C$ siempre que quede el inventario requerido. Al usar la cuarta opción en $P$ elegimos $p=c$, de manera que los saltos de las parejas puras de $C$ no dejan dos posiciones consecutivas sin corte. Con $b=2$ se tiene $J=1$ y en $P$ no hay una pareja $BB$, pues la terna $BBC$ ya utiliza ese par. Se puede tomar la cuarta, segunda o primera palabra de (1) según $s=0,1,2$.

Para $b\ge3$ debemos conseguir una palabra de (1) en $R_2$ después de haber pagado precisamente una mixta en $R_1$. Lo hacemos en los dos apartados siguientes.

### Si $J\ge b-1$

El reparto de Giros para BB da una mixta en $R_1$ y una o dos en $R_2$. Para dos sirve directamente su §3. Para una sirve su §4 salvo la opción $s=0$, $k=1$, que allí empleaba el primer giro. En ese caso usamos
$$
 R_{b-1}=X C^{c-1}B^{b-2},\qquad P=L C^c B^{b-2}.
 \tag{2}
$$
Se abren las puras sobrantes, también la $L$ inicial si hace falta. Tras $X C^i$ se llega a $L C^i$ con avance $\beta-\gamma$ o al corte siguiente con avance $\beta$ si se cerró una pareja de $C$. Tras $j\ge1$ letras de la potencia final de $B$ se usa en $P$ la posición $j$ o $j-1$ de la potencia correspondiente con avance $\beta$ o cero. Los cupos puros de $P$ son máximos. En la bajada se quitan las letras $B$ desde la derecha y queda $X C^{c-1}B$ en $R_2$.

### Si $1\le J\le b-2$

Para $b=3$ tenemos $J=1$ y $F=0$. Tomamos $R_2=B C^c B$ y, en orden $s=0,1,2,3$, elegimos
$$
 P=B C^c L,\quad X C^{c-1}L,\quad X C^{c-2}X B,\quad X C^{c-3}XX .
$$
Para la primera se llega desde $B C^i$ a la misma posición, o al corte siguiente si se cerró una pareja $CC$. Para las otras se llega desde $B$ a $X$ y para $1\le i\le c-s+1$ se usa $X C^{i-1}$ o el corte siguiente si se tapó ése con una pareja pura. En $s=2$ el índice $c$ usa el final de la segunda $X$, con avance $\beta$. En $s=3$ ese mismo final sirve para los índices $c-1,c$ con avances $\beta,\beta-\gamma$. El extremo total se sirve siempre por el extremo total. Las parejas puras de $P$ alcanzan.

Para $b\ge4$ utilizamos desde $R_3$ hasta $P$ las palabras del §5 de Giros para BB con $J'=J-1\le b-3$, que toleran dejar sin cerrar las dos $B$ de $R_2$. Siguen alcanzando para $F$ porque $3F+J'\le\binom b2$ y en los tamaños cuatro y cinco no cambia el límite por incidencia. No se necesita ningún cupo de $CC$ en las filas de $B$. Cuando $J'>0$ y $s=0$ se puede utilizar (2) hasta $R_{b-1}$ y deshacer la única mixta en la bajada que pida el reparto para $J'$. Las fórmulas se usan como palabras numéricas con ese parámetro. La demanda del perfil de $P$ no cambia.

Precisamos la forma que puede tener $R_3$ en esta aplicación. Es una de
$$
 C^r B C^{p-r} L C^{c-p}\quad(0\le r\le p),
 \qquad X C^{p-1} L C^{c-p},\qquad p=c\ \text{o}\ c-1 .
 \tag{3}
$$
La letra $r$ en esta fórmula es un índice local. Se puede abrir $L$. En efecto, si $s<b$ se conserva hasta $R_3$ una pareja de letras $B$ en el extremo de la bajada de Máximos locales, §5. Con $J'=0$ el transporte de las $B$ deja al menos dos juntas al inicio y se borran por la derecha. Se invierten todas las palabras desde $R_3$ si hace falta. Con $J'>0$ hay al menos dos juntas al final, pues el tramo transportado tiene $b-1\ge3$ letras $B$ antes del transporte, con al menos dos después de la última $C$ de dicho tramo. Si no queda $C$ en el tramo, todas las $B$ exteriores a la mixta quedan juntas. Si aún hay mixta en $R_3$ es la $X$ inicial. Así vale (3) con $p=c$. Para $s=b$ se usa BC completo. La pareja final está seguida por una sola $C$ al borrar las $B$ exteriores desde la izquierda y, si queda la mixta, ésta inicia la palabra. Esto da (3) con $p=c-1$.

Ahora tomamos $R_2=B C^p B C^{c-p}$. En el primer caso de (3), desde $B C^i$ con $i\ge r$ se usa $C^r B C^{i-r}$ de igual masa. Para $i=r-1\ge0$ se llega a $C^r B$ con avance $\gamma$. Para $0\le i\le r-2$ se usa $C^{i+2}$ con avance $2\gamma-\beta\in[0,\beta]$. En el segundo caso desde $B$ se usa $X$ y para $1\le i\le p$ se llega a $X C^{i-1}$ de igual masa. Tras la segunda $B$ de $R_2$ se llega al final de $L$ en ambas palabras de (3) con avance $\beta$, que se mantiene en la cola. Así se verifican las ventanas incluidas las parejas cerradas. No se paga ninguna mixta en $R_2$, se pagan $J-1$ desde $R_3$ y la restante en $R_1$.

## 5. Verificación de las caras en la segunda construcción

Desde $R_2$ hay $c+2\ge3$ letras anteriores y se aplica (6) de Árboles con rectas compartidas. En la pieza inicial la masa es $D_0=2\beta+c\gamma$ y las dos primeras filas han producido traslados en $x,z$. Como cada enlace tiene a lo sumo una $C$, por la misma lectura de §3 hay cortes efectivos $M+i\gamma$ con $0\le i\le c-1$.

En $R_0$ se tiene $x<\beta$, $z<\beta+j\gamma$, $y<(c-j)\gamma$ en la caja de un corte $j\gamma$, con $1\le j<c$. Usamos $M+(j-1)\gamma$ para cualquiera de los dos ejes, siempre poniendo $\tau=r$ para $z$. Ese valor es al menos $\beta+j\gamma$ y a lo sumo $(j+2)\gamma\le2\beta+j\gamma$. En $R_1$ se tiene $z<\beta$, $x<\beta+(c-j)\gamma$, $y<j\gamma$ con $1\le j<c$, y se usa $M+(c-j-1)\gamma$. Si $c=1$ ambas losas son vacías.

Antes de ellas el tramo dilatado de las $C$ tiene ahora, en un maximal, $x+1=\beta+(i+1)\gamma$, $z+1=\beta+(j+1)\gamma$, $y+1=(l+1)\gamma$ con $i+j+l=c-3$. Sirven $M+i\gamma$ y $M+j\gamma$ respectivamente para las dos caras, puesto que para el primero
$$
 \beta+(i+1)\gamma\le M+i\gamma\le(i+3)\gamma
 \le2\beta+(i+j+2)\gamma=D_0-y-1
$$
y para el otro se intercambian $i,j$. Se han verificado (4) y (5) de Árboles con rectas compartidas con las palabras y las primeras letras exigidas. El transporte de esa nota permite mezclar ambas construcciones y las originales en cualquier orden en el árbol. $\square$

[Revisión independiente](REVISION_RECTAS_MIXTAS.md) y [registro del control](rev_rectas_mixtas.log).
