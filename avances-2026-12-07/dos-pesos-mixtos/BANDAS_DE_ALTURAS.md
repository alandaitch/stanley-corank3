# Reservar posiciones para las rectas mixtas en cada peso

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres con pesos enteros positivos. Llamamos color a cada peso. Sean $m_v$ las multiplicidades y $m=\min_v m_v$. Consideramos solo las rectas de al menos tres puntos. Son monocromas si todos sus puntos tienen el mismo peso, mixtas en otro caso. Tomemos $K\ge3$ que acote las longitudes **monocromas**. Ponemos $C=\binom K2$. Para cada tipo mixto $\tau$ escribimos $s_\tau$ para su longitud y $f_\tau$ para su frecuencia, como en [RECTAS_POR_FRECUENCIAS](RECTAS_POR_FRECUENCIAS.md).

**Teorema.** En toda sucesión con $m\to\infty$ basta que
$$
 K^5=o(m),\qquad
 3\sum_{\tau\ \mathrm{mixto}} s_\tau\sqrt{f_\tau}\ \le\ \frac{m}{8C} \tag{1}
$$
para que desde cierto índice el vector $h$ del dual de la expansión sea una O-sucesión pura. La cantidad de colores y sus pesos pueden variar. No se pide ninguna cota adicional sobre la cantidad de rectas monocromas.

**Corolario.** Con cantidad de colores y longitud de todas las rectas acotadas, y con cada color presente en una proporción positiva fija, basta que la cantidad de rectas mixtas de al menos tres puntos sea $o(n^2)$ al crecer el número $n$ de puntos. También basta una proporción cuadrática suficientemente pequeña. En efecto, para $J$ tipos mixtos de longitud a lo sumo $k$ y $F$ rectas mixtas, el lado izquierdo de (1) se acota por $3k\sqrt{JF}$. Podemos acotar $J$ solo con $k$ y la cantidad de colores.

La prueba es a mano. En §4 damos la condición finita. La reserva para todos los tipos mixtos puede sustituirse por un consumo específico en cada color.

## 2. Pérdidas de un color

Usamos [ALTURAS_POR_INTERVALOS, §4](ALTURAS_POR_INTERVALOS.md), abreviada AI. En la palabra destinamos $t$ posiciones consecutivas de peso $v$ a las pérdidas de este color. En su triángulo de celdas $(i,j)$, $1\le i<j\le t$, la pérdida será $D_{ij}=v d_{ij}$. Aquí $d_{ij}$ es un entero no negativo elegido por nosotros. Si es positivo, necesitamos
$$
 d_{ij}=1+\min(d_{i+1,j},d_{i,j-1}) . \tag{2}
$$
Para $j=i+1$ lo fijamos en cero. Entonces $d_{ij}\le j-i-1$ por inducción. No se usan celdas externas a este triángulo en (2).

Sean $F_k$ las cantidades de rectas monocromas de este color de longitud $k$, con $3\le k\le K$. La expresión (2) de RECTAS_POR_FRECUENCIAS pide $L_j$ celdas de valor exactamente $j$, donde
$$
 L_j=\sum_{k\ge j+2}(k-1-j)F_k,\qquad
 \alpha_j=L_j-L_{j+1}=\sum_{k\ge j+2}F_k,\qquad 1\le j\le K-2 .
$$
Se pone $L_{K-1}=0$. En efecto cada una aporta $[v]_x^2[jv]_x$ y en una recta de longitud $k$ hay $k-1-j$ pares con $j$ interiores. Trabajaremos con las diferencias $\alpha_j$, no crecientes y no negativas.

## 3. Rectángulos dentro del triángulo

Elegimos un entero $B>K$. Usamos rectángulos de $B$ filas y $h+1$ columnas, con $1\le h\le K-2$. La primera columna de cada rectángulo es nula y la última fila también. Para $1\le p\le B-h$ ponemos en las primeras $p$ filas
$$
 0,1,2,\ldots,h .
$$
En cada fila siguiente restamos uno a cada entrada positiva hasta anular todo. Se verifica (2). A la izquierda de cada valor positivo hay una unidad menos. En la fila siguiente de su columna el valor se mantiene o baja una unidad. La última fila ya es nula porque $p+h\le B$.

Un rectángulo aporta $p+h-j$ celdas de valor $j$ para $1\le j\le h$. Por tanto consume $p$ unidades de $\alpha_h$ y una de cada $\alpha_j$ con $j<h$. No consume otras.

