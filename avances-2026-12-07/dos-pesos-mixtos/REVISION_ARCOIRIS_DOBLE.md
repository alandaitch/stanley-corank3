# Revisión independiente del peso máximo hasta el doble del medio

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable a la demostración de [ARCOIRIS_DOBLE](ARCOIRIS_DOBLE.md).** Revisé también las 35 entradas de su tabla. El margen correcto con $k=9,s=6$ es dos. No afecta la conclusión.

## Selección de la clase intermedia

Para $w\le2v$ basta $R_2\ge k$ en la clase de peso $v$ si ésta tiene rango tres. En efecto, $R_{\lceil w/v\rceil}\ge R_2$. La alternativa que queda en la clase mayor se cubre por la disyunción de [GIRO_EXTERIORES](GIRO_EXTERIORES.md). Si se intercambia el papel de las clases y se usa $v$ para intercalar, se tiene $u\le v$ como se requiere. La prueba con $R_2<k$ no requiere comparar $v$ con $w$.

## Tablero del primer piso libre

La cuenta de pares da $A=B+2R_1+\sum_{i\ge2}R_i$. Las incidencias fuera de la recta máxima dan $\sum R_i\le\binom k2$ porque una secundaria de tamaño $t$ tiene al menos $t-1$ puntos allí. Se deduce $k\ge3$ de $R_1\ge k$.

La primera etiqueta $h$ requiere dos filas máximas. A lo sumo otra etiqueta de la cadena vale $h$. Todas las demás consumen filas distintas menores que $h$. Para las filas sobrantes, los valores posibles de los pagos de un par consecutivo forman el intervalo entero desde cero hasta la menor longitud. El cero omite el par. Así los pagos totales alcanzan cualquier entero desde cero hasta la suma de los mínimos. Al duplicar esa suma se obtiene el área libre menos la diferencia alternada $W$. Restando $2(R_1-h)$ queda exactamente $B-(n-1)-W$.

El balance no pide realizar la lista de secundarias en un punto menos. Se mantienen las cantidades por tamaño al sumar todos los pisos antes del tramo de partes únicas. El primer piso admite la segunda composición de la pila intercalada porque sus saltos son a lo sumo $v$. La junta final y las fusiones son las de GIRO_EXTERIORES.

## Estimaciones y tabla

El número de filas de largo al menos $s$ cambia por una unidad al bajar una altura, salvo en los largos retirados bajo $h$. Hay a lo sumo $J-1$ excepciones. Cada tramo alternante aporta a lo sumo su semilargo más un medio al número de alturas impares. El redondeo global da (5).

Revisé el límite $K\ge k/2+2$ usando $A'-2\binom k2$. En su complemento se tiene $k\ge2K-3$. La cuenta de pares cruzados da $2B\ge(K-1)k+1$. Para $K\ge6$ alcanza incluso al sustituir $k=2K-3$ en $(K-5)k-2K+5$. Para $K=5$ y $k\ge7$ basta $k-3\ge\lfloor(k+2)/2\rfloor$.

Para $K=4$ recalculé la tabla con las filas explícitas ordenadas de mayor a menor. Sumé los valores de índice impar y resté los de índice par, empezando en índice uno. Obtuve los márgenes siguientes, en orden de $s$ desde cero.

| $k$ | Márgenes |
|---|---|
| 5 | 0, 2, 2, 4, 4 |
| 6 | 2, 0, 0, 0, 2, 2 |
| 7 | 4, 4, 2, 2, 0, 0, 0 |
| 8 | 6, 4, 4, 2, 2, 0, 0, −2 |
| 9 | 8, 8, 6, 6, 4, 4, 2, 2, 0 |

Para $k=9,s=6$ las filas son $8,8,7,5,4,3,2,1$. Dan $W=4$ y $A-2X-s=18$. El margen es $18-12-4=2$.

Para $k=8,s=7,x=20$ no quedan pares secundarios. Al mínimo de 27 pares exteriores solo pueden añadirse múltiplos no negativos de dos y tres, pues desplazar una terna o una recta de cuatro completamente fuera agrega dos o tres. No se llega a 28. Disminuir $x$ en uno eleva el margen en dos. Para $k\ge10$ la cota cuadrática es positiva desde $k=10$. Esto cubre todos los tamaños del caso restante.
