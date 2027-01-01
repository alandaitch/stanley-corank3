# Cotas cuando la clase de peso máximo es colineal

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sean tres clases no vacías de un matroide simple de rango tres. Sus pesos enteros positivos son $u\le v\le w$ y sus tamaños son $d,m,n$. Toda recta de al menos tres puntos que toca más de una clase es una terna con un punto de cada clase. Escribimos $s=\lceil v/u\rceil$, $r=\lceil w/v\rceil$.

**Reducción.** Las construcciones dan el ideal puro pedido salvo, a lo sumo, en el siguiente caso. La clase de peso $w$ es colineal y las de pesos $u,v$ tienen rango tres. Además
$$
 3\le s\le23,\qquad 3\le r\le25,\qquad
 d\le1087,\qquad m\le1111,\qquad n\le\max(d,m).
$$
La parte hasta $s<64$ se prueba a mano. Los límites finales usan una comprobación de desigualdades enteras. No se verifican las geometrías ni los pesos que sobreviven.

El punto inicial es [ARCOIRIS_RANGO](ARCOIRIS_RANGO.md) junto con [ARCOIRIS_TAMANOS](ARCOIRIS_TAMANOS.md). Suponemos que no ha bastado ninguno de los métodos. Ya tenemos la condición de rango, $s,r\ge3$ y $n\le\max(d,m)$. Como la clase mayor es colineal, cuando se combina con la menor en [PILA_ARCOIRIS, §5](PILA_ARCOIRIS.md#5-criterio-más-amplio-y-límites), se trabaja con un único bloque de tamaño $n-1$. Para que no alcance su capacidad,
$$
 \min(d,n-1)\ge2\lceil w/u\rceil\ge 2(s-1)(r-1)+2.
 \tag{1}
$$

## 2. Cotas de una clase

Tomamos primero $x=d,t=s$ y después $x=m,t=r$. Usamos $K,k,B,J,R_i,q,c$ de [ARCOIRIS_UMBRAL](ARCOIRIS_UMBRAL.md) en la clase de tamaño $x$. Aquí $c$ cuenta las rondas con prefijo regular no vacío y $u_0-u_1=1$ antes del fallo del tablero reducido. La letra $q$ es el tamaño del primer prefijo regular. En ambos usos se tiene $R_t<k=x-K$, pues en la clase siguiente se aplica el criterio de [GIRO_EXTERIORES](GIRO_EXTERIORES.md), incluso si esa clase es colineal. Por tanto $q\le t$.

De [ARCOIRIS_RANGO, §§2 y 4](ARCOIRIS_RANGO.md) y (2) de ARCOIRIS_UMBRAL obtenemos
$$
 \begin{gathered}
 2K\le x,\qquad K(K-2)<3x,\qquad B<3x-2K-3,\\
 B<x-1+c+qJ-\binom q2,\qquad c^4\le x^2 B<3x^3,\\
 B\ge x-1,\qquad B\ge(K-1)(J+1)+1,\qquad B\ge K^2 k/(x-1),\\
 tB\ge(K-1)k+1,\qquad t(t+1)B\ge x(x-1)-K(K-1)-(K+t)(k-1).
 \end{gathered}
 \tag{2}
$$
También $J\le K-2$ y $c\le\lfloor(k-1)/2\rfloor$. Se puede reemplazar $t$ por cualquier entero mayor porque $R_t$ no aumenta. Como en ARCOIRIS_RANGO, resulta $x-\sqrt{3x}<3t^2+4t+3$. En particular
$$
 x<3t^2+8t+9.
 \tag{3}
$$
En efecto, en ese extremo $\sqrt{3x}\le4t+6$ y la función de la izquierda es creciente desde uno.

## 3. Exclusión de $s\ge64$

Probamos primero que si $s\ge64$ y en (2) se puede usar $t=s$, entonces
$$
 x<2s(s-1)+2.
 \tag{4}
$$
Supongamos lo contrario y pongamos $X=x/s^2$, $Y=B/s^2$. Tenemos $X>1.96$, $c/x\le(3/x)^{1/4}<0.14$ y $K<2+\sqrt{3x}$. Por la última cota de (2),
$$
 Y>X^2\frac{1-(K+s+1)/x}{1+1/s}>0.956 X^2.
$$
Para la segunda desigualdad basta usar $(K+s+1)/x<\sqrt{3/x}+(s+3)/x<0.028$ y $1/s\le1/64$. Por (2) vale $J+1<\sqrt B$ y $\sqrt B>s$. Al sustituir $J$ por $\sqrt B-1$, la expresión $qJ-\binom q2$ alcanza su mayor cota en $q=s$. Se obtiene $Y<1.14X+\sqrt Y-0.5$. Como $Y-\sqrt Y$ es creciente aquí, esto exige
$$
 0.956 X^2-0.979 X<1.14X-0.5.
$$
La desigualdad se invierte ya en $X=1.96$ y la diferencia sigue creciendo. Esto prueba (4).

Para $x=d$ tenemos (4). Por (1) implica $r\le s$. Entonces también podemos usar (4) con $x=m$. Para la clase intermedia $K\ge2s+1$ por [TABLERO_DOS](TABLERO_DOS.md). De (2) se sigue $B\ge K^2/2$ y por tanto $(B-1)/(K-1)>s$. Sustituimos $J$ por $(B-1)/(K-1)-1$ y de nuevo podemos usar $q=s$ en la cota superior. Resulta
$$
 B\left(1-\frac{s}{K-1}\right)< m+c-\frac{s(s+1)}2 .
$$
El lado izquierdo es al menos $m-K$ por $sB\ge(K-1)(m-K)+1$ y $K-1\ge2s$. Se necesitaría
$$
 s(s+1)/2<K+c.
$$
Pero $m<2s^2$ da $K<2+\sqrt{3m}<2.5s$ y $c<(24s^6)^{1/4}$. Su suma es menor que $0.32s^2$ para $s\ge64$. Esto excluye todos esos $s$.

## 4. Número de rondas

Para mejorar la criba finita usamos los tamaños de los prefijos regulares, además del primer tamaño $q$. Sea $c_j$ la cantidad de rondas contadas en $c$ con prefijo de tamaño al menos $j$. Las rondas se numeran desde uno dentro de las contadas. Si en la ronda $i$ el prefijo mide $p_i$, retira regularmente $p_i+1$ filas. Al comienzo de esa ronda quedan al menos $\sum_{l=i}^c(p_l+1)$ filas. Como $u_1$ es menor que el alto del tablero, el pago regular al primer nivel es al menos esa suma menos uno, por el argumento de ARCOIRIS_UMBRAL, §3. Al sumar y usar que los $p_i$ no crecen se obtiene
$$
 R_1\ge c^2+\sum_{j\ge2}\binom{c_j+1}2.
 \tag{5}
$$
En efecto, la parte adicional sobre la suma de los impares es $\sum_i i(p_i-1)$.

Para $j\ge2$ se tiene
$$
 c_j\ge\max\{0,c-1-\lfloor\sqrt{3x(j-1)}\rfloor\}.
 \tag{6}
$$
Consideremos la primera ronda, contada o no, cuyo prefijo regular termina antes del nivel $j$. Si no hay tal ronda, $c_j=c$. Si $j>J$, se tiene $R_1\le(j-1)B$ directamente. En los demás casos, si hay rondas contadas posteriores, en esa primera ronda el nivel $j$ sale con resto menor que su oferta, o sale con cero. Los niveles uno y $j$ fueron regulares en todas las rondas anteriores. Su diferencia de necesidades no aumentó, por lo que no supera $R_1-R_j\le(j-1)B$. La oferta del primero es al menos la del nivel $j$. Tras el pago regular al primero su demanda queda por debajo de $(j-1)B$. Con $e$ rondas contadas posteriores se necesita al menos $e^2$ por la cuenta de impares. Sumando una posible ronda de transición se obtiene (6), pues $B<3x$.

Finalmente $(R_1+B)^2\le Bx^2$ por Cauchy sobre las cantidades $|F|-1$. Con $x\ge12$, la función $x\sqrt B-B$ crece hasta $B=3x$ en el intervalo considerado. Entonces
$$
 R_1\le\lfloor\sqrt{3x^3}\rfloor-3x.
$$
Usamos (5) y (6) para acotar $c$ por búsqueda binaria. El lado derecho de (5), con los mínimos de (6), crece con $c$. Para $x<12$ solo usamos $c\le\lfloor(k-1)/2\rfloor$.

## 5. Cálculo de los límites

El programa [criba_arcoiris.py](criba_arcoiris.py) usa aritmética entera. Para cada $x,t,K$ llama $L$ al mayor de los cuatro límites inferiores para $B$ de (2) que no usan $J$, redondeados hacia arriba. Descarta $L\ge3x-2K-3$. Para una cota superior $c_*$ de §4 se exige además
$$
 (L-x+1-c_*)(K-1)<q_* z-(K-1)\binom{q_*}2,
$$
donde
$$
 z=\min\{(K-1)(K-2),L-K\},
 \qquad q_*=\min\{t,\lceil z/(K-1)\rceil\}.
$$
En efecto, con $B$ en lugar de $L$ tenemos $J\le z/(K-1)$. Para cada $q\le\min(t,K-2)$, la pendiente respecto de $B$ del lado derecho es a lo sumo $q<K-1$. Si alguna elección funciona en $B$, también funciona en $L$. En $L$ se maximiza el lado derecho al elegir $q_*$ por diferencias consecutivas. Se permite el cero en este cálculo de una cota superior.

Para $s=3,\ldots,63$ buscamos el mayor tamaño menor $d_*$ aceptado, con $t=s$. Por (1), $r\le r_*=1+\lfloor(d_*-2)/(2(s-1))\rfloor$. Descartamos $r_*<3$. Para la clase intermedia usamos $t=r_*$, que es una relajación de (2), y $K\ge2s+1$. En ambos recorridos se aplica (3).

Queda una condición de capacidad. Ponemos $T=2s-1$ y escribimos $m-1=e(K-1)+b$ con $0\le b<K-1$. La pila de [TABLERO_DOS, §4](TABLERO_DOS.md#4-intercalación) tiene bloques de tamaños a lo sumo $K-1$ con suma $m-1$. Al truncar cada tamaño por $T$, su suma es al menos $eT+\min(T,b)$. Para verlo, si dos tamaños están estrictamente entre cero y $K-1$, transferimos unidades del menor al mayor hasta anular uno o completar el otro. Esto no aumenta la suma truncada. Al final queda a lo sumo un bloque parcial. Así es necesario
$$
 d_*>eT+\min(T,b).
$$
Retenemos el mayor $m$ que pasa todos estos filtros.

**Comprobación.** Ejecutamos por la cola `python3 -B criba_arcoiris.py`. Los valores de $s$ con alguna fila retenida fueron $3$ a $23$. Los máximos por separado de $s,d_*,r_*,m$ fueron $23,1087,25,1111$. La condición $n\le\max(d,m)$ de ARCOIRIS_TAMANOS da la última cota del resultado.

## 6. Límites del método

El descarte por el primer piso libre solo usa cotas necesarias para su fallo. No construye una clase que falle. Las cotas $d_*,r_*$ pueden haberse obtenido con parámetros distintos de los que retienen una fila para $m$. Por tanto la lista superviviente es una sobreestimación.

El primer intento usó solo $c^4<3x^3$. En el mismo cálculo quedaban valores de $s$ hasta 33 y tamaños hasta 2252. El uso de los demás prefijos da la mejora de §4. Aun así, se necesitan otras ideas o controles para decidir los casos supervivientes.

[Revisión independiente](REVISION_ARCOIRIS_COLINEAL.md).
