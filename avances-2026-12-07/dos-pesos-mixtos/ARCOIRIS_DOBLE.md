# Ternas arcoíris con peso máximo hasta el doble del medio

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sean tres clases no vacías de un matroide simple de rango tres, de pesos enteros positivos $u\le v\le w$. Toda recta de al menos tres puntos que toca más de una clase debe ser una terna con un punto de cada clase. Las rectas internas de cada clase son arbitrarias.

**Teorema.** Si $w\le 2v$, la serie del dual de la expansión se realiza por un ideal puro en tres variables.

Consideremos la clase de peso $v$. Le asignamos los datos de [D′](../../continuacion-2026-11-27/informe.md). Usamos $n$ para su tamaño, $K$ para el tamaño de una recta máxima y $k=n-K$. Excluimos esa recta al contar las rectas secundarias $F$. Escribimos
$$
 R_i=\sum_F (|F|-1-i)^+,\quad i\ge1.
$$

Si la clase es colineal o $R_2\ge k$, aplicamos [GIRO_EXTERIORES, §1](GIRO_EXTERIORES.md) tomando como $U,V,Q$ las clases de pesos $v,w,u$. En efecto, $\lceil w/v\rceil\le2$. La clase de peso $w$ queda libre por la unión de los dos casos de ese resultado.

