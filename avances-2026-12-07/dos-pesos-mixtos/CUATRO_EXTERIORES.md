# Una recta de ordinarios y cuatro marcas exteriores

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado y notación

En un matroide simple de rango tres hay una recta $M$ con $m$ ordinarios y sin marcas. Los demás puntos son $k$ ordinarios y cuatro marcas de pesos enteros positivos arbitrarios. Todos los ordinarios tienen el mismo peso entero positivo $w$. Ponemos $n=m+k$.

**Teorema.** Si las cuatro marcas tienen rango tres, basta
$$
 m\ge6k+4
$$
para que el vector $h$ del dual de la expansión sea una O-sucesión pura. No hay hipótesis sobre las secantes. Si las cuatro son colineales basta $m\ge14k+2$ por [RECTA_TRANSVERSAL](RECTA_TRANSVERSAL.md). La prueba es a mano.

Para las cuatro de rango tres usamos nombres $u,p,q,v$. Si hay una terna colineal, elegimos $u,p,v$ en esa terna y $q$ fuera. Si no hay terna usamos cualquier orden. En ambos casos $p,q,v$ son independientes. Llamamos $a$ al peso de $u$. Para dos marcas $x,y$ denotamos por $d_{xy}$ la cantidad de ordinarios de su recta. Una recta distinta de $M$ encuentra a lo sumo un ordinario de $M$. Por eso $d_{xy}\le k+1$.

Cada marca exterior ve los $n$ ordinarios en grupos sobre rectas que pasan por ella. Hay al menos $m-k$ grupos unitarios. En efecto, cada punto de $M$ tiene su recta por la marca y a lo sumo $k$ de esas rectas contienen además un ordinario exterior. La suma de tamaños de los grupos no unitarios es a lo sumo $2k$, pues cada uno tiene al menos la mitad de sus ordinarios fuera de $M$.

Para una composición de masa $W$ usamos la escalera con rectángulo de lados $L,W-L$ en cada corte propio $L$. Las longitudes indican cotas estrictas de exponentes. Usamos el [pegado por tres vértices](../h-salto/CUBO.md) y la preparación de la pared superior de [RECTA_LARGA](../h-salto/RECTA_LARGA.md). Si $a$ es grande ponemos $v$ después del pegado de $u,p,q$. Si es pequeño mantenemos $u$ en el núcleo del pegado de $v,p,q$.

## 2. Cuando $a\ge(k+1)w$

### 2.1. El pegado de tres marcas

Usamos ejes $X,Y,Z$ con umbrales de las marcas $p,q,u$ respectivamente. Sus pesos son $P,Q,a$. Por la elección de los nombres son independientes. El núcleo inicial consta de los $n$ ordinarios. Aplicamos RECTA_LARGA, §§3 y 4. El resultado sobre los ordinarios y $p,q,u$ es un ideal puro. La pared de $u$ es una escalera en $X,Y$ de masa $nw$, con clases de tamaños $hw$ para los grupos de $h$ ordinarios de $u$. El grupo de $up$ va primero y el de $uq$ último cuando existen, medidos desde $X$.

Precisamos el orden de esa escalera en el caso de cuatro marcas sin terna. Si $d_{uv}>0$, queremos que después del grupo de $uv$ haya exactamente
$$
 b=d_{uq}+k+1
$$
unidades de masa, contadas en múltiplos de $w$. Ponemos primero desde la derecha el grupo de $uq$ si lo hay, luego $k+1$ grupos unitarios y luego el de $uv$. Los demás grupos no unitarios pueden ir a la izquierda del tramo central de RECTA_LARGA, con el de $up$ al principio cuando exista.

Esta disposición se puede imponer en la preparación de aquella nota. Cada grupo de $h\ge2$ usa $h$ unidades en los trozos emparejados del primer piso y la pared. Se prepara una parte de $h-1$ contra el extremo exterior del trozo y una unidad hacia el centro. Un grupo unitario que se quiera fijar se empareja con una unidad. Todos los grupos no unitarios suman a lo sumo $2k$. Los unitarios apartados son a lo sumo $k+1+3$ contando también los posibles grupos unitarios de $up,uq,uv$. El resto de las cadenas iniciales de aquella nota consume a lo sumo $2k-2$ unidades si $k\ge1$, por su fórmula (1). La suma es a lo sumo $5k+2<m+k-1$. Queda tramo central no vacío, y los cortes, las aristas y los testigos se conservan como allí. Si $k=0$, los ordinarios forman una recta. Se aplica directamente CUBO para núcleo de rango dos con el mismo orden, posible por $m\ge4$.

