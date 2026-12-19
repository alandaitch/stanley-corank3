# Máximos locales arbitrariamente grandes en un árbol

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado parcial

En el marco de [Árboles sin privado](ARBOLES_SIN_PRIVADO.md), sea $m$ el peso mínimo global, $\sigma$ la mayor masa de los pares de intersección y $H=\sigma-m$. Conservamos
$$
 \sigma\le3m,\qquad K_Q=\max_{p\in Q}w_p\ge H
$$
para toda bolsa $Q$. No se impone cota superior a $K_Q$. Llamamos altas a las letras de peso al menos $H$. Enraizamos el árbol de modo que en cada bolsa distinta de la raíz haya una letra alta fuera de su par con el padre. Esta condición es automática en las bolsas con $K_Q>2m$.

Suponemos a lo sumo tres pesos en cada bolsa y rectas de cuatro o más puntos de la bolsa contenidas en la clase de peso mínimo local. En las bolsas con $K_Q>2m$ distintas de la raíz pedimos alguna de estas condiciones adicionales.

- Los pesos del par con el padre son los dos menores de la bolsa, contando multiplicidades.
- Hay un único punto $f$ de peso $K_Q$ y los demás se reparten en $b$ letras $B$ y $c$ letras $C$, con pesos respectivos $\beta>\gamma$. El par con el padre es $BC$. Escribimos $J=\#BBC$, $F=\#BBB$, $s=\#fBC$. Basta una de las siguientes desigualdades:
$$
 J\ge b-1,\qquad s<b,\qquad b\ge10 .
$$
También se cubre el caso $s=b$, $J\le b-2$ si
$$
 F\le \sum_{j=1}^{b-1}
 \left\lfloor\frac{j-1-\mathbf1_{j\ge b-J}}2\right\rfloor . \tag{1}
$$

**Teorema.** Bajo estas hipótesis el vector $h$ del dual de la expansión es una O-sucesión pura.

La segunda condición se consigue cambiando el eje de inserción de la primera $B$. No se requiere que al comenzar la pila el par $BC$ sea el primer par. No queda demostrado aquí el caso de una bolsa no inicial con máximo arbitrariamente grande y par de enlace $BB$ cuando hay letras $C$ más livianas, ni toda la excepción pequeña de (1).

## 2. El pegado con letras grandes

Usamos las caras (2) y (3) de Árboles sin privado. Como todas las ramas hijas tienen una letra alta fuera del par de intersección, solo hace falta el §6 de esa nota. Para la cara por $z$ de un nodo basta mantener la del par con el padre. Nunca se usa la cara por $z$ de la raíz. En la cara por $x$ para un par de masa $r$ se mantienen las palabras para cada $\tau\in[2m,\sigma]$. Cuando $r<\tau$ pedimos que la primera letra de la palabra por $x$ no exceda la primera de la del par con el padre por $z$, si se trata del mismo par. Esta comparación solo se usa al entregar una rama a su padre.

Revisamos el único lugar del pegado en que se usaba una cota para todos los pesos. En la notación del §4 de aquella nota, el primer lado $A$ presenta una cara por $x$ con palabra $U$ para su intersección con $B$. El segundo presenta una cara por $z$ con palabra $V$ cuya primera letra pesa $v\ge H$. Para cada corte positivo $t$ de $U$ la construcción del §6 da un corte $q$ de la nueva palabra con
$$
 0\le q+r-\tau-t\le v. \tag{2}
$$
Esto sigue valiendo sin cota global. Los desplazamientos antes de mover letras están entre $2m-\sigma\ge-m$ y $2H-2m\le H$, pues solo se sustituyen letras de pares. Las letras movidas para reparar tramos negativos son de pesos en $[m,H]$ o, al final, en $[m,v]$ por la condición sobre primeras letras de la rama $B$.

