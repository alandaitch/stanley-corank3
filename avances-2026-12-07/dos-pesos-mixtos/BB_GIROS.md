# Giros para el enlace BB con el padre

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado parcial

En [Árboles con máximo libre](ARBOLES_MAXIMO_LIBRE.md) admitimos la opción siguiente para una bolsa con máximo único $f$ de peso $K>2m$. Los demás puntos son $b\ge2$ letras $B$ y $c\ge1$ letras $C$ de pesos $\beta>\gamma$. El par común con el padre es de tipo $BB$. Conservamos las demás hipótesis del teorema sobre el árbol, las masas de sus intersecciones y la geometría. En particular
$$
 2\beta\le\sigma\le3m,\qquad \gamma\le\beta\le3\gamma/2.
$$

**Teorema.** La conclusión vale siempre para $b\ge3$. Con $b=2$ vale salvo, a lo sumo, cuando los dos puntos de $B$ forman una terna con $f$ y no hay ternas de tipo $BCC$.

Escribimos $J=\#BBC$, $Y=\#BCC$, $F=\#BBB$, $s=\#fBC$. Las filas de centros de $B$ son $R_j$, con $j=0,\ldots,b-1$ letras $B$ anteriores y todas las $C$. La fila de $f$ se llama $P$. Escribimos $L=[BB],S=[CC],X=[BC]$. Las potencias de $B,C$ permiten cerrar las puras necesarias. Usamos la misma base dilatada de $C$, el reparto de mixtas $h_j$ y las capacidades de Máximos libres, §§4–5. En particular $h_j$ vale cero para $J=0$. En otro caso, para el menor $k$ con $bk-\binom{k+1}2\ge J$ y $u=J-b(k-1)+\binom k2$,
$$
 h_j=\min(j,k-1)+\mathbf1_{j\ge b-u}.
$$
Las filas son virtuales. Solo hay que pagar las cantidades totales de parejas de cada tipo en las filas de $B$, y en $P$ el perfil del emparejamiento real.

Buscamos la cara por $z$ para el par $BB$. La última losa tendrá espesor $K$ en $z$, de modo que todas las caras por $x$ se tienen por [Máximos libres, §3](ARBOLES_MAXIMO_LIBRE.md). Los giros solo afectan a las primeras inserciones. La serie y la pureza siguen en cada giro de la inclusión de la proyección en la escalera siguiente.

## 2. Dos maneras de recibir la fila con dos letras intermedias

Llamamos $T$ a la primera fila con dos $B$, es decir, $R_2$ o $P$ si $b=2$. Anteponemos la construcción en $C$ y las dos primeras letras $B$. Tras cada paso el ideal de antes se traslada en el espesor de la nueva losa. En $T$ el espesor va en $z$ y el prefijo se mide en $y$. Se pueden invertir $T$ y todas las palabras posteriores a la vez. Las siguientes disposiciones bastan para el empalme. En todas se permiten las aperturas de puras, excepto donde dos letras se piden individuales.

### Primer giro, espesores $x,x,z$

Tomamos $R_0$ de puras de $C$. En $R_1$ ponemos su única $B$ al principio, en $X$ si $h_1=1$ y sola en otro caso. El eje de los prefijos de $R_1$ es $y$ y el de los sufijos $z$. Para la transición desde $R_0$, cada corte de masa $j\gamma$ con $1\le j\le c-1$ tiene testigo en la posición de masa $\beta+j\gamma$ de $R_1$ abierto en las puras. Si divide una pura se retrocede a su inicio. El primer bloque $X$, cuando existe, termina en $\beta+\gamma$.

Al pasar a $T$ basta que haya cortes en estos intervalos:
$$
 \begin{array}{ll}
 [(c-1)\gamma,c\gamma] & (R_0),\\
 [c\gamma+\beta-\gamma,c\gamma+\beta] & (R_1),\\
 [i\gamma,(i+1)\gamma]\quad(1\le i\le c-2) & (\text{base dilatada}).
 \end{array} \tag{1}
