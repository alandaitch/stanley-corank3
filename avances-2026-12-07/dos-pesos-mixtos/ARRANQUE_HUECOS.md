# Arranque con un intervalo y parejas de columnas

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Criterio

Usamos la geometría de [VIAJE_HUECOS](VIAJE_HUECOS.md). En un matroide simple de rango tres, los puntos de una recta completa $T$ tienen pesos enteros positivos arbitrarios. Los $n$ puntos exteriores tienen un mismo peso entero positivo $w$. Cada recta distinta de $T$ contiene a lo sumo tres exteriores.

Un centro en $T$ tiene $t$ rayos de tres puntos y $s-t$ de dos puntos. Su perfil es $(t,s)$. Su columna tiene $t$ doses y $s$ unos. Su coste es $2t+s$. Sus dos longitudes son $t$ y $x=t+s$, omitiendo el cero cuando corresponda.

Quitamos temporalmente solo los centros con $s\le1$. Sus perfiles forman una cadena. En el núcleo, las rectas enteramente exteriores dan $U$ unos y $V$ doses libres, con $U\ge V$. Escribimos $F=U+2V$. Los centros conservados tienen $s\ge2$.

**Teorema.** Supongamos $F\ge100n$. Sean $C$ y $B$ enteros con $n\ge C+4$. Pedimos lo siguiente.

- Todos los centros conservados tienen $x\le C-10$.
- Entre ellos hay un grupo de al menos $C$ centros de coste común $C$. En este grupo $B=\max s\ge100$, $t\ge3B/4$ y la diferencia entre el mayor y el menor $t$ es a lo sumo $B/100$.

Entonces el núcleo admite (P) con la primera columna necesaria para reinsertar la cadena. Por tanto el vector $h$ del dual de la expansión es una O-sucesión pura.

La prueba es a mano. Arrancamos con dos intervalos de longitudes mediante [BANDAS_SALTOS](BANDAS_SALTOS.md). A continuación usamos parejas de columnas. La suma de las dos entradas de cada pareja es constante en las filas centrales. Dos tablas binarias permiten ajustar los márgenes en las filas de los lados. El resultado es un intervalo inicial con todas las longitudes ocupadas. Luego sirve [CRUCE_HUECOS](CRUCE_HUECOS.md).

## 2. El primer intervalo

Representamos cada prefijo por un estado $S\subseteq[1,n-1]$. Su suma numérica en la fila $i$ es $\#\{a\in S:a\ge i\}$, con filas $1,\ldots,n$ desde el primer piso. Se cumple (P) si cada prefijo es un estado. La primera columna es de base cero. Si retiramos un centro de perfil $(1,1)$, usamos un dos seguido de un uno. Su terna los aporta. Si no, usamos un uno. Las demás entradas son cero. Así el estado contiene las longitudes $1,2$ o solo $1$. No hay reserva de última columna. Esta primera columna basta para la cadena por [PARED_LATERAL](PARED_LATERAL.md).

En el grupo elegido ordenamos los centros de cualquier manera. Por la constancia del coste, $s$ varía en a lo sumo $B/50$. Escribimos $\bar s(q)$ para la media de los $s$ de los primeros $q$ centros. Tomamos el mayor $q$ con $q+4\le\bar s(q)$. Existe pues $s\ge0.98B$. Además $C\ge2.5B$ por el centro con $s=B$. Tenemos
$$
 0.98B-5\le q\le B-4,\qquad 4\le\bar s(q)-q<6.
$$
En efecto, al pasar a $q+1$ la media cambia en menos de uno y la condición falla. Escribimos $\bar t$ para la media correspondiente de los $t$ y ponemos
$$
 p=\left\lfloor\bar t-\frac{q+1}2\right\rfloor,\qquad
 a=p+q+1,\qquad m=C-p-1 .
$$
Se tiene $B/4\le p\le0.51 B+2$ y $3\le C-2a<7$ por $2\bar t+\bar s(q)=C$. Los intervalos $[p+1,a]$ y $[C-a,m]$ son disjuntos. Están lejos de las posiciones uno y dos.

**Mayoración.** Usaremos dos observaciones. Si $q$ enteros distintos tienen media $\mu$, los $h$ mayores suman al menos $h\mu+h(q-h)/2$. Basta ordenarlos, restar $1,\ldots,q$ y usar que los restos son no decrecientes. Si otras $q$ cantidades de media $\mu$ se apartan de ella en a lo sumo $q/4$, las $h$ mayores suman a lo sumo
$$
 h\mu+\min(h,q-h)\,q/4\le h\mu+h(q-h)/2 .
$$
Así la lista de enteros distintos mayoriza la otra.

Elegimos $q$ longitudes distintas en $[p+1,a]$ de suma $q\bar t$. Para ello quitamos $a-\delta$, con $\delta=q\bar t-qp-\binom{q+1}2$ entero entre cero y $q-1$. En el segundo intervalo tomamos las imágenes de esas longitudes por $j\mapsto C-j$. Suman lo que cuestan los saltos $x=C-t$ del grupo inicial. En ambas listas la mayoración pedida vale porque $B/100\le q/4$.

