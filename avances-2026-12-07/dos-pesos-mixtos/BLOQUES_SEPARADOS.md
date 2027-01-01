# Dos marcas por bloque cuando los pesos están separados

13 de diciembre de 2026. Dos instancias de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

En un matroide simple de rango tres cada recta tiene a lo sumo tres puntos. Hay $n$ ordinarios de peso común $w$ y $r\ge1$ marcas de pesos $a_1\ge\cdots\ge a_r$. Los pesos son enteros positivos. Escribimos
$$
 M=a_1,\qquad B=a_r,\qquad D=M-B .
$$
Usamos los pesos originales, sin dividir por $w$.

**Teorema.** Si
$$
 B\ge w,\qquad a_i-a_{i+1}\ge w\quad (1\le i<r),\qquad
 n\ge r(D/w+2),
$$
el vector $h$ del dual de la expansión es una O-sucesión pura.

La cota no crece al sumar el mismo peso a todas las marcas. No se pide que tengan el mismo residuo módulo $w$. Por ejemplo, para $a_i=A+(r-i)(w+1)$, con $A\ge w$, basta $n\ge r(r+1)+r(r-1)/w$.

Combinamos los comienzos móviles de [POSICIONES_FRACCIONES](POSICIONES_FRACCIONES.md), abreviada PF, con los grupos de [DOS_MARCAS_POR_POSICION](DOS_MARCAS_POR_POSICION.md). La prueba es a mano. Tratamos primero $r\ge3$, con $n\ge r(r+1)$.

## 2. Pisos y bloques

Seguimos PF, §§2 y 5. Usamos $T=r$ pivotes ordinarios, luego las marcas en el orden dado y por último los demás ordinarios, salvo dos puntos finales. Cada terna paga una sola fusión. En una terna con al menos dos marcas usamos el piso de la primera marca. Para cada marca $i$, llamamos $d_i$ a la cantidad de sus ternas con otra marca y un ordinario, y $f_i$ a la cantidad con dos ordinarios. En los primeros $\min(T,f_i)$ pisos ordinarios se fusiona esa marca con un ordinario. Las restantes $H_i=(f_i-T)^+$ ternas de ese tipo piden parejas de ordinarios en la fila de la marca. Las ternas sin marcas se pagan en pisos ordinarios. Se usa el [balance por recta](INTERCALAR_MARCAS.md), como en PF.

Tras borrar la marca $i$ quedan $m_i=r-i$ marcas. Cada parte marcada es una pareja fusionada de marcas o lleva una marca sola con un posible ordinario. Si $d'_i$ es el número de ordinarios en las partes marcadas, el número de unidades ordinarias sueltas vale
$$
 U_i=n-T-d'_i-2H_i\ge r .
$$
En efecto $2f_i+d_i\le n$ y $d'_i\le d_i\le r-1$. Para $f_i\ge T$ basta la primera cota y para $f_i<T$ usamos $n\ge3r$. Una unidad mide $w$.

Cada pareja fusionada forma un bloque. Entre las partes de una marca dejamos separada la de menor masa si hay una cantidad impar. Ella forma el bloque incompleto. Las demás partes de una marca se agrupan de dos en dos sin fusionar, con la mayor primero. Conservamos su corte interior. Ordenamos los bloques por masa no creciente de su primera parte, con el incompleto al final de los empates.

Si $m_i$ es par agregamos al final una unidad ordinaria como bloque de reserva. Si es impar no lo hacemos. En ambos casos hay
$$
 l_i=\lfloor m_i/2\rfloor+1
$$
bloques contando la posible reserva. La suma de las masas de todas las partes del bloque $j$ se denota por $Q_{i,j}$. Su primera parte mide $P_{i,j}$. La lista de estas últimas masas sigue en orden no creciente ya que $B\ge w$.

## 3. Comienzos y presupuesto

