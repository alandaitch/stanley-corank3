# Intercalar marcas de peso libre entre pisos de peso común

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

En un matroide simple de rango tres hay $r\ge2$ marcas de pesos enteros positivos propios y $n$ ordinarios de un mismo peso entero positivo $w$. Sea $K$ el máximo número de ordinarios en una recta y sea $e$ el número de rectas sin marcas. Se admite que $r$ crezca.

**Teorema.** Supongamos que a lo sumo una recta contiene tres o más marcas. En toda sucesión con $n\to\infty$ basta que
$$
 rK^3=o(n),\qquad nrK^2=o(e). \tag{1}
$$
Desde cierto índice el vector $h$ del dual de la expansión es una O-sucesión pura. No hay condición sobre los pesos, ni sobre cuántas secantes contienen ordinarios. La prueba es a mano y usa un solo eje de apilamiento.

**Corolario.** Basta $rK^4=o(n)$. En efecto, las rectas por cada marca reparten los $n$ ordinarios en grupos de tamaño a lo sumo $K$. Entre todas las marcas cubren a lo sumo $rn(K-1)/2$ pares. El resto da $e\binom K2\ge(1-o(1))\binom n2$. Así se cumple (1).

En particular, con **cuatro marcas en cualquier posición** basta $K=o(n^{1/4})$. Dos ternas de marcas distintas sobre rectas diferentes exigirían cinco marcas. Con rectas de longitud acotada basta $r=o(n)$ si se mantiene la hipótesis sobre las ternas internas. No se obtiene un umbral numérico.

## 2. Balance independiente por recta

Elegimos como base $L$ la recta con al menos tres marcas si existe. Si no, elegimos la recta de dos marcas cualesquiera. Contiene $m\ge2$ marcas y $d\le K$ ordinarios. Dejamos todos sus puntos hasta el final. Las otras $b=r-m$ marcas se llaman $v_1,\ldots,v_b$ en cualquier orden. Las de $L$ se numeran después, hasta $v_r$. Sus pesos son $a_i$.

Usaremos una palabra de pivotes con las $b$ marcas exteriores en ese orden y $n-d$ letras ordinarias de peso $w$. Cada letra de peso $c$ da un piso de espesor $c$ en $z$. Si la masa después del pivote es $M$, escribimos una composición de $M$. Sus cortes propios $l$ dan los rectángulos $x<l$, $y<M-l$. Los exponentes empiezan en cero. Cada corte del piso nuevo necesita un corte anterior en $[l,l+c]$, donde $c$ es el espesor **nuevo**. Al terminar queda la recta, cuya pieza es vacía. Cada piso tiene al menos dos partes por la presencia de las marcas de $L$ en partes distintas. La ventana da el cierre por divisores. Cada esquina al final de su espesor alcanza el grado total menos tres.

### Por qué se pueden cambiar los órdenes de una recta a otra

Comparamos con las contracciones reales de la palabra, numerando los ordinarios de fuera de $L$ en cualquier orden. En una fila, partimos de todos los puntos restantes como letras individuales. Por cada recta del pivote se fusionan las letras restantes de esa recta. La diferencia de series es aditiva en los grupos disjuntos. En efecto, para partes $c_j$ con suma $M$, la [fórmula de la escalera](../../continuacion-2026-11-27/informe.md) es
$$
 (1-t)^2 H_E=1-\sum_j t^{M-c_j}+(\#\{j\}-1)t^M .
$$
Si el pivote pesa $c$ y la masa inicial es $D$, el factor del piso es $t^{D-M-c}[c]_t$, donde $[c]_t=(1-t^c)/(1-t)$. Por ello, para una fusión de pesos $u_1,\ldots,u_l$ la diferencia de series, multiplicada por $(1-t)^3$, vale
$$
 (1-t^c)t^{D-c}\left(\sum_j t^{-u_j}-t^{-\sum_j u_j}-(l-1)\right). \tag{2}
$$
La diferencia es cero con una sola letra o ninguna. Solo importan el pivote y la lista fusionada.

Para una recta distinta de $L$, sumemos (2) al recorrer sus puntos, fusionando en cada paso todos los posteriores. La suma es independiente del orden. En efecto, aplicada a esos puntos solos, con su masa $D'$ en lugar de $D$, la cuenta cambia la pila del uniforme por la pila vacía de una recta, pues todas las partes restantes se reúnen en una sola. Basta parar cuando quedan dos puntos, ya que los dos últimos pasos dan diferencia cero. La suma es por tanto menos la serie del uniforme multiplicada por $(1-t)^3$. Al volver a $D$ solo se multiplica por $t^{D-D'}$. Para una recta de dos puntos la diferencia es siempre cero.