$$
En efecto en la losa de $R_0$ se tiene $x<2\beta$, $y<(c-1)\gamma$, en la de $R_1$ se tiene $x<\beta$, $y<c\gamma+\beta-\gamma$, y en la base los dos traslados suman $2\beta$ en $x$. En la base se usa la cota por grado de [Máximos libres, §4](ARBOLES_MAXIMO_LIBRE.md). Si $R_0$ termina con una $S$ se puede bajar su extremo inferior a $(c-2)\gamma$. Si $R_1$ termina con una $S$ se puede bajar el suyo a $c\gamma+\beta-2\gamma$.

Sirven las palabras
$$
 C^c\,B\,B,\qquad C^{c-1}\,B\,B\,C,\qquad C^{c-1}\,X\,B .
$$
Las dos letras $B$ consecutivas de las primeras dos listas son individuales. En la primera palabra se usan los cortes de masas $c\gamma,c\gamma+\beta$. En la segunda, los de masas $(c-1)\gamma,(c-1)\gamma+\beta$. En la tercera, los de masas $(c-1)\gamma,c\gamma+\beta$. El prefijo de puras de $C$ sirve a la base incluso con todas sus parejas cerradas. Para $c=1$ se omite la losa vacía de $R_0$.

También sirve $C^c L$ si $R_1$ termina con una $S$, usando el corte $c\gamma$ para ambas losas por $\beta\le2\gamma$. Sirve $C^{c-2}L S$ si $R_0$ termina con una $S$, pues para $R_1$ se usa $(c-2)\gamma+2\beta$ y para $R_0$ el prefijo de $c-2$ letras. En esta última variante se necesita que las posiciones $i,i+1$ indicadas en (1) tengan al menos una disponible. Se cumple incluso para $i=c-2$ por el final de ese prefijo. La usaremos solo con $c\ge3$.

### Segundo giro, espesores $x,y,z$

Ponemos $R_1$ con la $B$ al final, en $X$ si $h_1=1$ y sola en otro caso. Sus prefijos se miden por $z$ y los sufijos por $x$. Recibe la proyección sobre $x,z$ como en [Máximos libres, §4](ARBOLES_MAXIMO_LIBRE.md), intercambiando los ejes allí indicados. Para que la proyección en $x,y$ entre en $T$, basta tener cortes en
$$
 [\beta,\beta+\gamma],\quad
 [\beta+(c-1)\gamma,\beta+c\gamma],\quad
 [\beta+i\gamma,\beta+(i+1)\gamma]\quad(1\le i\le c-2).
 \tag{2}
$$
La primera condición recibe $R_1$, con $y<\beta$ y $x<c\gamma+\beta-\gamma$. La segunda recibe $R_0$ desplazada en $y$. La tercera recibe la base desplazada en $\beta$ en ambos ejes. Para $c=1$ se omiten las condiciones de las piezas vacías.

Las palabras
$$
 X C^{c-2} X,\qquad
 X C^{c-1} B,\qquad
 X C^{c-2} B C
$$
sirven cuando los exponentes son no negativos. El corte tras la primera $X$ sirve al primer intervalo. El final del tramo consecutivo de $C$ sirve al segundo y los saltos internos son de una o dos letras iguales. En la segunda palabra se puede intercambiar el papel de los extremos invirtiendo la lista completa y a la vez intercambiando las funciones de $x,y$ en la pieza anterior.

### La cara conservada