### 2.2. La proyección antes de añadir $v$

Llamamos $t$ a un corte de la pared de $u$, en unidades de $w$. La proyección del ideal pegado en $X,Y$ está contenida en la unión de los rectángulos de lados
$$
 P+tw,\qquad Q+(n-t)w .\tag{1}
$$
Se toman los cortes propios y se permiten también $t=0,n$ con las siguientes precisiones.

En la zona $X\ge P,Y\ge Q$ se usa la pared de $u$ con la traslación $(P,Q)$. Incluye la proyección del núcleo ordinario por CUBO. Si $X<P$, la longitud en $Y$ es a lo sumo $Q+(n-d_{up})w$ por la arista de $u,p$. Si $d_{up}>0$ basta el primer corte propio $t=d_{up}$ de (1). Si $d_{up}=0$ añadimos $t=0$. Cuando $Y<Q$ se usa de la misma manera $t=n-d_{uq}$, que puede ser $n$. Esto explica exactamente los cortes de (1) que hacen falta.

Para insertar $v$ como losa perpendicular a $Z$ basta una escalera de las clases de su contracción en el conjunto ya construido, de masa $P+Q+a+nw$, que tenga para cada $t$ pedido un corte propio $L$ en
$$
 P+tw\le L\le P+tw+a .\tag{2}
$$
La cota de ambos lados da la inclusión de (1). La losa con espesor el peso de $v$ y la traslación del ideal previo en ese peso dan cierre por divisores, pureza y la serie por borrado y contracción.

### 2.3. Alinear el grupo de $uv$

Si las marcas no tienen terna, en la escalera de $v$ ponemos primero la clase de $p$, de masa $P+d_{vp}w$, y última la de $q$, de masa $Q+d_{vq}w$. En medio van la clase de $u$ y los demás grupos de ordinarios. El primer corte supera $P$ en a lo sumo $a$ y el último alcanza al menos $P+nw$ porque $d_{vq}w\le a$. Cada salto entre cortes debido a un grupo ordinario es a lo sumo $a$.

Queda el salto de $a+d_{uv}w$ por la clase de $u$. Si $d_{uv}=0$ también es a lo sumo $a$. En otro caso ponemos a la derecha de esa clase exactamente $b-d_{vq}$ grupos unitarios, además de la clase final de $q$. Es posible porque $k+1\le b\le2k+2$ y hay al menos $m-k-3$ grupos unitarios no comprometidos por las tres marcas. Las posiciones antes y después del salto son
$$
 P+(n-b-d_{uv})w,\qquad P+(n-b)w+a .
$$
Por tanto solo podrían incumplir (2) los $t$ estrictamente entre $n-b-d_{uv}$ y $n-b$. No hay ninguno. Ese es el interior de la clase de $uv$ en la pared de $u$.

Si las marcas $u,p,v$ son colineales, en la escalera de $v$ ponemos primero la clase conjunta de $p,u$, de masa $P+a+d_{up}w$, y última la de $q$, de masa $Q+d_{vq}w$. Ahora todos los $t$ requeridos cumplen $t\ge d_{up}$ por §2.2. El primer corte no supera $P+tw+a$. Los saltos intermedios son ordinarios y el último corte alcanza $P+nw$. Esto prueba (2) en ambos casos.

## 3. Cuando $a\le(k+1)w$

Usamos ahora como vértices $p,q,v$ sobre los ejes $X,Y,Z$ respectivamente. El núcleo $D$ consta de los $n$ ordinarios y $u$, con masa $W=a+nw$. Construiremos un ideal puro $G$ para el núcleo. Tiene $k$ pisos de espesor $w$ sobre $Z$ y al final una losa de espesor $a$.