Para $1\le j\le l_i$ ponemos $p_{i,j}=\sum_{h<j}Q_{i,h}$. Fijamos el comienzo del bloque $j$ en una posición $s_{i,j}$ congruente con $p_{i,j}$ módulo $w$. Empezamos con $s_{1,1}=0$. Para $1\le j<l_1$ tomamos $s_{1,j+1}$ mínimo con el residuo pedido y
$$
 s_{1,j+1}-s_{1,j}\ge2(M+w)+(r-2j-1)(w-1).
$$
En los pasos siguientes ponemos, para $j\le l_{i+1}$,
$$
 \delta_{i,j}=(p_{i,j}-p_{i+1,j})\bmod w\in[0,w-1],
 \qquad s_{i+1,j}=s_{i,j}-\delta_{i,j}. \tag{1}
$$
La posición uno se mantiene en cero. El bloque $j+1$ se usa solo hasta $i=r-2j$. Por tanto el espacio entre los comienzos de $j$ y $j+1$ es al menos $2(M+w)$ mientras se usa.

Ese espacio cubre el bloque $j$ porque cada uno contiene a lo sumo dos marcas y dos unidades. Los huecos son múltiplos no negativos de $w$. Para estimar su suma usamos los pesos distintos de las marcas en **todos** los bloques anteriores al último.

Sea $k=l_i-1$. Por (1) y el redondeo inicial tenemos
$$
 s_{i,k+1}\le s_{1,k+1}\le2kM+k(r+1-k)w .
$$
En efecto, al sumar los $k$ espacios usamos a lo sumo $2(M+w)+(r-2j)(w-1)$ en el de índice $j$. Sea $G$ la masa total de los huecos y $E$ la de las unidades ya usadas en los bloques, incluida la reserva cuando corresponde. Para hallar $G+E$ basta restar de $s_{i,k+1}$ los pesos de las marcas de los primeros $k$ bloques y sumar las unidades usadas en el último.

- Si los primeros $k$ bloques son completos, sus $2k$ marcas pesan en total al menos $2kB+k(2k-1)w$. El último bloque usa a lo sumo una unidad. Luego
$$
 G+E\le2kD+\bigl(k(r-3k+2)+1\bigr)w .
$$
- Si entre los primeros $k$ está el incompleto, todo bloque posterior a él es una pareja fusionada. En efecto, el incompleto se eligió de masa mínima entre las partes de una marca y va al final de los empates. Por tanto el último bloque no consume unidades. Además $M+w\ge2B+w$ pues una pareja fusionada pesa por lo menos $2B+w$. Así $B\le D$. Los primeros $k$ bloques tienen $2k-1$ marcas y suman en pesos de marcas al menos $(2k-1)B+(2k-1)(k-1)w$. En consecuencia
$$
 G+E\le2kD+B+\bigl(k(r-3k+4)-1\bigr)w
 \le (2k+1)D+\bigl(k(r-3k+4)-1\bigr)w=:F(k).
$$

Para $k=0$ se tiene $G+E\le w$. Para $k\ge1$ la cota $F(k)$ cubre ambos casos. Como $D\ge(r-1)w$ y $k\le(r-1)/2$, se cumple
$$
 F(k)\le rD+rw .
$$
En detalle, para $r=2k+1$ basta $k(5-k)-1\le2k+1$, equivalente a $(k-1)(k-2)\ge0$. Para $r>2k+1$ el lado derecho menos $F(k)$ crece en $D+(1-k)w\ge0$ por unidad de $r$, manteniendo $D,k$ fijos. Esto prueba la cota.

Tenemos $G+E\le(n-T)w$. Así hay masa ordinaria suficiente. Se ponen en los huecos tantas de las $H_i$ parejas obligatorias como quepan. Si se agotan, alcanza la masa para completar con unidades. Si sobran, basta una unidad por hueco impar en unidades de $w$. Hay $k\le r-1$ huecos y $U_i\ge r$ incluso antes de apartar la posible unidad reservada. El resto va al final de la fila.