En ambos giros, antes de añadir $T$, la primera pieza tiene la cara por $z$ con la palabra $C^c$ del complemento del par $BB$. La anchura de $z$ en $R_1$ es a lo sumo $c\gamma$ por la posición del bloque que contiene su $B$. En las otras piezas la cota es inmediata. Para cada maximal, $x\ge\gamma-1$, ya sea por la dilatación, por la anchura de una losa o porque en un rectángulo de escalera toda anchura positiva alcanza al menos $\gamma$. De aquí $z+y\le c\gamma+2\beta-\gamma-2$ y basta el siguiente múltiplo de $\gamma$ en la palabra $C^c$. Cada paso por $z$ antepone el nuevo peso a la lista de esa cara. En particular al final la primera letra pesa $K$.

## 3. Dos mixtas en $R_2$

Sea $b\ge3$ y $J\ge 2b-3$. Se tiene $h_1=1$ y $h_j\ge2$ para $j\ge2$. Buscamos $R_2=X C^{c-2} X$ para usar el segundo giro.

Si $s\ge2$ apartamos dos $X$ comunes de todas las filas desde $R_2$ hasta $P$. En efecto, en [Cinco tipos en tres colores, §§3–4](CINCO_TIPOS_TRES_COLORES.md) para $k\le s$, o [Revisión de Dos primeras, §5](REVISION_DOS_PRIMERAS.md) para $k>s$, esas dos mixtas comunes se pueden poner al principio y conservar al descender hasta $R_2$. En el segundo caso, si hay una $C$ suelta fuera de las mixtas se deshace primero la última $X$, sin tocar esas dos. Trasladamos una de las comunes al otro extremo de todas estas palabras. Cada corte interior se traduce por la misma masa en ambas filas y los nuevos extremos coinciden o usan el aumento total. Para $s=1$ se aparta una $X$ común y se aplica la rama $k>s$ con cero mixtas superiores a la parte restante. En esa parte se conserva una $X$ extrema al bajar hasta $R_2$, como en Máximos libres, §5. Reponemos la común por el otro extremo.

Para $s=0$ damos palabras directas. Si $k\ge3$ ponemos $e=c-k$, $d=b-k-1$ y
$$
 R_{b-1}=X^{k-2} C^e B^d XX.
$$
Si $k$ es par tomamos
$$
 P=(LS)^{(k-2)/2} C^e B^{d+1} S L .
$$
Si $k$ es impar usamos
$$
 P=(LS)^{(k-3)/2} L C^{e+1} B^d S L .
$$
Antes del aumento de masa, cada $XX$ llega a $LS$ con avance interior $\beta-\gamma$. En la rama par se agrega una $B$ al término de la potencia central. En la impar, la $X$ precedente y las $e$ letras $C$ llegan a $L C^{e+1}$ con aumentos $\beta-\gamma$ o $\beta$, pues tras $X C^j$ sirve $L C^j$ o el siguiente corte si se cerró una pura. En las dos ramas los últimos $XX$ llegan a $SL$ con la ventaja inicial $\beta$, así el incremento interior es $\gamma$. Se conservan las capacidades de puras de $P$ y $R_{b-1}$.

Para bajar se eliminan las $B$ no mixtas cuando se conserva la cantidad de mixtas. Para $k\ge4$ la primera bajada de mixtas retira la última de la potencia inicial de $X$ y las demás bajadas, sin $B$ exteriores, respetan los dos extremos. Si $k=3$ se deshace la primera $X$ de las dos últimas, dejando una en cada extremo. Una $C$ liberada tras las $B$ puede quedar separada de las $e$ letras iniciales. Si $e$ es par no hay pérdida. Si es impar, $c$ es par y se puede perder una pura en cada fila entre $R_2$ y $R_{b-1}$. La oferta usual para $CC$ es $\sum_j(c/2-\lceil h_j/2\rceil)$. Su exceso sobre $bc/2-J$ es $\sum_j\lfloor h_j/2\rfloor=b-2$, suficiente para todas esas pérdidas. La desigualdad $Y\le bc/2-J$ se obtiene contando pares $BC$.