### 3.1. Frecuencias y losa final

Retiremos por un momento los $k$ ordinarios de fuera de $M$ en un orden cualquiera. Después quedan $M$ y $u$. Su serie se realiza por el producto de la escalera de las $m$ letras de masa $w$ en $X,Y$ y el intervalo de longitud $a$ en $Z$, por borrado y contracción de $u$ sobre la recta. Usaremos ese producto trasladado $kw$ en $Z$.

Para los $k$ pisos de masa $W-sw$, $1\le s\le k$, bastan las siguientes frecuencias de partes por la [fórmula de las escaleras](../../avances-2026-11-28/estrategia/PROPUESTA.md).

- En cada piso hay una parte de $u$, de masa $a+j_s w$. Tomamos los valores $0,\ldots,h-1$ de cada grupo de $h$ ordinarios por $u$, quitando $m$ ceros. En efecto, cada uno de los $m$ grupos que llega a $M$ conserva uno de sus ordinarios sin borrar. Los otros se agotan. Quedan $k$ valores que ordenamos de mayor a menor. Bajan a lo sumo una unidad por paso.
- Por cada recta de ordinarios de $D$ distinta de $M$ y que evita a $u$, de tamaño $h\ge3$, se ponen las partes de tamaños $h-1,\ldots,2$ en unidades de $w$. Esa recta conserva a lo sumo un ordinario sin borrar. Las unidades sueltas se fijan por la masa.

Si $k>0$, la altura final $j_k$ es a lo sumo uno. En efecto, las etiquetas positivas $z_i=\sum_h(h-i)^+$ de la torre satisfacen $z_1\le k$ y decrecen estrictamente. Además, para cualquier grupo de $h$ ordinarios por $u$ se tiene $j_s\ge(h-s)^+$ por sus propias entradas.

En el piso $k$ no dejaremos partes ordinarias de tamaño mayor que uno. Entonces la proyección del producto final cabe en ese piso. Para cada corte $iw$, $1\le i\le m-1$, de la escalera de $M$ necesitamos un corte en $[iw,iw+a]$. Antes de la parte de $u$ hay unidades y después también. Si van $l$ unidades antes, para $i\le l$ sirve $iw$. Para $i>l$ sirve $iw+a$, pues la parte de $u$ termina en $(l+j_k)w+a\le iw+a$. Los testigos son propios. Cuando $k=0$ usamos solo el producto.

### 3.2. Distribuir las cadenas que acaban antes del piso $k$

Suponemos $k\ge1$. La escalera de la contracción por $v$ sobre $D$ será la pared superior $B_v$ en $X,Y$. La clase de $u$ pesa $a+d_{uv}w$. Cada clase puramente ordinaria de tamaño $h\ge2$ viene de una recta por $v$ con esos $h$ ordinarios y sin $u$. En $D$ es una recta de ordinarios distinta de $M$. Apartamos sus demandas para el primer piso.

Para las demás rectas ordinarias que piden partes de tamaño mayor que uno usamos intervalos de ancho fijo durante los $k$ pisos. Para una de tamaño $h\ge3$, sea $b=h-1$. En los $k$ ordinarios de fuera de $M$ hay al menos $b$ de sus puntos. Por disjunción de pares,
$$
 2\le b\le k,\qquad \sum b(b-1)\le k(k-1).
$$
Necesitamos $b-1$ pisos consecutivos de una franja de ancho al menos $b$ para colocar $b,b-1,\ldots,2$. Queremos dejar el piso $k$ en unidades.

Ordenamos los $b$ de mayor a menor. En una franja ponemos tantos como quepan en $k-1$ pisos, midiendo la duración de cada uno por $b-1$. Al no entrar el siguiente, empezamos otra franja. El ancho de cada una es su primer $b$. Si hay franjas, $k\ge2$. Cada franja no final usa al menos $(k-1)/2$ pisos, pues si el siguiente pide más, también el primero de la franja los pidió. Si el siguiente pide menos o igual, usamos el fallo de entrada. Por tanto $\sum b(b-1)$ sobre la franja cubre al menos $(k-1)/2$ por el ancho de la siguiente. El ancho total es a lo sumo $k+2k=3k$.

