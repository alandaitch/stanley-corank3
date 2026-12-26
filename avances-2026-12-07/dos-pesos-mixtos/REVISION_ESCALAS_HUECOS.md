# Revisión independiente de la separación por escalas

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable** a [ESCALAS_HUECOS](ESCALAS_HUECOS.md). Revisé a mano la elección de las clases, las dos tablas binarias, los ajustes de costes y la transición a los dos recorridos. La constante obtenida es existencial.

## 1. Elección

En la sucesión de fallos se tiene $L=o(n)$ y $L^2\log(L+2)=o(n^2)$. Si el coste libre inicial de las rectas enteramente exteriores y de los perfiles pequeños alcanzara $n^2/8$, la selección de [VIAJE_HUECOS](VIAJE_HUECOS.md) lo conservaría, y bastaría [CRUCE_HUECOS](CRUCE_HUECOS.md). Las demás clases suman por tanto más de $n^2/4$ con margen de orden $n^2$.

Las subdivisiones de ambas coordenadas en intervalos de longitud $S/1000$ agregan un factor absoluto. Los valores fijos de $t$ y los de $2t-s$ definen cadenas. La suma de $W$ en una escala cuesta $O(S)$ porque las potencias de dos se suman geométricamente. El número de clases en la escala es $O(\log(L+2))$. El coste de todas las clases descartadas es así $o(n^2)$. La mayor escala conservada garantiza el coste exigido entre los perfiles de $2\le s<2S$, incluso si la clase concreta elegida solo aporta una fracción pequeña.

El coste de la clase asegura una cadena de al menos $10^8n$. Tras quitar entre $10^6n$ y $10^6n+6S$ quedan más de $10^7S$ centros porque cada uno cuesta a lo sumo $6S$. El tratamiento de $s\le1$ conserva los dos extremos permitidos en VIAJE_HUECOS. En la primera columna, $8S$ y $8S+1$ dominan las longitudes pedidas. Cuando hacen falta $8S$ doses se recuperan al menos $(10^6n/(6S))(S/100)$, suficiente por $S=o(n)$. Cuando $t_*$ es pequeño basta la multiplicidad de tres centros de su valor fijo.

## 2. Tablas iniciales

Para $q$ longitudes enteras distintas, la media de las $i$ mayores excede la de las restantes en al menos $q/2$. Esto da el margen $i(q-i)/2$ de §3. El redondeo de la media en el intervalo de $q+1$ posiciones deja un residuo entero entre cero y $q-1$, que se compensa quitando la posición indicada. Las tablas de cargas $t,x$ pueden superponerse al estar separados los intervalos. En el tramo de filas donde la tabla inferior puede aportar una unidad, la superior da una en cada columna de centro.

En §4, las medias de $s$ en prefijos de longitud $q\ge S/2$ varían en menos de uno por paso. Lo mismo vale para $x$. El valor de $q-\bar s$ aumenta en pasos de menos de dos. El punto de prueba con $13\le\bar s-q\le15$ satisface (2) por la identidad cuadrática. Con $q\ge\bar s-15$ y $2\bar t\le\bar s-10000$ se tiene $\sqrt{2q\bar t}+3<q$. El aporte del siguiente centro al total de $t$ es a lo sumo $2\bar t$. Con $b\ge\sqrt{2q\bar t}-1$ y $q\ge S-15$ alcanza aumentar $b$ a lo sumo cuatro. Esto da el límite superior de ocho para el lado izquierdo de (2).

Verifiqué las comparaciones de sumas de las cargas mayores en ambos regímenes de $t$. Para $t<S/100$ basta el extremo $j=b-1$ y la igualdad en $j=1$ de la diferencia cóncava. Para $t\ge S/100$ el límite $0.6b$ sirve hasta $b/2$. En la mitad superior, el límite $0.31b$ permite la comparación directa o las cargas restantes mayores que $0.29b$ superan la suma de los $b-j$ enteros menores. Si existe $g>0$ es importante usar el [lema binario](COLUMNAS_RAYOS.md) desde $\{g\}$ hacia $[1,b]$. En esa frontera la tabla nueva aporta diferencia de prefijo cero o menos uno. El estado inicial aporta uno. La diferencia total es admisible.

En §5, al sumar $\bar s-q\in[12000,12002]$ y $2\bar t-\bar s\in[-10000,10000]$ y descontar uno antes de dividir por dos, la posición inicial de la banda baja queda en los límites pedidos. Las separaciones y el coste de completar las posiciones faltantes son uniformes.

## 3. Dos medias y una longitud omitida