Queda $k=2$, es decir $J=2b-3$. Ponemos $p=b-3$, $q=c-2$. Si $p=0$ tomamos $R_2=X C^q X$ y $P=L C^{q+2} B$. Cada corte tras $XC^i$ alcanza $LC^i$ o el siguiente corte si se cerró una pura, con avance $\beta-\gamma$ o $\beta$. Si $p>0$ necesariamente $q\ge1$ por $J\le c\lfloor b/2\rfloor$. Usamos
$$
 R_{b-1}=X C B^p C^{q-1}X,\qquad
 P=L S B^{p-1} C^q L .
$$
Tras $X$ se llega a $L$ y tras $XC$ al final de $LS$, llevando ya ventaja $\beta$. Tras la $j$-ésima de las $B$, $1\le j\le p$, se usa el corte tras $j-1$ letras de $B^{p-1}$, o el siguiente si estaba perdido, con aumento cero o $\beta$. Tras todas las $B$ se ha igualado la masa y en $C^{q-1}$ se usa el mismo corte o el siguiente en $C^q$. Se conservan las capacidades de $P$. En la bajada solo se retiran las $B^p$ centrales. Si $q$ es impar no se pierde ninguna pareja de $C$ y si es par alcanza el mismo margen $b-2$ de la cuenta anterior.

## 4. Una mixta en $R_2$

Sea $b-2\le J<2b-3$. Entonces $h_2=1$ y $h_j\ge1$ para $j\ge2$. Con $s=0$ y $k=1$ usamos
$$
 P=C^c B^b,\qquad R_{b-1}=C^{c-1}X B^{b-2}
$$
como en Máximos libres. La mixta se conserva hasta $R_2=C^{c-1}X B$, aceptada por el primer giro. Con $s=0$ y $k=2$ usamos $P=LS C^{c-2}B^{b-2}$, $R_{b-1}=XX C^{c-2}B^{b-3}$. En la primera bajada de mixtas se deshace la segunda $X$, aún antes de $R_2$. Queda $R_2=X C^{c-1} B$ como pide el segundo giro.

Si $s\ge1$ separamos una mixta común hasta $R_2$. Tras quitarla, se trabaja con $b'=b-1,c'=c-1,s'=s-1$ y el parámetro $J'=\max(0,J-b+1)$. En $R_j$ con $j\ge2$ quedan $j-1$ letras intermedias y $h_j-1$ mixtas, exactamente el reparto de [Máximos libres, §5](ARBOLES_MAXIMO_LIBRE.md) para estos parámetros. Allí $J'\le b'-2$. Si $c'=0$ solo quedan potencias de $B$ y no se precisa ninguna elección. En otro caso usamos las palabras de la rama $s'<b'$ de ese apartado o las de [BC completo](BC_COMPLETO.md) para $s'=b'$. Se conservan las ventanas de esa construcción desde la fila con una $B$ hasta la superior. Las filas $R_0,R_1$ se toman directamente para el giro sin exigir una transición lineal de $R_1$ a $R_2$. Se repone la mixta en el extremo que deja $R_2=X C^{c-1}B$ o $X C^{c-2}BC$, invirtiendo la lista residual si es necesario.

Los cupos de $BB$ se mantienen. Solo en la aplicación de BC completo se permite perder alguna pura de $C$. En ese caso $s=b$, por lo que $Y\le b(c-1)/2-J$ por pares y $Y\le b\lfloor(c-1)/2\rfloor$ por emparejamientos. En las filas $j\ge2$ con la mixta repuesta se ofrecen $\lfloor(c-1-h_j)/2\rfloor$ parejas $CC$ y en las dos primeras se conservan las capacidades usuales. Si $c$ es par la oferta total alcanza al menos $b(c-2)/2$ menos el número de filas con $h_j=2$. Para explicitar la cuenta, si llamamos $n_2$ a ese número y $n_1$ al de filas con una mixta, $n_1+2n_2=J$. La oferta, incluso reservando una $C$ en todas las filas, vale $b(c-2)/2-n_2$. Como $n_2\le J-b+1$ cuando $J\ge b-1$, llega a la cota por pares cuando $J\ge b$. Si $J=b-1$ o $b-2$ tenemos $n_2=0$ y basta la cota por emparejamientos. Para $c$ impar, la oferta aun reservando en todas las filas es $b(c-1)/2-n_1-n_2\ge b(c-1)/2-J$.

