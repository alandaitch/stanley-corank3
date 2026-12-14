# Columnas adicionales con saltos dispersos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

En [PICOS_Y_PARES](PICOS_Y_PARES.md), abreviada PP, los centros de una recta completa tienen pesos enteros positivos arbitrarios. Los $n$ exteriores tienen un peso común. Cada recta distinta de la elegida contiene a lo sumo $H+1$ exteriores para un entero fijo $H\ge3$. En un centro, $s_j$ cuenta sus rayos con al menos $j+1$ exteriores. La altura $h$ es el mayor $j$ con $s_j>0$ o cero si no lo hay. Son excepcionales los binarios, los de altura dos con $s_1=1$ y los de altura tres con $s_2=1$.

**Teorema.** En PP se puede suprimir la condición $\max s_2=o(n)$. También se puede admitir una tercera familia de $o(n)$ centros de altura $h\ge2$ con la sola condición individual $s_{h-1}\ge2$.

En particular para $H=3$ obtenemos la siguiente formulación. Supongamos que los excepcionales y las rectas libres cuentan al menos $c n^2$ pares exteriores para $c>0$ fijo. Si para algún $\eta>0$ fijo
$$
 \sum_{\substack{\text{no excepcionales}\\s_{h-1}<\eta n}}s_2=o(n^2),
$$
entonces desde cierto índice el vector $h$ del dual de la expansión es una O-sucesión pura. En efecto todos los no excepcionales de altura dos o tres satisfacen $s_{h-1}\ge2$. Se usan como grandes los que alcanzan $\eta n$ en el penúltimo nivel.

La prueba es a mano. En vez de reservar un intervalo entero para cada columna adicional, solo se reservan los instantes en los que su entrada cambia de valor.

## 2. Elegir las columnas adicionales

En la segunda familia de PP sea $D_2=\sum s_2=o(n^2)$. Ponemos
$$
 \delta_n=\max(n^{-1/2},\sqrt{D_2}/n).
$$
Pasamos a la tercera familia todos los centros de la segunda con $s_2>\delta_n n$. Pasan a lo sumo $D_2/(\delta_n n)\le\sqrt{D_2}=o(n)$ centros. Si $D_2=0$ no pasa ninguno. Todos cumplen $s_{h-1}\ge2$ por la condición individual de PP. En la segunda familia restante se cumplen ambas cotas de (1) de PP. Usamos para ella el mismo intervalo $I$ de PP, §3, de largo $o(n)$.

Los centros de la tercera familia tienen coste total $E_*=o(n^2)$ pues cada uno cuesta a lo sumo $Hn/2$. No se retira ninguno. Hacemos la selección de cadenas, artificiales, bordes y extremos $P,Q$ de PP, §5. Solo cambia la identidad de costes, que ahora es
$$
 c(P)+c(Q)+E_1+E_2+B+D_0+E_*=\binom n2 .
$$
Aquí $B,D_0$ corresponden a la segunda familia restante. Los $E_i$ siguen siendo de orden $n^2$ porque las artificiales se obtienen del mismo fondo libre. El número de instantes de $P,Q$ es acotado y sus uniones incluyen todos los pasos de borde.

## 3. Una columna por movimiento

Elegimos $\sigma=1/(10(H+1))$. Para cada columna adicional construimos una secuencia de entradas. Empieza y termina en cero. En su tramo positivo usamos en orden

- una copia de cada nivel $1,\ldots,h-1$ en la subida,
- las $s_h$ copias de la altura $h$,
- $s_j-1$ copias de cada nivel $j=h-1,\ldots,1$ en la bajada.

Los tramos de bajada no se anulan por $s_j\ge2$ para $j<h$. En los $h$ instantes de subida se gana una unidad y en los $h$ de bajada se pierde una unidad. El tramo positivo tiene largo
$$
 \sum_{j=1}^h s_j\le\frac H{H+1}n .
