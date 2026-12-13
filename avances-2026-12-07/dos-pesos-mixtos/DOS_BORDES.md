# Dos puntos excepcionales y rectas de hasta tres fuera de ellos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Enunciado

Sea $N$ simple de rango tres. Dos puntos $p,q$ tienen pesos enteros positivos propios. Los $n$ puntos de $Q=N-\{p,q\}$ tienen un peso entero positivo común $w$. Llamaremos restantes a las rectas que evitan **ambos** puntos.

**Teorema con prueba asistida por computadora.** Si cada recta restante tiene a lo sumo tres puntos, el vector $h$ del dual de la expansión es una O-sucesión pura. No se acotan los tamaños de las rectas que pasan por uno o por ambos puntos.

El cálculo de §6 verifica desigualdades sobre particiones enteras. El resto de la prueba es simbólico. Usamos el resultado anterior de [PARED_H, §2](PARED_H.md) si alguno de los dos centros tiene solo rayos de tamaño a lo sumo dos fuera de $pq$. El caso de $Q$ colineal ya está en [CUBO](../h-salto/CUBO.md).

En adelante $Q$ tiene rango tres. Escribimos $d=|Q\cap pq|$. Las rectas por $p$ distintas de $pq$ reparten los $n-d$ puntos exteriores a $pq$ en grupos de tamaños $P=(A,a,\ldots)$, en orden decreciente amplio. Para $q$ la lista es $S=(B,b,\ldots)$. Cambiamos los nombres para tener $A\ge B\ge3$. Cada grupo de una lista corta a cada grupo de la otra en a lo sumo un punto. Así hay al menos $B$ grupos en $P$ y al menos $A$ en $S$.

## 2. Una cadena para cada extremo

Trabajamos con $w=1$ hasta el pegado. Elegimos una de estas orientaciones.

- Si $A\ge d$, tomamos como recta final $L_0$ en $Q$ el grupo inicial de $P$, de tamaño $K=A$. Los rayos finales en las paredes de $p,q$ tienen tamaños $A,d$. Las familias de rayos no finales son $F=P_{\rm cola}\cup\{d\}$ y $G=S$. Omitimos los ceros. Si $B\ge d$ también se admite el intercambio de las listas.
- Si $d>A$, tomamos $L_0=Q\cap pq$, $K=d$, y el rayo común como final en ambas paredes. Entonces $F=P$ y $G=S$.

En todos los casos los tamaños finales son a lo sumo $K$. Uno es $d$, con la convención de §3 si $d=0$. Los grupos de $F,G$ de tamaño al menos dos dan una vez cada recta de $Q$ distinta de $L_0$ que se prolonga hacia algún centro.

Sea $k=n-K$. El tablero tiene $K$ filas de longitud $k$ y una de cada longitud menor positiva. Para cada familia $F$ pedimos filas distintas de longitudes al menos
$$
 z_i(F)=\sum_{t\in F}(t-i)^+,\qquad 1\le i\le h=\max F-1.
$$
Para $G$ se usa la misma fórmula con $j=\max G-1$. En cada familia la lista decrece estrictamente y empieza a lo sumo en $k$. Para la familia del centro que contiene $L_0$ como rayo final esto es inmediato. La otra familia, si su final es $d$, tiene al menos $K$ grupos cuando $K$ es el tamaño del primer grupo opuesto. Además $h+j\le k$. En la primera orientación hay al menos $B-2$ grupos de $P$ después de los dos primeros, de modo que $k\ge d+a+B-2$. Con el rayo común final usamos $k\ge A+B-1$.

De las filas pedidas para $F$ hacemos una cadena con las etiquetas positivas $z_2,z_3,\ldots$. El primer pago $z_2$ usa las filas de $z_1,z_2$. Si solo hay $z_1$, apartamos su fila sin pagar. Repetimos para $G$. Reservamos los extremos opuestos del piso para estas dos cadenas.