## 5. Ninguna mixta en $R_2$

Sea $0\le J\le b-3$. Si $s<b$ usamos las mismas palabras que en el enlace BC de Máximos libres, §5. En el caso $k=0$ la primera $C$ de la cola está precedida antes del transporte por al menos dos $B$. Como $b\ge3$, se conservan al menos dos al principio después del transporte. La bajada conserva ese extremo. Para $k=1$ el tramo final de $B$ queda de longitud al menos dos por el transporte reflejado, pues $b\ge4$. Si $s=0$ y $k=1$ también se ve en $C^{c-1}X B^{b-2}$. La caída de la única mixta se produce dejando al menos dos letras $B$. Queda por tanto $R_2=C^c B B$ o su inversa. Si $s=b$, [BC completo](BC_COMPLETO.md) conserva hasta $R_2$ las dos últimas letras $B$ consecutivas antes de la $C$ final. En efecto $p=b-k\ge3$ en las palabras $W_p$ de esa nota. Queda $R_2=C^{c-1} B B C$.

En ambos casos el primer giro sirve si no se exige cerrar las dos $B$ en $R_2$. Salvo $b=3,F=1$ hay oferta para $F$ aun dejando abierto ese bloque. En efecto, con $J\le b-3$ la oferta para $BB$ en $j\ge3$ vale
$$
 \sum_{j=3}^{b-1}\lfloor j/2\rfloor-\#\{j\text{ par}:b-J\le j\le b-1\}.
$$
Para $b\ge6$ se comprueba que alcanza a $\lfloor(\binom b2-J)/3\rfloor$ como se detalla a continuación. Con $b=2p$ es $p(p-1)-1-\lfloor J/2\rfloor$. Triplicando y restando $\binom b2-J$ queda al menos $p^2-3p-1\ge-1$ para $p\ge3$. Con $b=2p+1$ es $p^2-1-\lceil J/2\rceil$ y la misma diferencia vale al menos $p^2-2p-3\ge0$. Para $b=4$ hay como máximo una terna en $B$ y para $b=5$ como máximo dos, pues dos ternas distintas en cinco puntos deben cortarse en exactamente un punto y no admiten una tercera. Las respectivas ofertas alcanzan esas cantidades. En $b=3$ solo falta $F=1$.

## 6. Cuando los tres puntos intermedios forman una terna

Supongamos $b=3,F=1$. Se tiene $J=0$ y en $P$ no hay parejas puras de $B$.

Con $Y>0$ y $s<3$, tomamos la palabra de §5 con $R_2=C^c L$ e imponemos una $S$ al final de $R_1$. Las capacidades de $CC$ son máximas en todas las filas y sirve el primer giro. Con $Y>0$ y $s=3$, usamos
$$
 R_2=C^{c-2}L S,\qquad P=X C^{c-3} X X ,
$$
imponiendo una $S$ en $R_0$ al final. Las parejas de $C$ en $P$ se cierran hasta la cantidad necesaria. Tras una $C$ de posición $j$ en el prefijo inferior se alcanza el final de $X C^{j-1}$ o el corte anterior si estaba perdido, con avance $\beta$ o $\beta-\gamma$. Tras $L$ se llega al final de la segunda $X$ con avance $\gamma$ y tras la primera de las dos $C$ finales se usa el mismo corte con avance cero. Se conservan las ofertas puras en las tres filas de $B$. La $S$ final de $R_2$ se puede abrir, pues fue solo una notación de capacidad. Para el primer giro importa el cierre al final de $R_0$.