$$
En efecto la partición de los exteriores tiene al menos $n/(H+1)$ grupos, cada uno de los cuales aporta un cero. Podemos elegir el primer instante de subida en $[2\sigma n,4\sigma n]$ y todos los instantes quedarán en $[1,n-1]$ lejos de $I$.

Hacemos las elecciones sucesivamente, prohibiendo que alguno de los $2h$ instantes coincida con uno de $P,Q$ o con uno ya escogido. Cada instante prohibido descarta a lo sumo $2H$ posibles comienzos. Solo hay $o(n)$ descartes. No se exige disjunción de los tramos positivos.

Llamamos $U$ a la unión de los instantes de bajada y $V$ a la de los de subida. Ambos conjuntos tienen el mismo cardinal $o(n)$. En un estado que contenga $U$ y evite $V$ podemos colocar las columnas adicionales en cualquier orden, reemplazando para cada una sus instantes de bajada por los de subida. Esa diferencia de valores de estado da exactamente las entradas de la columna. Cada prefijo corresponde a un conjunto de instantes. El coste aumenta en $c(V)-c(U)=E_*$.

## 4. Ajuste de los estados

En la unión de PP, §4, sean $X$ el estado justo antes de las adicionales y $X'$ el estado después. Desde $X'$ hacemos la tabla intermedia de PP para la segunda familia restante, hasta $Y$. En $X$ prescribimos $U$ y en $X',Y$ prescribimos $V$. En cada caso se excluye el otro conjunto. Los tres estados llevan $P$ y evitan $Q$. En $I$ se usan los mismos estados de PP, coincidiendo $X,X'$ allí.

En PP, §§4.1 y 4.2, reservamos $U\cup V$ además de las demás posiciones. En §4.2 los extremos de las parejas se eligen evitando también $U\cup V$. Esto solo añade $o(n)$ prohibiciones. Siguen existiendo dos intervalos disjuntos disponibles de largo proporcional a $n$ para PP, §2.2. En efecto se pueden tomar en $[\sigma n/2,\sigma n]$, fuera de $I$, sin instantes de las adicionales ni de las parejas de §4.2, y evitando la cantidad acotada de posiciones de $P,Q$.

Restamos $c(U)$ del coste pedido al primer color. El error adicional cabe en $O(n(a_n+1))$ con el nuevo número $a_n=o(n)$ de posiciones reservadas. Se toma $l$ de PP, §2.2, con ese nuevo valor. Las densidades y los pedidos del segundo color se conservan, incluido el cardinal de PP, §4.1. Resultan
$$
 c(X)=c(P)+E_1,\quad c(X')=c(X)+E_*,\quad
 c(Y)=c(X')+B+D_0 .
$$
Las diferencias de valores de estado entre $X'$ e $Y$ son exactamente las requeridas por la tabla intermedia. En efecto ambos contienen $V$ y ninguno contiene $U$. Al aplicar el flujo de PP no se exige conservar los instantes de $V$ en los prefijos interiores de esa tabla. El tramo de las adicionales ya quedó completo. Solo hay que conservar los de $I$ en los prefijos de la parte binaria como en PP, §4.3.

El cambio lineal de las sumas de fila de los dos bloques grandes es $o(n)$ por los cardinales y $E_*=o(n^2)$. Persisten las aproximaciones uniformes de PP y la prescripción en los bordes. Se obtienen las tablas de ambos bloques y las mismas paredes que en esa nota. Así las columnas adicionales entran con sus multiplicidades exactas, se cumple la ventana y se aplica el balance de PP, §6. Esto prueba el teorema. $\square$

## 5. Límites

La condición $s_{h-1}\ge2$ asegura la bajada de la secuencia de §3. Si $s_{h-1}=1$, la única copia de ese nivel ya se usó en la subida. Tampoco se garantiza la elección de los comienzos cuando se prohíben demasiados instantes. Se conservan la condición de coste libre o excepcional de PP y la de coste de las partes altas de la segunda familia.

[Revisión independiente](REVISION_SALTOS_DISPERSOS.md).