## 4. Ventana entre marcas

Pasamos del piso $i$ al $i+1$. Sea $b=a_{i+1}$ el peso del pivote nuevo. Una parte anterior de peso $h>b$ que empieza en $s$ prohíbe cortes nuevos en $(s,s+h-b)$. Basta cubrir ese abierto con una parte nueva. Toda ventana fallida estaría estrictamente dentro de una parte anterior.

### 4.1. Partes marcadas

Una parte de una marca distinta de la de peso $b$, con una posible unidad, mide a lo sumo $b$. Por ello toda parte marcada de masa $h=b+t>b$ es la primera de su bloque. Si solo lleva una marca tiene que ser la de peso $b$ acompañada de una unidad. En ese caso la otra parte de su bloque, si existe, es menor.

Sea $j$ el índice de ese bloque. Entre los $j$ primeros bloques hay al menos $j-1$ que no llevan la marca de peso $b$. Cada uno de estos empieza con una parte de masa al menos $b+t$. Por tanto es una pareja fusionada. Ambas marcas pesan al menos $t+w$ porque ninguna supera $b-w$. Llamemos fuertes a las $2j-2$ marcas de $j-1$ de esas parejas. Todas permanecen en la fila siguiente. Había al menos $2j-1$ marcas en la anterior. Así $l_{i+1}\ge j$, contando la posible unidad reservada al final.

Sea $H=P_{i+1,j}$. Basta
$$
 H\ge t+\delta_{i,j} . \tag{2}
$$
En efecto, la primera parte del bloque nuevo de índice $j$ empieza en $s_{i,j}-\delta_{i,j}$. Si $H\ge t+w$ ya vale (2). En otro caso las fuertes tienen que ocupar los primeros $j-1$ bloques nuevos. Los llenan con dos marcas por bloque, aunque en alguno no estén fusionadas. Ninguna otra marca de peso al menos $t+w$ puede quedar fuera de esos bloques. En particular, entre los primeros $j$ bloques anteriores había uno con la marca de peso $b$. Si no, tendríamos $2j$ marcas fuertes en vez de $2j-2$.

Si el bloque con la marca de peso $b$ era el de índice $j$, los primeros $j-1$ bloques de ambas filas contienen exactamente las mismas marcas. Sus sumas son congruentes módulo $w$. Así $\delta_{i,j}=0$. Si el bloque era una pareja fusionada, su otra marca, de peso $t$, permanece fuera de los primeros $j-1$ bloques nuevos. Por el orden de las primeras partes $H\ge t$. Si no era una pareja fusionada tenemos $t=w$ y $H\ge w$ aun en la reserva.

Si el bloque con la marca de peso $b$ estaba **antes** del de índice $j$, llamemos $c$ al peso de la otra marca de ese bloque. Si no había otra marca ponemos $c=w$. La masa del bloque es congruente a $b+c$ módulo $w$. Se cumple $c\ge t$. Para una pareja fusionada se sigue del orden de las masas. Si la primera parte era $b+w$, se tiene $t\le w\le c$. También se cumple $H\ge c$, pues la otra marca, cuando existe, permanece fuera de los primeros $j-1$ bloques nuevos. Si no existe usamos la reserva como cota inferior de $H$.

En este caso el bloque anterior de índice $j$ era una pareja fusionada de masa $b+t$. Los primeros $j-1$ bloques nuevos reúnen las marcas fuertes. Por tanto
$$
 p_{i,j}-p_{i+1,j}\equiv b+c-(b+t)=c-t\pmod w .
$$
Como $c-t\ge0$, su residuo mínimo no negativo es a lo sumo $c-t$. Se obtiene $t+\delta_{i,j}\le c\le H$. Esto completa (2).

### 4.2. Partes ordinarias