Con $Y=0$ elegimos los ejes $z,y,x,z$ en las respectivas filas $R_0,R_1,R_2,P$. Ponemos
$$
 R_0=C^c,\qquad R_1=C^c B,\qquad R_2=C^c L .
$$
En $R_1$ y $R_2$ medimos el prefijo por $z$. La pieza de $R_0$ cabe en $R_1$ por proyección tanto sobre $z,x$ como sobre $z,y$. En la losa de $R_0$ el corte $2\gamma$ sirve porque $z<\beta\le2\gamma$ y cada una de las otras coordenadas es menor que $(c-1)\gamma$. En la base trasladada por $\beta$ en $z$, para cada maximal con coordenadas anteriores $(i+1)\gamma-1$ en $z$ y $(j+1)\gamma-1$ en el otro eje, con $i+j\le c-3$, sirve el corte $(i+3)\gamma$ porque $\gamma\le\beta\le2\gamma$. Si $c=1$, la pieza inicial es vacía. Para $R_2$ la nueva losa de $R_1$ cabe por el corte $c\gamma$ y las antiguas piezas por la inclusión anterior con una $\beta$ añadida al sufijo. La proyección $z,y$ resultante está en la escalera de $C^c L$. Esto da la cara por $z$ con la palabra $C^c B$ del complemento de $BB$, pues todo corte propio de $C^c L$ ya es corte de esa palabra.

Para $s=0,1,2,3$ respectivamente tomamos
$$
 P=B C^c B B,\quad X C^{c-1} B B,\quad
 X C^{c-2} B X,\quad X C^{c-3} X X ,
$$
con prefijos en $y$ y sufijos en $x$. Se omiten las opciones con $s>c$. Los extremos llevan una $B$ o una $X$, así que los cortes después del primer bloque y antes del último reciben respectivamente las losas de $R_1$ y $R_2$. La pieza de $R_0$ quedó trasladada por $\beta$ en $x$ y en $y$. Por tanto para cada corte $j\gamma$ de su escalera basta encontrar en $P$ un corte de masa entre $\beta+j\gamma$ y $2\beta+j\gamma$, con $1\le j\le c-1$. Para $s=0$ o $1$ se usa la correspondiente posición de $C$ o el siguiente corte si se cerró la pura. Para $s=2$ se hace lo mismo hasta la última $C$ aislable antes de la $B$, que da ya la posición de índice $c-1$ contando la $C$ de la primera $X$. Para $s=3$ se cubre así hasta $c-2$ y para $c-1$ se usa el final de la segunda $X$ de masa $2\beta+(c-1)\gamma$. La proyección del ideal de $C$ anterior a $R_0$ ya estaba contenida en su escalera. Esto termina el empalme.

## 7. Dos letras intermedias

Si $b=2$ y $f$ no está en una terna con las dos letras de $B$, en $P$ quedan las opciones $C^c B B$, $X C^{c-1} B$ o $X C^{c-2} X$ según $s$. Sirven los dos giros de §2 con $h_1=J$. Si $f$ está con ambas letras de $B$, se tiene $J=0$. Para $Y>0$ colocamos una $S$ al final de $R_1$ y usamos $P=C^c L$ con el primer giro.

El caso $b=2$, $fBB$ y $Y=0$ no se cubre por esta construcción. Por ejemplo con $c=1$ el ideal ordinario de las tres letras anteriores a $f$ es una caja de anchuras $\beta,\beta,\gamma$. Si $f$ se inserta por $z$ y se requiere la cara del par $BB$ en ese mismo eje, la caja debe tener anchura $z$ a lo sumo $\gamma$. En esta caja las otras dos anchuras son $\beta,\beta$, que no caben en ninguna proyección prescrita por los dos rayos de masas $2\beta,\gamma$. Es una obstrucción a ese último paso concreto y no a la conjetura. $\square$

[Revisión independiente](REVISION_BB_GIROS.md) y [registro](rev_bb_giros.log).