En cada franja la parte activa va al principio y después se completa con unidades. Mientras baja de tamaño se suelta una unidad por su derecha. Al cambiar de cadena se puede pasar desde la última pareja directamente a otra parte de tamaño al menos dos contra el mismo inicio. Solo se suprimen cortes. Cuando no hay otra cadena se deja todo en unidades. En cada paso los cortes de la franja se apoyan en su misma posición o $w$ más adelante en el piso anterior, y al llegar al piso $k$ todas las franjas tienen solo unidades.

### 3.3. La pared de $v$ y el primer piso

Preparamos intervalos de igual masa en la pared de $v$ y el primer piso de $G$. Los situaremos en dos zonas de masa constante a izquierda y derecha de un tramo central de unidades. La zona izquierda conserva su origen en los pisos sucesivos. La derecha se desplaza $w$ a la izquierda por paso, al acortarse el tramo central. Dentro de la zona izquierda las partes que se acortan empiezan en el extremo izquierdo de su intervalo y sueltan por la derecha. En la zona derecha se refleja la regla.

- Para cada clase puramente ordinaria de $v$ de tamaño $h\ge2$ ponemos en el primer piso una parte de $h-1$ y una unidad hacia el centro. En cada piso $s$ la parte contra el extremo exterior mide $h-s$ mientras esa cantidad sea al menos dos. En el resto se dejan unidades. Esto paga precisamente las demandas apartadas. Al llegar al piso $k$ hay solo unidades en esos intervalos, pues $h\le k+1$.
- Si la clase de la recta $vp$ o $vq$ es una sola unidad la fijamos también en ambos lados de la comparación.
- Para la clase de $u$ tomamos un intervalo de masa $a+\max(d_{uv},j_1)w$. En la pared ponemos la clase y las unidades necesarias para completarlo. En el piso ponemos la parte de $u$ con su primer incremento y a lo sumo una unidad hacia el centro, pues $j_1\ge d_{uv}-1$. En los pisos posteriores usamos $j_s$ y completamos con unidades.
- Agregamos las franjas de §3.2 a la zona izquierda, junto al centro. En la pared emparejamos todo su ancho con unidades.

Colocamos la clase de $vp$ y su intervalo primeros desde la izquierda cuando existen. Si la clase incluye a $u$, la clase y la torre van contra ese extremo. Análogamente, la clase de $vq$ se coloca última a la derecha cuando existe. Son clases distintas por independencia de $p,q,v$. Los demás intervalos pueden ir a la izquierda antes de las franjas.

Se usaron, aparte de $a$, a lo sumo $2k$ unidades para clases puramente ordinarias de tamaño al menos dos, dos para los extremos unitarios, $k+1$ para el intervalo de $u$ y $3k$ para las franjas. Son a lo sumo $6k+3<m$. Por igualdad de las masas de los intervalos, las unidades necesarias en la pared están disponibles. En efecto, todas las clases que no se han asignado son unitarias. En el primer piso queda un tramo central de unidades y en la pared una unidad más. Incluso en el piso $k$ queda al menos una unidad central.

Para cada corte $l$ del primer piso hay un corte propio de la pared en $[l,l+w]$. En un intervalo de la izquierda sirven sus extremos y, para el único corte interno que puede exigirlo, el extremo derecho a distancia $w$. En las franjas hay todos los testigos por las unidades de la pared. A la derecha se usa la comparación reflejada, pues la pared tiene una unidad más de masa. En el centro sirven los cortes de las unidades. Los candidatos de un corte propio están estrictamente dentro de la masa de la pared. Así la proyección del primer piso cabe en $B_v$.

Las ventanas entre los pisos también se cumplen. Los intervalos fijos liberan unidades por la derecha. En un intervalo que retrocede $w$ se libera por la izquierda, de modo que el corte que reaparece coincide con el comienzo anterior de la parte. Las unidades que completan cada intervalo se trasladan con él. En el tramo central se elimina una unidad por paso. Esto verifica el cierre de $G$ junto con §3.1 y da la inclusión de toda su proyección en la pared superior. Las esquinas máximas de cada losa tienen grado $W-3$, también las del producto final trasladado. El balance de §3.1 da la serie del núcleo.