En la palabra real cada recta distinta de $L$ se recorre hasta dejar a lo sumo un punto. Podemos entonces exigir las mismas fusiones en **cualquier orden propio de cada recta**. Basta tener en cada piso las masas individuales de las marcas aún no borradas y el total correcto de letras ordinarias, sin usar dos veces una letra en el piso. Las letras ordinarias se cuentan por número. No hay que identificar una letra ordinaria entre pisos. Las correcciones de $L$ no cambian, pues ningún pivote pertenece a ella. Así se conserva la serie real por borrado y contracción, incluyendo la pieza final vacía.

## 3. Elegir cuándo se borra cada marca

Por $g_{ij}$ denotamos la cantidad de ordinarios en $v_iv_j$ para $i<j$, $i\le b$. Esta recta no tiene otra marca. Un grupo propio de una marca consiste en los ordinarios de una recta con esa sola marca. Se omiten grupos vacíos. Los tamaños y las capacidades de ahora en adelante cuentan unidades de masa $w$. Conservamos los pesos $a_i$ sin normalizar.

Sea $T_i$ el número de pivotes ordinarios anteriores a $v_i$, para $1\le i\le b$. Ponemos $T_1=0$ si $b>0$. Para $2\le j\le b$ seleccionamos grupos propios completos de $v_j$ hasta que
$$
 T_j=\sum_{i<j}g_{ij}+\sum_{\text{seleccionados en }j}g
 \quad\text{llegue a}\quad 30(j-1)K^2 . \tag{3}
$$
Basta tomar grupos hasta alcanzar por primera vez esa cantidad. El primer sumando es a lo sumo $(j-1)K$. Hay al menos $n-(r-1)K$ ordinarios en grupos propios por esa marca, pues las demás rectas por ella usan alguna otra marca. Así se puede hacer y el exceso es menor que $K$. Para $v_1$ la selección es vacía.

Tras borrar $v_i$, ponemos un tramo de $D_i=T_{i+1}-T_i$ pisos ordinarios si $i<b$. Tras $v_b$ ponemos un último tramo de $D_b=30K^2$ pisos ordinarios. Llamamos $T$ a la suma de esas longitudes, cero si $b=0$. Tenemos
$$
 30K^2-K\le D_i\le30K^2+K,\qquad T=O(rK^2)=o(n/K).
$$
Todavía quedan $k=n-d-T\sim n$ pisos ordinarios para el final.

### Distribución de las fusiones

- En el piso de $v_i$ ponemos las partes $a_j+g_{ij}w$ para todas las marcas $j>i$ y las partes puramente ordinarias de sus grupos propios **no seleccionados**, una de $g$ unidades por grupo. La suma de las cantidades ordinarias es $n-T_i$ por (3), también para $i=1$.
- En el tramo ordinario que sigue a $v_i$, para cada $j>i$ la marca $v_j$ lleva, si $h=g_{ij}>0$, los incrementos $h-1,\ldots,0$ en los primeros $h$ pisos. Esta es la continuación de la recta de $v_i,v_j$, cuyo orden local fue $v_i$, los $h$ ordinarios y luego $v_j$.
- Cada grupo propio no seleccionado de $v_i$ continúa allí con las partes ordinarias de tamaños $g-1,\ldots,2$. El tamaño uno no exige fusión. Cada grupo seleccionado de $v_j$ aporta en tramos anteriores a su borrado una vez los incrementos $g-1,\ldots,0$ sobre esa marca. El orden local en esos grupos borra todos los ordinarios antes de la marca.
- Para una marca de $L$, en los tramos del prefijo usamos incremento cero fuera de los pasos iniciales indicados para $g_{ij}$. En la cola de $k$ pisos se pagan sus grupos propios. Cada grupo de tamaño $g$ aporta $g-1,\ldots,1$ y un cero. Los ceros necesarios en el prefijo se descuentan de esa lista. Hay al menos $(n-d-bK)/K$ grupos propios por marca de $L$, así que alcanzan y sobran por (1).
- Una recta de $g$ puntos sin marcas exige partes de cada tamaño $g-1,\ldots,2$ en la cola. El resto de los lugares se llena con unidades.