La comparación (2) basta también en la pieza desplazada de $A$. En efecto, antes de trasladar, la cara por $x$ da $x<d_A-s$ y $E_U(x)\le d_A-y-1$, donde $s$ es aquí la masa de la intersección del pegado. Tomamos $t=E_U(x)$. Como la masa exclusiva de $B$ es al menos $v$, resulta $q+r-\tau\le D-y-1$ para la masa total $D$. El rectángulo central y la pieza de $B$ se comprueban literalmente como en la referencia. Por lo tanto basta justificar las caras locales.

## 3. Una bolsa con máximo grande

Las bolsas de máximo a lo sumo $2m$ se resuelven por el §3 de Árboles sin privado. En las restantes obtendremos un certificado con última losa de espesor $K=K_Q$ en el eje $z$. De momento basta la pila por pesos de [Tres pesos](TRES_PESOS_TODAS_LAS_TERNAS.md), con la base dilatada habitual. Si el peso es único, el ideal dilatado sirve con (1) de Árboles sin privado cuando hay una intersección, pues $2K\le\sigma\le3m$.

La cara por $x$ con (3) de aquella nota es automática para **cualquier** par $R$ pendiente de la bolsa y cualquier palabra de los pesos individuales fuera de $R$. De hecho toda la proyección $x,y$ cabe en la última escalera. Para cada rectángulo de anchura $t$ de esa escalera se tiene $x<t$ e $y<d_Q-K-t$. Basta un corte entre $t+\tau-r$ y $t+\tau-r+K$. Lo hay porque cada salto mide a lo sumo $K$ y
$$
 t\le d_Q-K-m\le d_Q-\tau.
$$
Si el extremo inferior del intervalo es negativo, se toma el cero, pues $r-\tau\le m$. Se puede empezar por una letra de peso $K$ cuando interese.

Si el par con el padre tiene los dos pesos menores, la cara por $z$ usa los pesos restantes en orden inverso de inserción. Su primera letra pesa $K$. Este hecho incluye la base monocroma dilatada por [Bolsas sin cota, §2](BOLSAS_SIN_COTA.md). En la raíz no se necesita esta comprobación. Falta el par $BC$ del segundo caso.

## 4. Girar después de la primera letra de la clase intermedia

Sometemos la base de $C$ a las filas $R_j$ de $B$, con $j=0,\ldots,b-1$ letras $B$ anteriores, y después a la fila $P$ del máximo $f$. Si $b=1$ el argumento que sigue usa $P$ directamente en lugar de $R_1$. En ese caso la única $B$ puede ponerse en un extremo de $P$, sola o junto con una $C$ en un bloque mixto, con los demás bloques de $C$ en cualquier orden.

Para $b\ge2$ basta realizar las cantidades virtuales de [Dos primeras, §1](DOS_PRIMERAS.md) con un requisito adicional. La única $B$ de la fila $R_1$ debe estar en un bloque extremo, como individual o en $X=[BC]$. Invirtiendo todas las palabras desde $R_1$ en adelante si hace falta, suponemos que ese bloque es el último. Las ventanas se conservan por complementos.

Insertamos la primera $B$ con espesor en $x$ sobre la dilatación de la clase $C$, según [Extremos](EXTREMOS_TIPOS.md). Desde la segunda $B$ se usará el espesor en $z$ y los prefijos se medirán en $y$. Comprobamos que la proyección $x,y$ de la primera pieza cabe en la escalera de $R_1$.

- La losa de $R_0$ satisface $x<\beta$ e $y<(c-1)\gamma$. El corte anterior al último bloque de $R_1$ mide $c\gamma$ o $(c-1)\gamma$ y sirve, pues la masa de $R_1$ es $c\gamma+\beta$. Si $c=1$, la primera pieza es vacía.
- Un maximal del ideal inicial dilatado tiene $x=\beta+(i+1)\gamma-1$, $y=(j+1)\gamma-1$ después del traslado, con $i+j\le c-3$. Se necesita un corte en $[(j+1)\gamma,(c-i-1)\gamma]$. Ese intervalo contiene las dos primeras posiciones consecutivas en unidades de $\gamma$, ambas a lo sumo $(c-1)\gamma$. El prefijo de $C$ en $R_1$ tiene al menos $c-1$ letras y bloques de una o dos, luego contiene un corte del intervalo.