Llenamos las demandas en orden decreciente de $h$. Si el saldo de $\alpha_h$ es $A>0$, elegimos $\lceil A/(B-h)\rceil$ rectángulos, repartiendo $A$ entre ellos con $1\le p\le B-h$. Hay saldo suficiente en **cada** nivel menor porque se restó lo mismo a todos los niveles aún no tratados y el número de rectángulos es a lo sumo $A$. Con saldo cero no se usa ninguno. Al terminar se realizaron todas las diferencias, y por tanto todas las cantidades $L_j$.

El área total de los rectángulos es a lo sumo
$$
 U=\frac{B}{B-K}\sum_{k=3}^K\left(\binom k2-1\right)F_k+BK^2 . \tag{3}
$$
En efecto usamos a lo sumo $\alpha_h/(B-h)+1$ rectángulos de ancho $h+1$. Se suma y se usa $\sum_{h=1}^{k-2}(h+1)=\binom k2-1$.

## 4. Espacio y condición finita

Dividimos las $t$ filas en bandas completas de $B$ filas, dejando el resto sin usar. En la banda que termina en la fila $b$ se pueden usar las columnas $b+1,\ldots,t$. Toda celda está estrictamente por encima de la diagonal y una de valor positivo queda al menos a dos columnas de ella. Los rectángulos no se afectan entre sí porque cada aplicación de (2) en un valor positivo queda dentro del suyo.

Colocamos los rectángulos uno después de otro en cada banda. Si el siguiente no cabe pasamos a la próxima banda. La anchura desperdiciada al pasar es menor que $K$. Basta que
$$
 U\ \le\ B\sum_{l=1}^{\lfloor t/B\rfloor}\max(0,t-lB-K). \tag{4}
$$
Si quedase algún rectángulo, el área ya colocada alcanzaría al menos el segundo miembro, en contradicción con el área total.

Para las mixtas usamos los segmentos de [RECTAS_POR_FRECUENCIAS, §3](RECTAS_POR_FRECUENCIAS.md). Si se usan $z_v$ letras de color $v$ basta (4) en cada color con $t=m_v-z_v$ y sus $F_k$. No hace falta (1) en esta versión finita. Concatenamos los segmentos mixtos y los bloques monocromos. Dejamos en cero las demás pérdidas. En cada celda positiva los dos vecinos de la recurrencia están en su propia pieza. Las correcciones se suman por tipos de recta, con lo cual AI da la pureza y la serie.

## 5. Cota asintótica

Tomamos $B=4KC$. Escribimos $M=m_v$. Por (1) y el reparto por productos se tiene $z_v\le M/(8C)$. Por disjunción de los pares en las rectas del color,
$$
 \sum_{k=3}^K\left(\binom k2-1\right)F_k
 \le (1-1/C)\binom M2 .
$$
Así
$$
 U\le\frac{1-1/C}{1-1/(4C)}\frac{M^2}{2}+BK^2
 \le \left(1-\frac{3}{4C}\right)\frac{M^2}{2}+BK^2 .
$$
El segundo miembro de (4) es al menos $t^2/2-O((B+K)t)$, con constante absoluta. En efecto reemplazar en cada banda las anchuras $t-i$ por la del final menos $K$ pierde a lo sumo $B+K$ por fila. En las filas sueltas la anchura es menor que $B$. Por $t\ge (1-1/(8C))M$ resulta una cota inferior de
$$
 \left(1-\frac{1}{4C}\right)\frac{M^2}{2}-O((B+K)M).
$$
Tanto $BK^2$ como $(B+K)M$ son $o(M^2/C)$ uniformemente en los colores porque $M\ge m$ y $K^5=o(m)$. Por tanto se cumple (4) simultáneamente. Esto prueba el teorema. $\square$

## 6. Dónde se pierde el ahorro

Si en cada banda se repitiera el patrón $0,1,\ldots,h$ hasta la última fila, el salto a una fila vacía daría en la última columna $1+\min(0,h-1)=1$, insuficiente para $h\ge2$. Las filas de descenso son necesarias en este diseño. Como consumen una unidad de cada diferencia inferior, no se pueden agregar después de fijar todos los recuentos.

La reserva por color es proporcional a $1/C$ en (1). Para una recta monocroma de longitud comparable al tamaño de su color la estimación de §5 no alcanza. Tampoco se concluye para mezclas densas arbitrarias.

[Revisión independiente](REVISION_BANDAS_DE_ALTURAS.md).