Esto da exactamente las correcciones de (2). Para una marca de $L$ los incrementos de cero no requieren una fusión. Se los puede asignar libremente. En los grupos propios de una marca exterior seleccionados, la misma libertad permite distribuirlos entre sus tramos anteriores.

### Distribuir los incrementos seleccionados

Fijemos $j\le b$, $j>1$. Descontados los $g_{ij}$ primeros pisos de cada tramo $i<j$, quedan $D_i-g_{ij}$ posiciones para $v_j$. Por (3) su suma es el tamaño total de los grupos seleccionados. Hay al menos
$$
 (j-1)(30K-1)
$$
ceros entre ellos, uno por grupo. En cada tramo reservamos, dentro de las posiciones restantes, los primeros $K$ y los últimos $6K$ lugares para ceros. En los demás repartimos las listas positivas de los grupos seleccionados, sin dividir ninguna lista. Basta ir llenando un tramo hasta que la lista siguiente no entre. Cada lista mide a lo sumo $K-1$. Si faltase sitio habrían quedado menos de $K$ posiciones vacías por tramo aparte de las reservadas. Hay más ceros que esa suma, contradicción. En cada tramo ordenamos las entradas positivas juntas de mayor a menor y completamos con ceros. Bajan a lo sumo una unidad por paso hasta llegar a cero porque cada lista contiene todos los valores menores positivos. Estas elecciones son independientes para las distintas marcas.

## 4. Colocar los pisos de las marcas

Las marcas siguientes al pivote conservan siempre su orden de índices. Una posición ordinaria de una marca es la cantidad de unidades ordinarias anteriores a su parte. Su comienzo efectivo es la suma de los pesos de las marcas anteriores que quedan, más esa posición por $w$. Incluimos los incrementos de las marcas anteriores entre las unidades.

En el piso de $v_i$ elegimos para cada $j>i$ una posición $p_{ij}$ en
$$
 [4K(j-i-1),\ 4K(j-i-1)+K].
 \tag{4}
$$
La primera es cero. Después de cada marca intercalamos grupos propios no seleccionados hasta alcanzar por primera vez la cota inferior de la siguiente. Cada incremento de marca mide a lo sumo $K$ y cada grupo también, así que se cumple (4). Sobran grupos puros de masa total $n-o(n)$ porque $T_i+rK=o(n)$. Los demás van al final. La última parte del piso es un grupo puro.

### Abrir el piso

La primera composición de espesor $w$ se obtiene de la siguiente manera.

- Antes del último grupo, cada grupo puro de tamaño $g$ se reemplaza por $g-1,1$, omitiendo el cero. Cada marca de incremento $h>0$ pasa a incremento $h-1$ seguido de una unidad. Si no tenía incremento, se conserva sola.
- El último grupo puro pasa de $g$ a $g-1$, omitiendo el cero.

Se pierde una unidad en total. Cada corte nuevo tiene testigo en su sitio o una unidad después. Si el último grupo era unitario, se ha quitado solo el extremo global. Esto cubre asimismo los casos $g=2$ y $h=1$.

Hasta completar $K$ pisos reducimos simultáneamente los incrementos iniciales positivos y las partes puras de tamaño al menos dos. Cada parte que baja deja una unidad a su derecha, excepto la última que baja. Una parte pura que pasa de dos a uno conserva la unidad residual. Si no hay bajas se quita una unidad del final, disponible por la abundancia de masa tras las marcas. Antes de la última baja los cortes se conservan o se crean una unidad antes del extremo anterior. Después de ella retroceden una unidad. Se mantiene así la ventana.

Al acabar, todas las partes ordinarias son unidades y las marcas no llevan incrementos. Las posiciones ordinarias $p'_j$ cumplen
$$
 p_{ij}-K\le p'_j\le p_{ij},\qquad p'_{i+1}=0 .