En §6 se tiene $8192\le P\le S$. El número de subclases es a lo sumo $100(601 S/P+1)$, de modo que $9\cdot10^6 S$ centros alcanzan para hallar más de $10P$ en una sola. En cada subclase $4t=y+(2t-s)$ y $4x=3y-(2t-s)$ dan la variación a lo sumo $P/100$ para $t,x$. La reserva de ambos extremos permite equilibrar respecto de $Y$ hasta $3S$ pasos, con error acumulado a lo sumo $3S/1000$. Al parar en $q\ge S-12$ el error de la media es menor que uno.

De $10\le\bar s-q\le12$ se sigue el intervalo de $p_0$. Para $p_0+m_0+1$ el error de redondeo respecto de $\bar t+\bar x$ es uno menos la suma de dos partes fraccionarias. Esto da la distancia menor que dos a $Y$. Con $c$ par y $p-c$ igual a cuatro o cinco hay al menos $c$ centros disponibles en la subclase. Como sus desviaciones de $Y$ suman cero, siempre existe uno para mantener la suma parcial en valor absoluto por debajo o a la altura de $P/100$. Resulta $|Y'-Y|<1$.

Al elegir primero $p+m+1=\lceil Y'\rceil$ se tiene $0\le\Delta<c$. Si $1\le\Delta<p-c$, al sumar $c$ llegamos a $[p-c,p-1]$. El cambio de $p_0$ a $p$ da diez unidades de margen y $m$ queda entre $m_0$ y $m_0+16$. Las longitudes añadidas en §7, antes de la omisión, suman $c(p+m+1)$. Después de la omisión suman exactamente $cY'$.

La parte baja de las nuevas columnas aporta en la fila $i\le p$ un total de $c$ más el número de longitudes bajas al menos $i$. Por tanto, al escribir cada entrada como $2-\lambda_{ij}$, se obtiene
$$
 \sum_j\lambda_{ij}=(i-p+c)^++\mathbf1_{i\le\Delta}.
$$
Si $\Delta>0$ el paso de $\Delta$ a $\Delta+1$ aumenta en uno el primer sumando y anula el segundo. No hay descenso. La fila inicial tiene suma cero o uno, la final tiene suma $c$, y se recorren todos los valores de uno a $c$. En la parte alta, $\rho$ recorre esos valores en orden inverso. Así las dos listas conjugadas de sumas de fila tienen entradas distintas. Puede añadirse una fila inicial nula al aplicar el lema binario.

Las cargas equilibradas $l_j$ suman $\binom{c+1}2+\Delta$. Al sumar las fórmulas de $r_j$ la corrección total es $-\Delta$, por lo que su media es $(c+1)/2$. La desviación es a lo sumo $1+2P/100<c/4$. En particular ambas tablas admiten los márgenes. En cada pareja $\beta_j=\alpha_k$ y $\beta_k=\alpha_j$. El límite $c\le\bar s(q)/2$, junto con $P\le S$ y $l_j+l_k\le c+6$, asegura un tramo central de unos no vacío. En las dos fronteras de la zona media las filas exteriores de las columnas llevan uno. La primera columna cambia las diferencias de frontera de cero a uno y la segunda las restaura. Dentro de la zona media las diferencias parten de uno y bajan a lo sumo una unidad. Después se puede reponer $\Delta$, si hubo omisión, con una sola columna libre de unos en las primeras $\Delta$ filas. Se respetan las posiciones altas ya ocupadas.

## 4. Dos recorridos

La provisión de centros de la clase elegida supera el coste de todo el intervalo inicial. Por tanto, el primer recorrido puede llegar hasta el extremo de paridad impar $8S-1$. La condición $M_0\ge\max x+5$ cuando hay recorrido separa los tramos de cada cruce. Después de cerrar ambos huecos e igualar la paridad, el segundo recorrido atiende primero a los centros con $s<2S$. Al pasar a una escala mayor se pagó al menos $n^2/4-O(n)$ en los centros de escalas anteriores, suficiente para que el extremo alcance $n/2$. Si el primer centro de escala mayor llega como segundo miembro de un cruce, basta aplicar la misma comparación al extremo superior de ese cruce. Los dos huecos nuevos son mayores que $2L$ desde cierto índice.

El coste libre inicial y de las correcciones no supera $11000n$. Frente a $F\ge10^6n$ no puede faltar espacio para el cruce siguiente. El coste residual menos la suma de distancias, dividido por dos, admite al menos $F/3$ doses. Las restricciones finales si $E$ es no vacío son las de VIAJE_HUECOS. La prueba conserva la hipótesis de hasta tres exteriores por recta distinta de $T$.
