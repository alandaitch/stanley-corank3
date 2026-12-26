# Revisión independiente de la criba para la clase mayor colineal

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable** a [ARCOIRIS_COLINEAL](ARCOIRIS_COLINEAL.md) y [criba_arcoiris.py](criba_arcoiris.py). Revisé la reducción a mano y repetí la comprobación con un programa independiente. Los límites obtenidos son necesarios para el fallo de los métodos considerados. No dan una realización de los casos restantes.

## 1. Reducción y tramo grande

En el bloque único de la clase mayor la capacidad alcanza por lo menos el mínimo entre $n-1$ y $2\lceil w/u\rceil-1$. Si falta capacidad, $d$ y $n-1$ alcanzan $2\lceil w/u\rceil$. Como $w/u>(s-1)(r-1)$, sale (1). La clase intermedia también cumple $R_r<k$ porque [GIRO_EXTERIORES](GIRO_EXTERIORES.md) admite una clase siguiente colineal. Las demás cotas de (2) se heredan de [ARCOIRIS_RANGO](ARCOIRIS_RANGO.md) y [ARCOIRIS_UMBRAL](ARCOIRIS_UMBRAL.md). En $x=3t^2+8t+9$ se tiene $3x\le(4t+6)^2$. La monotonía de $x-\sqrt{3x}$ da (3).

Si $s\ge64$ y $x\ge2s(s-1)+2$, entonces $x\ge8066$. Se verifican $X>1.96$, $(3/x)^{1/4}<0.14$ y $\sqrt{3/x}+(s+3)/x<0.028$. Las cotas son más fuertes al aumentar $s$ en el mínimo de $x$. Por tanto $Y>0.956 X^2$. Al sustituir $J$ por $\sqrt B-1$, el incremento de la expresión del prefijo al pasar de $q-1$ a $q$ es $\sqrt B-q>0$ hasta $q=s$. Queda $Y<1.14X+\sqrt Y-0.5$. La diferencia $0.956 X^2-2.119X+0.5$ es positiva y creciente desde $1.96$. Esto prueba (4).

Con $x=d$, (1) y (4) implican $r\le s$. En $x=m$ se puede por tanto relajar $t$ hasta $s$. Puesto que $K-1\ge2s$, se tiene
$$
 B(1-s/(K-1))\ge (m-K)(K-1-s)/s\ge m-K.
$$
La cota superior de $J$ por $(B-1)/(K-1)-1$ permite llegar a $q=s$ en la expresión superior porque $(B-1)/(K-1)>s$. Exigiría $s(s+1)/2<K+c$. Pero $2.5/s+24^{1/4}/\sqrt s<0.32$ desde $s=64$. Esto termina el tramo grande.

## 2. Todos los prefijos

Al contar solo las rondas con salto $u_0-u_1=1$ y pago regular, la suma de los límites inferiores a sus pagos vale
$$
 \sum_{i=1}^c i(p_i+1)-c=c^2+\sum_{i=1}^c i(p_i-1).
$$
Los prefijos no crecen, de modo que cada $j\ge2$ agrega exactamente los índices $1,\ldots,c_j$. Esto da (5) incluso si entre las rondas contadas hubo otras sin salto.

En la primera ronda con prefijo inferior a $j$ que precede a alguna ronda contada posterior, el primer nivel todavía paga regularmente. Si $j\le J$, el resto de $j$ es cero o es menor que la oferta correspondiente. Esto último se propaga desde el primer índice que no paga regularmente, por el descenso estricto de los restos positivos y la caída de a lo sumo uno de las ofertas. Antes de esa ronda los pagos del primer nivel siempre alcanzaron los del nivel $j$. Después del pago de transición al primer nivel queda menos de $(j-1)B$ en él. Por los impares se cuentan a lo sumo $\lfloor\sqrt{3x(j-1)}\rfloor$ rondas posteriores. Con $j>J$ basta directamente $R_1\le(j-1)B$. El descuento de una ronda en (6) cubre la transición aun si fue contada.

La suma de los $|F|-1$ es $R_1+B$ y sus cuadrados suman a lo sumo $x(x-1)$. Por Cauchy $R_1\le x\sqrt B-B$. La derivada respecto de $B$ es no negativa hasta $3x$ para $x\ge12$. El límite entero resulta $\lfloor\sqrt{3x^3}\rfloor-3x$. El índice del bucle de la función de cota empieza en uno porque representa $j-1$. Su condición estricta incluye exactamente los mínimos positivos de (6).

## 3. Descarte en $L$ y capacidad

Para $q$ fijo, al crecer $B$ en una unidad el lado izquierdo del descarte crece en $K-1$. El derecho crece a lo sumo en $q\le K-2$. Así, si hubiera una solución en $B\ge L$ también pasaría el filtro relajado en $L$. El máximo en $L$ se obtiene sumando los incrementos positivos $z-i(K-1)$ para $0\le i<t$. Esto equivale a elegir $q_*$ como en §5, incluido el caso en que hay dos máximos consecutivos. La condición $K(K-2)<3x$ se traduce exactamente en $(K-1)^2\le3x$ por integridad.

El reemplazo de $d$ por $d_*$ solo eleva la cota de $r$. Después se puede usar $r_*$ en lugar de $r$ en la clase intermedia. La suma de capacidades truncadas por $2s-1$ no aumenta al concentrar las longitudes en tantos bloques de $K-1$ como se pueda y uno residual. La condición estricta con $d_*$ es necesaria. El límite inferior del bucle de $m$ incluye $4s+2$, el primer valor compatible con $m\ge2K$ y $K\ge2s+1$.

## 4. Comprobación independiente

Ejecuté por la cola otra implementación en C++ con enteros de 64 bits. Para cada $x\ge12$ calculé el mayor $c$ por incremento, comparando el cuadrado de $3x$ más la cota inferior de (5), todo entre paréntesis, con $3x^3$. Al crecer $x$ el límite admisible de $c$ no disminuye, porque cada mínimo de (6) decrece en sentido amplio y $\sqrt{3x^3}-3x$ aumenta. En el filtro de $L$ sumé los incrementos positivos anteriores. Probé la capacidad descontando un bloque por vez del presupuesto de $d$. Para $s$ entre tres y 63 se retuvieron exactamente los enteros de tres a 23. La última fila fue $(s,d_*,r_*,m)=(23,1087,25,1111)$ y contiene los cuatro máximos respectivos.