Aplicamos la construcción de dos intervalos de BANDAS_SALTOS, §1, solo a esos $q$ centros. En cada intervalo la tabla binaria empieza vacía y termina en las longitudes elegidas. Se usa el mismo orden de centros. Los soportes quedan anidados porque ambos intervalos tienen tantas longitudes ocupadas como centros. El estado previo en uno y dos no interfiere. En efecto, los estados de cada tabla quedan dentro de su intervalo. Por debajo del mínimo todas las columnas de carga positiva valen uno y por encima del máximo todas valen cero.

Faltan una longitud en cada intervalo y a lo sumo cinco entre ellos. Las llenamos con columnas libres de unos. Para llenar $j$ usamos unos en las primeras $j$ filas. Queda ocupado $[p+1,m]$ además de las posiciones de la primera columna.

## 3. Expandir el intervalo

Sea $c$ el mayor entero par a lo sumo $p-4$. Así $p-c$ es cuatro o cinco. Hay al menos $c$ centros restantes del grupo, pues $q+c<C$. Elegimos $c$ de ellos y los emparejamos de cualquier manera. Colocaremos las columnas de cada pareja consecutivamente.

Queremos añadir exactamente las longitudes
$$
 [p-c,p-1]\quad\text{y}\quad [m+2,m+c+1].
 \tag{1}
$$
El coste de esos dos intervalos es $c(p+m+1)=cC$. Usamos tres tramos de filas. En $i\le p$ una columna $j$ tiene entradas $2-\lambda_{ij}$, con $\lambda_{ij}\in\{0,1\}$. En $i\ge m+2$ tiene entradas $\rho_{ij}\in\{0,1\}$. En el medio, $p+1\le i\le m+1$, la suma de ambas columnas de cada pareja será dos.

### 3.1. Las tablas binarias

Las sumas de fila pedidas a las tablas de $\lambda$ y $\rho$ son
$$
 \sum_j\lambda_{ij}=(i-p+c)^+\quad(i\le p),\qquad
 \sum_j\rho_{ij}=(m+c+2-i)^+\quad(i\ge m+2).
$$
Así se obtienen las demandas de (1). Para cada pareja $j,k$ ponemos
$$
 l_j=c/2,\qquad l_k=c/2+1,\qquad
 r_k=l_j+t_j-t_k,\qquad r_j=l_k+t_k-t_j .
$$
Las letras $l_j,r_j$ indican las sumas de la columna $j$ de $\lambda,\rho$ respectivamente. Cada tabla tiene suma total $\binom{c+1}2$. Las sumas de columna se apartan de la media $(c+1)/2$ en a lo sumo $1/2+B/100\le c/4$, pues $c\ge B/4-5$.