$$
Dos marcas seguidas distan al menos $2K$ en posiciones ordinarias, pues cada comienzo retrocedió a lo sumo $K$. Esto incluye el caso de una marca sin incremento inicial, que estuvo en sus ceros reservados.

### Los incrementos intermedios

Conservamos esos comienzos. Usamos en cada marca los incrementos asignados en §3. Cuando un incremento crece, se fusionan las unidades necesarias a su derecha, sin crear cortes. Cuando baja, se deja una unidad a la derecha. El descenso es de uno y el testigo es el extremo anterior. Las separaciones bastan para todos los incrementos. En cada paso borramos una unidad del final. Siempre sobran allí $n-o(n)$ unidades. En particular los primeros $K$ ceros reservados tras el tramo inicial de cada marca alcanzaron para §4 y los últimos $6K$ pisos solo tienen marcas sin incremento y unidades.

### Preparar la marca siguiente

Si $i<b$, llevamos las marcas a las posiciones
$$
 t_{i+1}=0,\qquad t_j=p_{i+1,j}\quad (j>i+1).
$$
La primera es la marca que se borrará. Por (4), $0\le p'_j-t_j\le5K$ para todas. Durante los últimos $5K$ pasos movemos cada una una unidad a la izquierda por paso hasta alcanzar su destino. Es decir, tras $l$ pasos su posición es $\max(t_j,p'_j-l)$. El orden se conserva porque ambas listas de posiciones son no decrecientes. Dos posiciones iguales corresponden a dos marcas contiguas. Entre las partes se completa con unidades hasta la masa del piso.

Para comprobar la ventana, una parte anterior de longitud $h>w$ con origen $x$ solo prohíbe cortes nuevos en $(x,x+h-w)$. En efecto, una ventana fallida quedaría estrictamente dentro de una parte anterior. Cada marca nueva cubre ese intervalo de su propia parte anterior al trasladarse cero o $w$ a la izquierda. Las unidades no prohíben nada.

El último piso ordinario empieza ahora con $a_{i+1}$. Después de esa parte es exactamente la composición elegida para el piso de $v_{i+1}$ con todas las fusiones abiertas en unidades y pesos individuales. Por eso cada corte de aquel piso tiene testigo situado $a_{i+1}$ más adelante. Esta vez la ventana mide $a_{i+1}$, incluso si es menor que $w$.

### Preparar la cola

Tras $v_b$ los únicos pesos propios restantes son los de $L$. Llevamos la marca de índice $j=b+l$ a la posición
$$
 t_j=\max(0,4K(l-1)-K),\qquad 1\le l\le m .
$$
Los mismos movimientos funcionan, ahora con retroceso a lo sumo $2K$. Las posiciones dejan espacio para $K$ unidades después de cada marca en un segmento de $B=4mK$ unidades además de sus pesos. Si $b=0$, comenzamos directamente con esa disposición, sin transición de entrada.

## 5. La cola ordinaria

En el piso local $s=1,\ldots,k$ quedan $k+d-s$ unidades además de los pesos de $L$. En las marcas de la base ordenamos los incrementos pendientes de mayor a menor. Cada lista baja a lo sumo de uno en uno. En la marca $j$ el número de ceros que quedan es por lo menos
$$
 (n-d-bK)/K-T\gg B .
$$
Aquí el cociente por $B$ tiende a infinito por (1). Así, en los primeros $k-B$ pisos podemos conservar el segmento inicial de §4, con los mismos comienzos y los incrementos dentro de las unidades previstas. La primera composición se obtiene allí por fusiones. Se sueltan las unidades a la derecha al bajar. Después del segmento se mantienen $d$ unidades libres. Queda una región de $N-s$ unidades, $N=k-B$, para $1\le s\le N$.

### El área libre

Sea $P$ la masa total en unidades que piden las partes de tamaño al menos dos de las rectas sin marcas. Es
$$
 P=\sum_{M\text{ sin marcas}}\left(\binom{|M|}2-1\right)\le\binom n2-e .
$$
Se tiene
$$
 \binom N2-P\ge e-O(nrK^2)=(1-o(1))e .
 \tag{5}
$$
En efecto, $n-N=d+T+B=O(rK^2)$. En particular el margen dividido por $nK^2$ tiende a infinito.

