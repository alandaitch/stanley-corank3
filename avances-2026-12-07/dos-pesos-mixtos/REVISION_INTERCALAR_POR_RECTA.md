# Revisión independiente de INTERCALAR_POR_RECTA

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [INTERCALAR_POR_RECTA](INTERCALAR_POR_RECTA.md), incluyendo el uso de [INTERCALAR_MARCAS](INTERCALAR_MARCAS.md), abreviada IM. Comprobé la cuenta cuando una parte lleva varias marcas, los dos sentidos de apertura, el redondeo y el enlace con la cola ordinaria.

## 1. Orden y balance

Cada recta $F\ne L$ contiene a lo sumo una marca de la base. La primera marca exterior de $F$ por índice tiene peso máximo entre las exteriores de $F$. Por lo tanto, al quitar esa marca y una máxima de las demás se quitan dos de los mayores pesos, incluso en los empates. Todo subconjunto no vacío de las restantes conserva la cota de una unidad para la suma salvo su máximo. Si perdió al máximo anterior, la suma completa de ese subconjunto ya cumple la cota. Por eso, en cada parte que reúne varias marcas, a lo sumo una pesa más que $w$.

La independencia del orden local se ve también con la expansión de [REVISION_INTERCALAR_MARCAS](REVISION_INTERCALAR_MARCAS.md), §1. Si $D$ es la masa total y $X_x=t^{-a_x}-1$ con el peso de cada punto, la corrección por $F$ multiplicada por $(1-t)^3$ es
$$
 -t^D\sum_{\substack{I\subseteq F\\ |I|\ge3}}\prod_{x\in I}X_x .
$$
Cada subconjunto se cuenta una vez en el piso de su primer punto en el orden local. La identidad incluye los recorridos con varias marcas después de los ordinarios. El total de letras individuales del piso solo depende de la palabra común de pivotes. Las correcciones dentro del piso usan grupos disjuntos de letras.

Sean $i$ el primer índice de $F$ y $J$ el conjunto de sus marcas posteriores. En el piso de $v_i$ se fusionan $J$ y $g_F$ ordinarios. Durante los siguientes $g_F$ pisos se fusionan $J$ y $g_F-s$ ordinarios en el paso $s$. Es esencial conservar la parte de $J$ en el paso $s=g_F$ si $g_F>0$. Aun sin ordinarios, con varias marcas esa fusión sí aporta una corrección. En cada piso posterior de una marca de $F$ se reúnen exactamente las marcas que le siguen en $F$. Así se completa el orden local, pues al final queda en $L$ a lo sumo un punto de $F$. Para $g_F=0$ la parte inicial no necesita piso ordinario de continuación.

Al contar masa ordinaria en el piso de $v_j$, se particionan los ordinarios por rectas que pasan por ella. Los grupos de primer índice anterior a $j$ y los propios seleccionados aportan juntos los $T_j$ ausentes. Para los de primer índice anterior se suma $\sum_{i<j}h_{ij}$, una vez por recta. El resto suma $n-T_j$. Cada grupo de primer índice $j$ con varias marcas posteriores consume $g_F$ unidades en total. En la agenda de **cada** una de esas marcas se ocupan $g_F$ lugares del tramo siguiente. En efecto, los mismos lugares forman la parte conjunta. No se multiplica la masa ordinaria por el número de marcas. En los pisos ordinarios los grupos pueden así coexistir con las otras marcas y las partes puramente ordinarias de la apertura de IM.

## 2. Reservas y posiciones de entrada

Por una marca exterior quedan al menos $n-(r-1)K$ ordinarios en grupos propios. Las metas $60(j-1)K^2$ y el exceso menor que $K$ caben por $rK^3=o(n)$. El número de ceros de los grupos seleccionados en $j$ es al menos su masa ordinaria dividida por $K$, por tanto al menos $(60K-1)(j-1)$. La apertura y la salida consumen $(K+3)+(12K+3)$ puestos por tramo. El redondeo consume menos de $K$ más por tramo. En conjunto no agotan esa reserva. También caben en cada tramo por $D_i\ge60K^2-K$ y $h_{ij}\le K$. Las listas positivas completas se acomodan sin interrumpir la reserva final.

En unidades de $w$, al pasar una pesada su grupo suma a la posición reducida a lo sumo $K+1$. Si había alcanzado el extremo superior del intervalo (2), la siguiente cota inferior queda todavía al menos $8K-K-(K+1)>0$ más adelante. Los grupos puros de ancho a lo sumo $K$ permiten el primer cruce de esa cota. Su masa disponible es $n-o(n)$, porque se descartan $T_i=O(rK^2)$ unidades y se usan $O(rK)$ en los grupos con marcas. Si faltan índices de pesadas solo crecen los huecos. La elección funciona sin pesadas y con la primera en un índice posterior a $i+1$.