En la pieza de $C$ y la primera $B$ ya tenemos la cara por $z$ para el par $BC$ con la palabra de $c-1$ letras $C$. La escalera de $R_0$ domina la proyección $z,y$, tiene anchura a lo sumo $(c-1)\gamma$ y cada corte propio es una suma de letras $C$. Para $c=1$ usamos la palabra vacía. Cada inserción siguiente por $z$ antepone su peso a la palabra de la cara. Al final, la primera letra es $K$ como se pedía. No se ha alterado ninguna contribución a la serie.

## 5. Forzar el bloque extremo

Suponemos $b\ge2$. Definimos $k$ como el mínimo entero de [Exteriores, §5](EXTERIORES_PESOS.md) con $bk-\binom{k+1}2\ge J$. Tomamos el reparto habitual de mixtas en las filas $R_j$,
$$
 h_j=\min(j,k-1)+\mathbf1_{j\ge b-u},\qquad
 u=J-b(k-1)+\binom k2
$$
si $k>0$ y $h_j=0$ para $k=0$. Las capacidades de parejas puras $BB,CC$ alcanzan por [Revisión de Dos primeras, §1](REVISION_DOS_PRIMERAS.md), salvo el posible sacrificio en (1) que se comprueba aparte. En todo momento se pueden abrir las puras sobrantes.

### Si $J\ge b-1$

Aquí $h_1=1$. Para $k\le s$ la construcción de [Cinco tipos en tres colores, §§3–4](CINCO_TIPOS_TRES_COLORES.md) conserva en cada fila el prefijo de $h_j$ mixtas. En particular la de $R_1$ está en un extremo.

Para $k>s$ usamos las fórmulas de [Revisión de Dos primeras, §5](REVISION_DOS_PRIMERAS.md). La lista inferior con $k$ mixtas empieza por $X^k$, o bien lleva
$$
 X^{k-1} C^\varepsilon X C^{e-\varepsilon} B^{b-k-1},
 \qquad e=c-k,\quad\varepsilon=e\bmod2.
$$
Con $k\ge2$ mantenemos siempre la primera $X$. En la primera bajada de mixtas se deshace la última, vecina de la eventual $C$ suelta. A partir de allí las mixtas restantes forman el prefijo y se deshacen por la derecha. Si $k=1$ y $s=0$ podemos tomar directamente
$$
 P=C^c B^b,\qquad R_{b-1}=C^{c-1}X B^{b-2}.
$$
Los cortes de las primeras $c-1$ letras suben como máximo $\gamma$ al cerrar las puras en $P$. Desde el final de $X$ se usan los cortes de $B^b$ en la misma posición o una $\beta$ más arriba. Las demás $B$ se retiran del final y queda $X$ en el extremo de $R_1$.

### Si $J\le b-2$ y $s<b$

Aquí $h_1=0$, $k=0$ o $1$. En $k=1$ y $s=0$ usamos las dos palabras recién indicadas. Cuando se deshace $X$ todavía queda al menos una $B$ y se preserva el extremo derecho.

En el resto separamos un prefijo común de $k$ mixtas. En la cola de $P$ quedan $p=b-k$ letras $B$ y $q=c-k$ letras $C$. Para pasar a la cola de $R_{b-1}$ eliminamos una $B$ mediante el transporte de [Cinco tipos en tres colores, §3](CINCO_TIPOS_TRES_COLORES.md). Una letra $C$ precedida por $j$ letras $B$ pasa a tener $g(j)$ letras $B$ delante, con $g$ no decreciente y $g(j)\in\{j-1,j\}$. Así cada corte inferior abierto se sirve en su posición o una $\beta$ más arriba en la cola superior abierta. Si el testigo divide una pareja superior se usa su final o su inicio, respectivamente. Las letras $C$ consecutivas quedan consecutivas.