Las rectas restantes son $r$ ternas y $e-r$ pares. Basta pagar $r$ con cadenas de una sola etiqueta, cada una en dos filas libres suficientes. En efecto, los pagos totales en el nivel $i\ge1$ son
$$
 z_{i+1}(F)+z_{i+1}(G)+r\,\mathbf1_{i=1}
 =\sum_{L\ne L_0}(|L|-1-i)^+ .
$$
Se entienden nulas las entradas ausentes.

Usamos los Lemas 0 y 4 de [RY](../../avances-2026-11-29/rayos/RESULTADO.md) como en [EXTERIOR_H, §1](EXTERIOR_H.md). En el piso $1\le s\le k$, cada cadena activa da una parte de longitud uno más la cantidad de etiquetas al menos $s$. Se completa con unidades hasta $n-s$. Hay capacidad por las filas distintas. Las partes de las cadenas de una etiqueta miden dos, menor que $K$. Una parte de extremo activa mide
$$
 \lambda_s=1+\#\{i\ge2:z_i\ge s\}.
$$
Si el final de su familia mide $f$, entonces $s\le z_{\lambda_s}\le n-f-\lambda_s$. Con $f=0$ la última desigualdad es estricta, pues hay al menos dos grupos positivos. Por tanto toda parte activa mide menos que $n-s$. Hay al menos dos partes por piso.

Las etiquetas de cada cadena decrecen estrictamente. Cada parte activa pierde a lo sumo uno al pasar al piso siguiente. Se cambia cada afectada $v$ por $(v-1,1)$, salvo la última afectada, que pasa a $v-1$. Si no hay pérdida se quita una unidad libre. Así se conserva la ventana de RY. La primera cadena permanece primera mientras vive. La última permanece última. Los cortes propios $l$ dan rectángulos $[0,l)\times[0,n-s-l)$ en $z=s-1$. El balance anterior da un ideal puro $I$ de grado $n-3$ con la serie requerida para $Q$.

## 3. Dos paredes simultáneas

Para cada familia ordenamos los números $0,\ldots,t-1$ de cada uno de sus grupos según la torre mixta de umbral dos de [RY, §10](../../avances-2026-11-29/rayos/RESULTADO.md). Primero van los valores de al menos dos en orden decreciente amplio. Después, los descensos $1,0$ y por último los ceros sueltos. Si los valores son $j_s$, la columna $z=s-1$ tiene altura $n-s-j_s$ en el otro eje de esa pared. La primera parte del piso limita la altura en $y$. La última la limita en $x$.