Si $k=0$, en la pared de $v$ van la clase de $u$ de ancho $a+d_{uv}w$, con $d_{uv}\le1$, y las demás unidades. Se prescriben los mismos extremos cuando existan. La inclusión de la escalera de $M$ en esa pared se verifica exactamente como en §3.1 con $d_{uv}$ en lugar de $j_k$.

### 3.4. Las paredes laterales

En la pared de $p$ usamos cortes en $Z$. Si $\mu_s$ es la primera parte del piso $s$ de $G$, basta un corte propio $L$ en
$$
 sw\le L\le sw+\mu_s .
$$
Para el producto final basta un corte en
$$
 kw+a\le L\le kw+a+w ,\tag{3}
$$
porque en ese producto $Z<kw+a$ e $Y<(m-1)w$. Para $q$ se intercambian $X,Y$ y se usa la última parte de cada piso.

En la pared de $p$ ponemos primero la clase de $pv$ si existe y última la de $pq$ si existe. Si no hay primera clase prescrita, en la cuenta siguiente su masa se toma cero y no se coloca. Hay dos casos.

- Si la primera clase es puramente ordinaria de tamaño $h$ o no existe, empezamos con ese ancho $hw$ y seguimos con unidades hasta alcanzar $(k+\lceil a/w\rceil)w$. Se tiene $h\le k+1$. Para $1\le s<h$ la primera parte del piso es de al menos $(h-s)w$ por el intervalo de $vp$. Así sirve $hw$. Desde $s=h$ se tiene el corte $sw$ para cada piso positivo. La última posición alcanzada sirve para (3).
- Si la primera clase es la de $u$, su masa es $a+hw$, con $h=d_{uv}$. La torre de $u$ es la primera parte de los pisos. Acumulamos después unidades hasta $a+\max(k,h)w$. Mientras $sw\le a+hw$ basta el primer corte por $j_s\ge(h-s)^+$. Cuando $sw>a+hw$, el menor corte suficiente excede $sw$ en menos de $w$ y en a lo sumo $a$, pues ese exceso es el resto de $a$ módulo $w$. La posición final alcanzada sirve para (3) porque $h\le k+1$.

Las unidades utilizadas después de la primera clase son a lo sumo $2k+1$. Hay al menos $m-k-3$ disponibles excluyendo las clases que tocan $v,q,u$, antes de elegir las unidades. Para $k>0$ esta cifra supera $2k+1$. Para $k=0$ se necesita una unidad solo si la primera clase no está prescrita. En ese caso hay al menos $m-2\ge2$ disponibles. Se ponen las demás clases en cualquier orden antes de la eventual clase final prescrita. Todos los testigos usados son propios. Las mismas construcciones valen para la pared de $q$.

Cada pared es una escalera pura de las clases de la contracción real. Los extremos prescritos tienen exactamente las masas necesarias para las aristas positivas de CUBO. En las aristas de masa descontada cero basta la cota $W$. Quedan verificadas todas las inclusiones de proyecciones. El pegado prueba el teorema. $\square$

## 4. Obstáculos y alcance

En §2 no basta ordenar las clases ordinarias de las dos escaleras sin controlar el grupo de $uv$. Una clase de tamaño $a+d_{uv}w$ en la escalera nueva deja un intervalo abierto de ancho $d_{uv}w$ sin testigos cuando se permite avanzar solo $a$. La preparación alinea ese intervalo con el interior de una clase anterior.

En §3 tampoco basta pagar la demanda por cadenas con muchos empates en el último piso. Una parte ordinaria de tamaño tres en ese piso deja dos cortes consecutivos sin usar. Con $a<w$ esos cortes pueden ser necesarios para el producto final. Por eso las franjas terminan sus cadenas antes del piso $k$.

Las dos construcciones usan la cantidad de grupos unitarios provista por $M$ y el margen de longitud del enunciado. No resuelven por sí solas proporciones arbitrarias de ordinarios sobre $M$.

[Revisión independiente](REVISION_CUATRO_EXTERIORES.md).