### Colocar las partes no unitarias

La cantidad $c_j$ de partes de tamaño exacto $j\ge2$ es el número de rectas sin marcas de tamaño mayor que $j$. Las cantidades no crecen con $j$. Se anulan para $j\ge K$.

Reservamos, de izquierda a derecha en la región de $N-s$ unidades, intervalos de ancho fijo. Todos empiezan en el primer piso. Con $x$ unidades de anchura ya reservadas, un intervalo de ancho $j$ tiene $N-x-j$ pisos completos antes de que lo alcance el borde que retrocede. Exigimos al menos $K$ pisos completos al iniciarlo.

Procesamos los tamaños $j$ de mayor a menor. Para un tamaño con pedidos aún no hechos, abrimos un intervalo de ancho $j$. Dentro repetimos la parte $j$ tanto como se pueda sin superar lo pedido, dejando $j-2$ pisos al final para hacer $j-1,\ldots,2$ una vez cada uno. Si se agota antes el pedido, hacemos enseguida esa misma bajada. El resto se llena con unidades. Cada intervalo anterior de ancho mayor gastó exactamente una parte de cada tamaño menor hasta dos. Por monotonía de $c_j$, al abrir otro intervalo hay al menos un pedido disponible para cada tamaño de su bajada. Así jamás se excede la demanda.

No puede faltar espacio. Si se fallara al abrir otro intervalo, quedarían menos de $2K$ unidades de anchura sin reservar. Esto cuesta $O(nK)$ de área. El borde que retrocede corta cada intervalo en menos de $K$ pisos adicionales con menos de $K$ unidades por piso. Sumado por anchos, esto cuesta a lo sumo $NK$. Cada bajada deja a lo sumo $K$ veces el ancho de su intervalo en unidades sueltas, en total a lo sumo $NK$. Por último, a lo sumo un intervalo de cada ancho acabó antes de agotar los pisos completos. Esos finales cuestan a lo sumo $N\sum_{j\le K}j=O(nK^2)$. Por tanto el área total menos lo ya hecho sería $O(nK^2)$, contra (5).

Todas las partes ocupan el comienzo de su intervalo. Al bajar sueltan una unidad a la derecha y al desaparecer una pareja quedan unidades. El borde atraviesa unidades o acaba de alcanzar una pareja que se abre en ese paso. En este último caso, si el corte interior sigue siendo propio, sirve el extremo anterior de la pareja a distancia $w$. Así se cumple la ventana, incluida la entrada desde el último piso del prefijo, donde solo se fusionan unidades en esta región.

### Final

Al terminar el piso $N$ ya no quedan incrementos. Faltan $B$ pisos. Basta suprimir en cada uno una unidad cualquiera hasta dejar las $d$ de la base. Los cortes se mantienen o retroceden una unidad. No se exige orden final pues la base es una recta. Quedan realizadas todas las fusiones de §3 y todas las ventanas. El balance de §2 termina la prueba. $\square$

## 6. Intentos que no bastan

Poner seguidos dos pisos de marcas deja una ventana del tamaño de la segunda marca. Si la contracción siguiente incluye grupos ordinarios mayores, no se puede dar por supuesta la inclusión. En cambio, abrir cada grupo con una sola unidad y bajar sus partes permite llegar a pesos individuales y unidades antes del siguiente borrado.

También falla suponer que se pueden tomar $T_j$ ceros aislados de grupos propios sin cambiar la fila de $v_j$. Al borrar antes una letra de un grupo de tamaño $g>1$, queda sobre la marca un incremento $g-1$, y el grupo que verá la marca al borrarse tiene tamaño $g-1$. En (3) se reservan grupos enteros. Se utilizan todos sus incrementos y se quita todo el grupo del piso de la marca.

Una segunda recta de tres marcas puede obligar a que en el piso de $v_i$ quede una parte con dos pesos propios. Al abrirla, el corte interior no tiene por qué quedar a distancia $w$ del final. El argumento usa en forma esencial que cada parte tiene a lo sumo una marca, excepto las que nunca se abren porque quedan en la base.

[Revisión del balance y de las ventanas](REVISION_INTERCALAR_MARCAS.md). [Segunda revisión de los tramos](REVISION_TRAMOS_INTERCALADOS.md).