El Lema 15 de RY da la serie de cada contracción. Para $f=0$ incluimos todos los grupos en la torre de longitud $n$ y omitimos las columnas vacías del final. Las alturas no crecen y terminan en cero. En el numerador del lema queda
$$
 1-u^n-\sum_t(u^{n-t}-u^n)
 =1-\sum_t u^{n-t}+(\#\text{grupos}-1)u^n ,
$$
como se requiere.

En $s\le z_2$ vale $j_s=\lambda_s$ para el extremo correspondiente. Allí la altura proyectada coincide con la de la pared. En los demás pisos $j_s\le1$ y alcanza cualquier parte extrema positiva. La pared tiene longitud formal $n-f\ge k$. Una columna con $j_s=1$ tiene la misma altura que la siguiente. Así todo maximal de grado menor que $n-2$ está en la zona de coincidencia. Las dos paredes contienen las respectivas proyecciones y sus maximales bajos están cubiertos.

Las dos longitudes en $z$ no superan $n-d$. Si $d>0$, la pared con final $d$ alcanza ese largo por tener altura final $d$. Dilatamos por $w$ como en [PARED_H](PARED_H.md). El pegado de [CUBO](../h-salto/CUBO.md) con dos paredes y arista de largo $w(n-d)$ termina, una vez pagadas las filas.

## 4. Coste suficiente

Asignamos todos los pedidos positivos en orden creciente amplio. Cada uno recibe la menor fila disponible suficiente. Sea $c$ la suma de excesos sobre los pedidos. Se tiene
$$
 c\le hj .
$$
En efecto, primero en la lista infinita de enteros positivos, respetemos exactamente los $h$ pedidos de $F$. A cada pedido $v$ de $G$ asignemos el entero libre número $v$. Mide a lo sumo $v+h$. La asignación voraz minimiza la suma por intercambio. Podemos truncar a $k$ en la asignación voraz si hay copias suficientes.

Para verlo, sea $N_x$ el número de pedidos de valor al menos $x$, con $1\le x\le k$. La cantidad de filas usadas desde $k$ en adelante es a lo sumo el máximo de cero y los valores $N_x-(k-x)$. Basta mirar el último bloque consecutivo de filas ocupadas que contiene $k$. Si alguna familia contiene $1,\ldots,x-1$, vale $N_x\le h+j-x+1\le k-x+1$. En caso contrario, en cada familia los pedidos desde $x$ difieren en al menos dos. Si dos pedidos consecutivos difieren en uno, solo un grupo contribuye en el mayor y los valores menores llegan sin saltos hasta uno. Así $N_x\le 2\lceil(k-x+1)/2\rceil$. Alcanzan dos copias de $k$.

Sean $v_1\ge v_2\ge\cdots$ las filas libres. Pagamos con pares consecutivos. El máximo es $\sum_i v_{2i}$ y se puede pagar todo entero menor no negativo, omitiendo el par si se paga cero. El área inicial cuenta los pares fuera de $L_0$, es decir, salvo los internos a $L_0$. Los pedidos de cada grupo $t$ suman $\binom t2$. Por tanto
$$
 \sum_i v_i=2r+e-c,\qquad
 T=\sum_i v_i-2\sum_i v_{2i}\le k .
$$
La última desigualdad es la cota de la suma alternada. Basta probar $e\ge c+T$. En particular alcanza $e\ge hj+k$. Si $k\ge h+j+2$, queda al menos una fila menor que $k$. Las filas menores son distintas. Su suma alternada es positiva y menor que $k$. Según la paridad de las copias de $k$ queda $T\le k-1$.

## 5. Reducción a tamaños chicos

Sean $X=A-1$, $Y=B-1$. Para la primera orientación con $d\le A$ usamos $k=n-A$. Tenemos
$$
 e\ge Ad,\qquad 2e\ge d(n-d),\qquad 2e\ge X(n-A). \tag{1}
$$
Cada par entre el primer grupo de $P$ y el grupo común determina una restante distinta. Cada restante cubre a lo sumo dos pares entre el grupo común y su complemento. Por último, desde cada punto fuera del primer grupo de $P$ hay al menos $A-1$ pares restantes hacia ese grupo. Solo se puede perder uno por el rayo hacia $q$. Cada restante cubre a lo sumo dos de esos pares.

Si $d>A$, ahora $k=n-d\ge X+Y+1$. Tenemos $(d-2)k\ge X(X+Y+1)\ge2XY$. Por (1) alcanza $e\ge XY+k$.

Supongamos $d\le A$. El coste suficiente de §4 es $UY+k$ con $U=\max(a,d)-1$. Si $d\ge a$ y $d\ge3$, escribimos $k=d+B-1+t$ con $t\ge0$. El coste es $dB+t$. Para $t=0$ basta $e\ge Ad$. Para $t=1$ ahorramos uno en $T$ por §4 y usamos la misma cota. Para $t\ge2$ tenemos
$$
 2e\ge d(A+B-1+t)\ge2dB+2t-1
$$
porque $d(t-1)\ge 2t-1$. Basta redondear.

Consideremos ahora $X\ge8$. Un fallo en la primera orientación exigiría
$$
 (X-2)k<2UY,\qquad k\ge U+Y. \tag{2}
$$
De aquí $U,Y>X-4$. En efecto, si el menor fuera a lo sumo $X-4$, el cociente $2UY/(U+Y)$ sería a lo sumo $2X(X-4)/(2X-4)\le X-2$. Por el caso anterior queda $a>d$. Si $d>B$, entonces $d\ge X-1$ y $k\ge U+Y+d$. Esto contradice (2) pues
$$
 \frac{2UY}{U+Y+d}\le \frac{2X^2}{3X-1}\le X-2.
$$

Por tanto $d\le B$ y podemos intercambiar las listas. Sea $V=\max(b,d)-1$. Se cumple $U+V\le k-Y+1$. Si $b\ge d$, usamos los dos primeros grupos de cada lista. Sus uniones pierden a lo sumo cuatro puntos por intersecciones, así que $n\ge d+A+a+B+b-4$. Si $b<d$, usamos $n\ge d+A+a+B-2$.

El fallo de la segunda orientación daría por (1)
$$
 (X-2)k<2VX+2(X-Y).
$$
Sumando con (2) y usando $UY+VX\le X(U+V)$ llegamos a
$$
 X(Y-2)+Y<2k<\frac{4XY}{X-2}.
$$
Es imposible. En efecto, $4X/(X-2)\le16/3$ y $(X+1-16/3)Y\ge 5(X-13/3)\ge2X$ para $X\ge8$.

Quedan $3\le B\le A\le8$ y $0\le d\le A$. Desde cada punto se pierden a lo sumo $A+B-2$ vecinos por los dos centros. Cada restante contiene a lo sumo tres pares. Así
$$
 6e\ge n(n+1-A-B).
$$
Para $n\ge4A+8$ esto da $e\ge (A-1)^2+n$, pues $n(n-5-2A)\ge(4A+8)(2A+3)>6(A-1)^2$.

## 6. Verificación finita y límite

El programa [control_dos_bordes.py](control_dos_bordes.py) recorre $A+B-1+d\le n<4A+8$. Descarta por (1) y la última cota los casos con $e\ge XY+k$ garantizado. En el resto recorre todas las particiones de $n-d$ de máximos $A,B$ y de longitudes al menos $B,A$, respectivamente. Se admiten incluso pares de particiones que no se pueden cruzar. Se mejora la cota de $e$ redondeando hacia arriba la tercera parte de
$$
 \binom n2-\binom d2-\sum_{t\in P}\binom t2-\sum_{t\in S}\binom t2.
$$
Es la cantidad exacta de pares sobre restantes. Para cada par de listas se verifica $c+T$ de §4 con el primer grupo de $P$ y, si hace falta y $d\le B$, con el primero de $S$. Estos son los recuentos comprobados al ejecutar el programa.

| $A$ | Grupos $(B,d,n)$ tras el descarte | Pares de listas |
|---:|---:|---:|
| 3 | 19 | 517 |
| 4 | 46 | 3252 |
| 5 | 87 | 21532 |
| 6 | 121 | 54196 |
| 7 | 166 | 135858 |
| 8 | 223 | 311253 |

Ningún par quedó sin cubrir. Esto completa la prueba asistida. No se enumeraron los matroides ni los pesos.

**Intentos fallidos.** No basta fijar siempre la primera orientación y pagar todos los pedidos sin ajuste. Por ejemplo, $P=(3,3,2)$, $S=(3,1,1,1,1,1)$ y $d=0$ admiten los cruces. La cota por pares para $e$ es seis. La primera orientación no la certifica. El intercambio permite otra distribución de filas. Tampoco se puede invocar la estimación $2e\ge X(n-A)$ si hay rectas restantes de cuatro puntos. Una de ellas puede cubrir tres pares hacia el primer grupo. Además aparece una demanda de nivel dos que las parejas de filas solas no pagan. Esas dos pérdidas delimitan el argumento.

[Revisión independiente](REVISION_DOS_BORDES.md).