## 3. Abrir una parte con varias marcas

La parte se abre una vez que su incremento es cero. Si en el piso de marca ya tenía incremento cero, el primer paso la abre. Si tenía $h>0$, sus $h$ puestos iniciales terminan con el incremento cero todavía conjunto. Se abre en el paso $h+1$. Siempre se alcanza la disposición individual en $K+1$ pisos.

Sea $x$ el inicio anterior de la parte al abrirse. Sean $A$ el mayor peso normalizado entre sus marcas y $c\le1$ la suma de los demás. Si no hay retroceso, poner el máximo primero deja cada corte interior en $[x+A,x+A+c]$. Sirve el extremo anterior $x+A+c$. Si retrocede una unidad, poner el máximo último deja los cortes en $[x-1,x-1+c]$. Sirve el extremo anterior $x$. En ambos casos el testigo dista a lo sumo uno hacia la derecha. Un corte propio nuevo no puede depender de un extremo global porque la masa anterior excedía la nueva en una unidad.

En pasos simultáneos, las partes que bajan se tratan por la regla de IM. Las aperturas no cambian el ancho de una parte y por tanto no modifican el desplazamiento de las otras. El retroceso depende de si la última pérdida de masa fue anterior a la parte que se abre. La verificación local se aplica a todas a la vez.

Si hay una pesada es necesariamente el máximo. Al abrir sin retroceso mantiene su inicio. En la apertura reflejada el nuevo inicio de la pesada es $x-1+c$, con desplazamiento entre $-1$ y cero. Las pesadas previas conservan el orden y los pesos propios. La misma cuenta vale, por tanto, para sus posiciones reducidas. Después de las aperturas resulta $p_{ij}-K-1\le x_j\le p_{ij}$.

## 4. Redondeo y salida

En el paso $K+2$ todas las marcas siguen teniendo reservado un cero, pues tras los primeros $h_{ij}$ lugares se apartaron $K+3$. Pasar de $x_j$ a $f_j=\lfloor x_j\rfloor$ mueve cada pesada menos de una unidad a la izquierda, una vez descontada la misma lista de pesos grandes anteriores. Las diferencias de los $f_j$ son enteras, de modo que las livianas se pueden colocar al final. Una parte anterior de ancho $A>1$ e inicio $x$ solo prohíbe nuevos cortes en $(x,x+A-1)$. La pesada trasladada sigue cubriendo todo ese intervalo. Las demás letras antiguas miden a lo sumo uno. Esto prueba la ventana sin exigir que los pesos sean múltiplos de $w$.

Las diferencias consecutivas entre los $f_j$ son de al menos $8K-K-(K+1)-1\ge2K$. Al colocar las livianas con sus reservas también sobra espacio porque $rK=o(n)$. Los incrementos posteriores se forman por fusión y se abren de a una unidad como en IM.

Si el pivote siguiente es pesado, su posición inicial era cero y lo sigue siendo. Para las otras pesadas, el término adicional $c$ de §5 es necesario solo con pivote liviano. Las cotas de (2) dan
$$
 f_j-y_j\ge8K-(K+1)-1-K-1\ge0,\qquad
 f_j-y_j\le9K.
$$
Por tanto los techos de $y_j$ se alcanzan moviendo las pesadas hacia la izquierda en pasos de a lo sumo uno. El máximo de dos listas ordenadas por índice sigue ordenado. El último paso a los $y_j$ realiza la palabra abierta prevista, que aporta también las fracciones debidas a las livianas. Son a lo sumo $9K+1$ pasos y los $12K+3$ ceros finales dejan margen. Cuando se borra la primera letra de esa palabra, todo corte del piso nuevo tiene testigo exactamente un peso de pivote más adelante, aunque ese peso sea menor que $w$.

## 5. Cola y alcance

Las pesadas de la base ocupan índices consecutivos al principio de la lista de $L$. Para la primera la posición pedida es cero. Para las demás, la diferencia entre la posición entera anterior y $8K(l-1)-2K$ está entre cero y $3K$. Los huecos de la disposición terminal alcanzan para los incrementos y el segmento de $10mK$ unidades permite también las reservas de las livianas. Si no hubo marcas exteriores se empieza directamente allí.

La cantidad de ceros de cada marca de la base después del prefijo es al menos $(n-d-bK)/K-T$. Supera al largo del segmento inicial desde cierto índice, pues $T=o(n/K)$ y $mK=o(n/K)$. El área descartada sigue siendo $O(nrK^2)=o(e)$. Esto permite la cola de IM sin tocar ninguna de las correcciones anteriores.

El corolario por pares de IM se mantiene. El límite de §6 es genuino para esta apertura. Si las dos letras restantes pesan dos unidades cada una, los cortes a una o dos unidades del comienzo anterior están dentro del intervalo prohibido de largo tres. La revisión no da una construcción para esa situación.