Si $b\ge2w$ no hay otra prohibición. Con $b<2w$ la marca de peso $b$ tiene que ser la última por la separación. Antes de retirarla solo hay una parte marcada al principio, de masa $b$ o $b+w$. Cada pareja ordinaria posterior empieza en $b+hw$ para un entero $h\ge0$. El abierto prohibido es $(b+hw,(h+2)w)$. No contiene ningún múltiplo de $w$ porque $b\ge w$. Todos los cortes nuevos son múltiplos de $w$.

## 5. Regiones ordinarias y cierre

En el prefijo reservamos para cada marca un intervalo de longitud $a_i+w$, en orden de índice. Como en PF, va primero fusionado y después abierto con las partes $a_i,w$. Al abrirlo, su corte tiene testigo a distancia $w$. En la región libre de ese piso de índice $s$ hay $n-s-r$ unidades antes de formar parejas. Al pasar al primer piso de marca la ventana mide $a_1\ge2w$. Solo puede prohibir cortes la parte inicial si todavía mide $a_1+w$. El abierto $(0,w)$ no contiene cortes nuevos.

Las ternas de tres ordinarios se pagan con parejas dentro de la región libre del prefijo y en los pisos del sufijo. En dos pisos consecutivos del prefijo los cortes de las regiones libres son congruentes entre sí módulo $w$. En el sufijo y al entrar a él son múltiplos de $w$. Una pareja no impide la ventana de anchura $w$ en estas regiones.

No fusionamos las dos unidades del piso final. La capacidad de PF, §5, es al menos
$$
 \frac{\binom n2-r^2-n-1}{2}.
$$
Alcanza para las a lo sumo $\binom n2/3$ ternas de ordinarios. En efecto para $n\ge13$ tenemos $r^2+n+1\le2n\le n(n-1)/6$. Con $n=12$ solo queda $r=3$ y $9+12+1=22$.

Todos los pisos tienen al menos dos partes. En los de marca esto se sigue ya de $U_i\ge r$. El balance por rectas da la serie y las ventanas aseguran cierre por divisores. Las esquinas al final de cada espesor alcanzan el grado de la masa inicial menos tres. Esto concluye para $r\ge3$.

### Una o dos marcas

Usamos $T=0$. En el piso de la primera marca, si queda otra, ponemos su parte al principio. En la transición a la segunda, de peso $b$, la única parte marcada previa mide $b$ o $b+w$. No impide ningún corte nuevo de la retícula ordinaria y las parejas ordinarias se tratan por §4.2. La disjunción de los rayos garantiza sitio para las parejas de cada marca. Con dos marcas $n\ge6$. Con una sola y $n\ge4$ también alcanza la capacidad del sufijo por [POSICIONES_PAREJAS, §3](POSICIONES_PAREJAS.md). Para $n=3$ se usa allí la misma pila si los tres ordinarios no son colineales y el producto por el intervalo de la marca si lo son. Para $n=2$ los tres puntos son independientes y basta la caja de sus tres pesos. Esto termina la prueba. $\square$

## 6. Qué no basta

No se puede suponer que cada bloque de índice $j$ mida a lo sumo $2(a_{j+1}+w)$. Por ejemplo, con $w=1$ y marcas de pesos $100,99,98,80,79,78,77$ se pueden fusionar las dos parejas $80,79$ y $78,77$ en el primer piso de marca. Las dos marcas $99,98$ forman un bloque de partes separadas. Es el tercero y mide $197>2(80+1)$. Basta poner como ternas las dos que pagan esas fusiones y completar por pares. El §3 usa espacios individuales más largos y recupera la cota global sumando los pesos de las marcas distintas.

Si falla la separación puede haber una parte de masa mayor que $b$ con una marca distinta de la de peso $b$ y un ordinario. Tampoco se deducen las $2j-2$ marcas fuertes de §4.1. La prueba no trata esa situación.

[Revisión independiente](REVISION_BLOQUES_SEPARADOS.md).