Si la clase tiene rango tres y $R_2<k$, la usamos ahora como $V$, con $U$ de peso $u$ y $Q$ de peso $w$. Cuando $K\le3$ basta [PILA_ARCOIRIS](PILA_ARCOIRIS.md). Si $R_1<k$ basta [el primer piso libre](GIRO_EXTERIORES.md#2-una-pila-con-el-primer-piso-libre). Queda el caso
$$
 K\ge4,\qquad R_2<k\le R_1.
 \tag{1}
$$
A continuación lo resolvemos con independencia de los cocientes de pesos. Necesitamos solo $u\le v$ para el paso de la pila.

## 2. Una cadena y varias parejas

Sea $B$ el número total de rectas secundarias, incluidos los pares. Ponemos
$$
 h=k-1,\qquad A=Kk+\binom k2,\qquad A'=A-(n-1).
$$
Los pares exteriores a la recta máxima o con un único extremo en ella dan
$$
 A=B+2R_1+\sum_{i\ge2}R_i.
 \tag{2}
$$
En efecto, una secundaria de tamaño $t$ aporta $1+2(t-2)+\binom{t-2}2=\binom t2$. Además cada secundaria contiene al menos $t-1$ puntos exteriores. Por tanto
$$
 \sum_{i\ge1}R_i\le\binom k2.
 \tag{3}
$$
En particular (1) exige $k\ge3$.

Reservamos el primer piso de D′ para $n-1$ unidades. Para los demás pisos usamos el tablero con $K$ filas de longitud $h$ y una fila de cada longitud entre $1$ y $h-1$. Su área es $A'$. Queremos pagar las mismas demandas $R_i$ de la clase original.

Sea $J$ el máximo de $|F|-2$ sobre las secundarias. La primera cadena tiene etiquetas
$$
 h, R_2,R_3,\ldots,R_J.
$$
Si $J=1$ solo lleva $h$. Las etiquetas positivas desde la segunda son estrictamente decrecientes. Se admite el empate de la segunda con la primera en $h$. Usamos dos filas de longitud $h$ para la primera y una fila de la longitud exacta de cada etiqueta siguiente. Esto es posible porque $R_2\le h$ y $K\ge4$.

Ordenamos las longitudes libres $f_1\ge f_2\ge\dots$ y añadimos un cero final si su cantidad es impar. Cada par sucesivo permite otra cadena de una sola etiqueta de valor entre uno y $f_{2i}$, o se omite. Sea
$$
 W=\sum_i(f_{2i-1}-f_{2i}).
$$
Por (2) alcanza para pagar el resto $R_1-h$ si y solo si
$$
 B-(n-1)\ge W.
 \tag{4}
$$
En efecto, dos veces la capacidad restante es el área libre menos $W$. El área libre es $A'-2h-\sum_{i\ge2}R_i$. Se puede elegir cualquier total entero hasta la capacidad.

Estas cadenas satisfacen las reglas de [D′, §4](../../continuacion-2026-11-27/informe.md). La mayor parte mide a lo sumo $J+1\le K-1$. Ningún piso de masa al menos $K$ tiene una única parte. Los pisos que siguen al primero de unidades tienen masas $n-2,\dots,K$. Por encima de ellos se usa la parte única en cada masa menor que $K$. El primer piso libre admite la siguiente composición. Las cantidades de partes mayores o iguales que $i+1$ en los primeros $k$ pisos suman $R_i$. La masa total de esos pisos sigue siendo $A$. Por la [prueba del primer piso libre](GIRO_EXTERIORES.md#2-una-pila-con-el-primer-piso-libre) se obtiene la serie correcta y se intercalan las letras de peso $u$. El resto de aquella prueba solo usa las reglas de los cortes y la primera composición de unidades. Así basta demostrar (4).

## 3. Cotas de desperdicio y de rectas

La cantidad $W$ es el número de alturas enteras $s\in[1,h]$ en las que hay una cantidad impar de filas libres de longitud al menos $s$. Esto se ve sumando la diferencia de cada par por alturas. En particular
$$
 W\le h,\qquad W\le\left\lfloor\frac{h+J}{2}\right\rfloor.
 \tag{5}
$$
Para la segunda cota, la paridad se alterna salvo cuando falta la fila única de una longitud menor que $h$. Faltan a lo sumo $J-1$ de ellas. Quedan a lo sumo $J$ tramos de alternancia. Cada tramo de longitud $l$ aporta a lo sumo $(l+1)/2$.

Si $K\ge k/2+2$, las fórmulas (2) y (3) dan
$$
 B-(n-1)\ge A'-2\binom k2=(k-1)(K-1-k/2)\ge k-1.
$$
Esto alcanza por (5). Suponemos en adelante $k\ge2K-3$.

Cada secundaria de tamaño $t$ cubre a lo sumo $2+(t-3)^+$ pares con un extremo en la recta máxima y el otro exterior. Por (1),
$$
 2B\ge Kk-R_2\ge (K-1)k+1.
$$
Si $K\ge6$, se obtiene
$$
 2(B-(n-1)-h)\ge (K-5)k-2K+5\ge0,
$$
donde la última desigualdad usa $k\ge2K-3$. Si $K=5$, resulta $B\ge2k+1$. Por eso $B-(n-1)\ge k-3$. Como $k\ge7$ y $J\le3$, vale $k-3\ge\lfloor(k+2)/2\rfloor\ge W$.

## 4. Recta máxima de cuatro puntos

Quedan $K=4$ y $k\ge5$. Ponemos $x=R_1$ y $s=R_2$. Las secundarias tienen tamaños dos, tres o cuatro. Sean $p,t,s$ las cantidades respectivas. Entonces
$$
 x=t+2s,\qquad A=p+3x,\qquad B=A-2x-s.
$$
Se tiene $A=k(k+7)/2$. Como $s\le k-1$, resulta $B\ge A/3-(k-1)$. Para $k\ge10$ esta cota es al menos $k+3+(k+1)/2$, pues $k^2-8k-15\ge0$. Por (5) alcanza.

Para $5\le k\le9$ tomamos la cota entera
$$
 x\le X=\min\left(\lfloor A/3\rfloor,\binom k2-s\right).
$$
El segundo término viene de (3). Las filas libres son dos de longitud $h$ y una de cada longitud de $1$ a $h-1$, suprimiendo además una de longitud $s$ si $s>0$. En la altura $j$ quedan $2+h-j-\mathbf 1_{j\le s}$ filas de longitud al menos $j$. Usamos la paridad de esta expresión para calcular $W$. La tabla muestra la cota inferior $A-2X-s-(k+3)-W$ para el margen de (4).

| $k$ | $s=0$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 0 | 2 | 2 | 4 | 4 | | | | |
| 6 | 2 | 0 | 0 | 0 | 2 | 2 | | | |
| 7 | 4 | 4 | 2 | 2 | 0 | 0 | 0 | | |
| 8 | 6 | 4 | 4 | 2 | 2 | 0 | 0 | −2 | |
| 9 | 8 | 8 | 6 | 6 | 4 | 4 | 2 | 2 | 0 |

En la única entrada negativa, $k=8$ y $s=7$, basta descartar $x=X=20$. Si ocurriera, $p=A-3x=0$. En las secundarias, la suma de los mínimos de pares exteriores sería $x+s=27$. Los pares exteriores reales suman $\binom82=28$. Una terna disjunta de la recta máxima agrega dos sobre su mínimo. Una recta de cuatro disjunta agrega tres. Las secundarias que la cortan realizan su mínimo y no hay rectas de dos puntos. Es imposible agregar exactamente uno. Por tanto $x\le19$ y también aquí se cumple (4). Esto termina la prueba.

## 5. Límites

El primer intento usaba solo una cadena. Cuando $R_1\ge k$ la primera etiqueta pedida supera el alto $k-1$ del tablero reducido. Las cadenas de una etiqueta reparan precisamente ese exceso. Si $R_2\ge k$, la segunda etiqueta tampoco cabe y esta construcción deja de ser válida. En el teorema se usa entonces el giro. Para $w>2v$ el giro puede exigir niveles posteriores de la clase intermedia que ya no alcanzan $k$. No se deduce aquí la afirmación para pesos arbitrarios.

[Revisión independiente](REVISION_ARCOIRIS_DOBLE.md).