- Para $k=0$ tomamos $P=B^{b-s}X^s C^{c-s}$ y $g(j)=\min(2\lfloor j/2\rfloor,p-1)$. Abrimos las $X$ de a dos como $BCCB$ y una última, si sobra, como $BC$. Todas las $C$ se pueden agrupar salvo una como máximo. La primera $C$ está precedida por al menos dos $B$, pues $b-s\ge1$, y si $s=0$ se tiene $b\ge2$. Queda por tanto una $B$ inicial en la cola inferior. Los pares de $B$ contados desde la izquierda permanecen juntos. En la bajada se borran las $B$ desde la derecha.
- Para $k=1$ tomamos $P=X C^{c-s} X^{s-1} B^{b-s}$. En la cola abrimos las mixtas de a dos como $BCCB$ empezando desde el extremo derecho, con una primera $CB$ si hay una cantidad impar. Se pueden emparejar las $C$ dejando la eventual suelta al principio de la cola. La última $C$ de la cola, cuando existe, está seguida por al menos dos $B$. Si no hay mixtas en la cola esto se sigue de $p=b-1\ge2$ y en caso contrario la última mixta aporta además una $B$. Usamos el transporte reflejado
$$
 g(j)=\max\bigl(0,p-1-2\lfloor(p-j)/2\rfloor\bigr).
$$
Queda una $B$ final y las parejas de $B$ contadas desde la derecha están juntas. Al bajar se borran por la izquierda de la cola. La única $X$ se deshace cuando corresponde por el reparto $h_j$, liberando una $C$ junto a la eventual suelta de la cola y dejando al menos una $B$ en su extremo derecho.

En ambos casos se conservan los máximos de las puras y se llega a $R_1$ con la $B$ en un extremo.

### Si $J\le b-2$ y $s=b$

Tomamos $P=X^k C^{c-b} X^{b-k}$, con el mismo prefijo común de $k$ mixtas y el orden de apertura desde la derecha de la última regla. La última $C$ está seguida por una $B$. Para $p=b-k\ge2$ cada posición utilizada cumple $j\le p-1$. Aplicamos
$$
 g(j)=\max\bigl(0,p-2-2\lfloor(p-1-j)/2\rfloor\bigr).
$$
Equivale al transporte reflejado en las primeras $p-1$ letras $B$, manteniendo la última aparte. Esta última es una individual fija en el extremo derecho. Las demás se bajan como en la segunda regla y se mantienen todos los cupos de $CC$. Con $j$ letras $B$ en $R_j$, para $j\ge1$ se conserva la individual y se pueden cerrar $\lfloor(j-1-h_j)/2\rfloor$ puras de ese color. Como $h_j=\mathbf1_{j\ge b-J}$, se obtiene exactamente la oferta de (1).

Para ver que desde $b=10$ esta oferta $C_0$ basta siempre, usamos $3F+J\le\binom b2$. Si $b=2p$,
$$
 C_0=(p-1)^2-\lceil J/2\rceil,\qquad
 3C_0-\binom b2+J\ge p^2-6p+3\ge-2.
$$
Si $b=2p+1$,
$$
 C_0=p(p-1)-\lfloor J/2\rfloor,\qquad
 3C_0-\binom b2+J\ge p^2-5p+1\ge-2 .
$$
Se usó $J\le b-2$ y $p\ge5$. En ambas paridades la integralidad da $C_0\ge F$. La condición adicional del §4 queda demostrada en todos los casos anunciados. $\square$

[Revisión independiente](REVISION_ARBOLES_MAXIMO_LIBRE.md). El [complemento del caso saturado](BC_COMPLETO.md) suprime todas las excepciones de la alternativa BC con máximo único.