Por la mayoración de §2, $1,\ldots,c$ mayoriza ambas listas. El [lema binario](COLUMNAS_RAYOS.md#3-el-tramo-binario-entre-dos-estados) da las dos tablas en el orden elegido. Las sumas de fila van de cero a $c$ por unidades, con las filas nulas adicionales que hagan falta. En $\rho$ se invierte el orden de filas al aplicar el lema. En cada prefijo las sumas de $\lambda$ suben en cero o uno al crecer $i$. Las de $\rho$ bajan en cero o uno. Esto da las diferencias exigidas por (P) en cada tramo. Las filas $p$ de $\lambda$ y $m+2$ de $\rho$ son enteramente de unos. En las filas uno, dos y tres de $\lambda$ solo hay ceros. Por tanto las longitudes ocupadas por la primera columna no interfieren.

### 3.2. El medio

Sea $M=m-p+1=C-2p$. A la columna $j$ le faltan en este tramo
$$
 \alpha_j=t_j-p+l_j
$$
doses. La cantidad de ceros que necesita es
$$
 \beta_j=M-\alpha_j-(s_j-l_j-r_j)
         =m+1-x_j+r_j .
$$
Como $m+1=C-p$ y $x_j=C-t_j$, la elección de §3.1 da $\beta_j=\alpha_k$ y $\beta_k=\alpha_j$. Además $\alpha_j,\alpha_k\ge1$ porque $t_j,t_k\ge3B/4>p$. Queda al menos un uno en cada columna. En efecto,
$$
 M-\alpha_j-\alpha_k
 = C-t_j-t_k-c-1
 \ge 0.98B-c-1>0 .
$$

En orden creciente de $i$, escribimos en la primera columna de la pareja
$$
 0^{\alpha_k},\qquad
 1^{M-\alpha_j-\alpha_k},\qquad
 2^{\alpha_j}.
$$
Los exponentes indican repeticiones. En la segunda ponemos el complemento a dos. Se conservan los perfiles.

La diferencia previa de filas $i,i+1$ para $p+1\le i\le m$ era uno, porque el intervalo estaba ocupado. La primera columna la reduce en cero o uno. La segunda la restaura. En los dos bordes $i=p,m+1$ la diferencia previa era cero. Las entradas exteriores inmediatas al tramo son siempre uno, por las filas llenas de las dos tablas binarias. En el medio, la primera columna empieza en cero y termina en dos. Por tanto las dos diferencias de borde suben a uno y al terminar la pareja vuelven a cero. Así se cumple (P) en todos los prefijos.

## 4. Completar el estado y terminar

Tenemos todas las longitudes hasta $m+c+1=C-(p-c)$, salvo las que falten hasta $p-c-1$ y las dos longitudes $p,m+1$. Completamos con unos libres hasta $K=C-1$ o $K=C$, el que tenga la paridad de $n-1$. El coste libre inicial $D$ de todas las operaciones hasta aquí es a lo sumo $15n$. En efecto, se usó una primera columna de coste a lo sumo tres y a lo sumo siete longitudes en §2. Ahora se añaden a lo sumo cuatro longitudes de suma a lo sumo diez en el extremo inferior, dos más en el medio y a lo sumo cinco en el superior. Basta $14n+13\le15n$.

Aplicamos [CRUCE_HUECOS, §§2 a 4](CRUCE_HUECOS.md) a los centros restantes, ordenándolos ahora por $s$ no decreciente. Partimos de $[1,K]$ sin reserva. El cruce solo usaba la cota sobre $K$ para separar las contribuciones bajas y altas. Aquí todos los $x$ son a lo sumo $C-10$ y los huecos nuevos están por encima de $K$. Hay al menos dos longitudes nuevas porque $n\ge C+4$. La corrección final cuesta a lo sumo $\max s\le n/2$. Así el gasto adicional $D'$ de unos sigue siendo a lo sumo $17n$.

Hay suficientes unos porque $U\ge F/3\ge D+D'$. Si no quedara sitio para un cruce, el coste restante sería a lo sumo $2n$. Pero quedarían por gastar al menos $F-D-D'\ge68n$ de coste libre. Al terminar los centros, el primer par de huecos tiene distancia a lo sumo $n/2$ y los restantes son consecutivos. La suma de las distancias es a lo sumo $n$. Así, para los pares finales $a<b$,
$$
 2\sum a\ge F-D-D'-n\ge F-33n\ge2F/3 .
$$
Podemos colocar los doses restantes por VIAJE_HUECOS, §5. En efecto, $V\le F/3$ y, sin reserva, cada par admite desde cero hasta $a$ doses. Se completa la tabla. La primera columna de §2 garantiza la reinserción. $\square$

## 5. Una familia realizable de anchura creciente

Sea $C$ una potencia de tres suficientemente grande y $n=3C$. Usamos como exteriores el espacio vectorial de $n$ elementos sobre el cuerpo de tres elementos. Hay $(n-1)/2$ direcciones, con $C$ ternas disjuntas en cada una. Dejamos cien direcciones enteramente exteriores. Dan $F=100n$.

En cada dirección restante elegimos un entero
$$
 C/3-\lfloor C/6000\rfloor\le t\le C/3 .
$$
Repartimos las direcciones entre los enteros del intervalo con cantidades que difieren en a lo sumo uno. Para cada dirección usamos tres centros propios. Guardamos $t$ ternas para cada uno, todas disjuntas. En las $b=C-3t$ ternas que quedan damos uno de sus tres pares a cada centro, distinto para cada uno. Cada centro tiene $t$ ternas y $b$ pares sobre grupos disjuntos. El perfil es $(t,C-2t)$. Se añaden los puntos unitarios que faltan.

Tomamos la recta de todos los centros, sus rectas con cada rayo y las ternas de las cien direcciones apartadas. Cada par de puntos pertenece a una sola recta. En particular los tres pares de una terna dividida se usaron en tres rectas distintas. Esto define un matroide simple de rango tres.

Todos los centros tienen coste $C$ y hay más de $C$ centros. Se cumplen las condiciones del teorema con $B=C/3+2\lfloor C/6000\rfloor$. Los perfiles distintos son incomparables dos a dos. Su cantidad crece linealmente con $n$. Cada perfil aparece una cantidad acotada de veces, pues hay un número lineal de direcciones y se repartieron casi por igual. Por tanto al quitar una clase de valor fijo de $t$ como en VIAJE_HUECOS el coste libre sigue siendo $O(n)$. Las cotas de coste de esa nota y de CRUCE_HUECOS son cuadráticas en esta familia. No bastan para $C$ suficientemente grande.

## 6. Obstáculo

La construcción por parejas requiere $\beta_j=\alpha_k$ y $\beta_k=\alpha_j$. Con costes diferentes, las ecuaciones para $l_j,r_j$ traen una restricción global. Los dos intervalos de (1) cuestan exactamente $c(p+m+1)$. Si la suma de costes de los $c$ centros no coincide con ese número, estos destinos son imposibles. No se deduce el caso sin hipótesis de concentración.

[Revisión independiente](REVISION_ARRANQUE_HUECOS.md).
