# Transportar columnas de altura acotada en un intervalo corto

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Enunciado de tablas

Usamos los estados de [TRANSPORTE_INTERIOR](TRANSPORTE_INTERIOR.md), abreviada TI. Un estado es un conjunto de instantes distintos entre $1$ y $n-1$. En la fila $r$ su valor es la cantidad de instantes no mayores que $r$. Un salto en el instante $a$ tiene coste $n-a$.

Cada columna pide $s_j$ entradas de valor $j$, para $1\le j\le h$, y el resto ceros. Su altura es $h$. Suponemos
$$
 s_1\ge s_2\ge\cdots\ge s_h\ge1 .
$$
Para alturas $h\ge2$ ponemos la condición
$$
 s_{h-1}\ge\max(2,2h-6).
 \tag{1}
$$
En alturas dos, tres y cuatro solo se requieren dos entradas de valor penúltimo. En altura uno no se pide nada más. Las cantidades y alturas pueden variar de una columna a otra. Sea $D$ el coste total, sumando $j s_j$ de todas las columnas y niveles. Sea $L$ el máximo de los $s_1$.

**Lema.** Para cada altura máxima fija $H$ existe $C_H$ con la siguiente propiedad. En cualquier intervalo de instantes de largo al menos
$$
 C_H\bigl(\lceil\sqrt D\rceil+L\bigr)
$$
podemos elegir los estados de entrada y salida, de cardinales iguales, y un orden para colocar las columnas. Cada prefijo incluido el estado de entrada cumple incrementos cero o uno entre filas consecutivas. Las entradas tienen las multiplicidades prescritas. Todos los estados intermedios tienen el mismo cardinal. Fuera del intervalo se puede mantener un estado arbitrario fijo.

La prueba es a mano. El objetivo es que el coste pueda llegar a ser mucho mayor que el largo del intervalo en que se hacen los movimientos. Para la lista vacía no hace falta ningún instante.

## 2. Operaciones en intervalos disjuntos

Una parte de la construcción puede transportar una porción de las entradas de cada columna dentro de un intervalo. Otra parte puede hacer el resto en un intervalo disjunto. Si se respeta el mismo orden de columnas, podemos sumar ambas tablas en las mismas columnas. En efecto, una diferencia de estados de igual cardinal dentro de un intervalo solo produce entradas en las filas de ese intervalo. Por tanto las multiplicidades de las entradas positivas se suman. Los estados intermedios se unen y dan los incrementos correctos. Podemos incluir en cualquier posición una columna vacía en una de las tablas.

También podemos repartir las columnas en un número acotado de familias, usando intervalos disjuntos para ellas. Concatenamos los órdenes y durante cada familia dejamos fijos los estados de todas las demás.

### 2.1. Entradas binarias en cualquier orden

Supongamos que solo se piden unos. Usamos $M=\max(L,\lceil\sqrt D\rceil)$ y $q=\lceil D/M\rceil$. Para $D>0$ elegimos $q$ longitudes de desplazamiento $d_j$ iguales a $M$ salvo la última que completa $D$. Tomamos $q$ instantes consecutivos $b_j$ en orden creciente, dejando $M$ instantes antes del primero. El estado inicial es el de los $b_j$ y el final es el de los $a_j=b_j-d_j$. Estos últimos son distintos porque los $d_j$ no crecen. El largo usado es a lo sumo $2M$.

La diferencia de los valores de estado es la suma de indicadores de $[a_j,b_j)$. Si se llama $k_r$ a esa diferencia, entonces para todo entero positivo $t$,
$$
 \sum_r\min(t,k_r)\ge\sum_{j\le\min(q,t)}d_j .
$$
Basta contar los primeros $t$ intervalos. El lado derecho alcanza la suma de las $t$ mayores cargas pues cada una cuesta a lo sumo $M$ y la suma total es $D$. El lema de [COLUMNAS_RAYOS, §3](COLUMNAS_RAYOS.md) produce la tabla binaria con cualquier orden.

Todos los prefijos intermedios mantienen los instantes externos. En efecto fuera del intervalo las entradas son cero, pues $k_r=0$ allí. La diferencia de estados se anula ya en la fila del último instante del intervalo. Esto da también la igualdad de cardinal en cada prefijo.

## 3. Una forma simétrica de las multiplicidades

Consideremos primero columnas de altura común $h\ge2$. Sus cantidades $s_1,\ldots,s_{h-1}$ son simétricas,
$$
 s_j=s_{h-j}\ge2 .
$$
Aquí no exigimos orden decreciente entre ellas. Suponemos además que se pueden ordenar las columnas de modo que cada una de esas $h-1$ coordenadas sea no decreciente. La cantidad superior $u=s_h$ puede ser distinta por columna sin ninguna restricción de orden. Todas las cantidades están acotadas por $L$.

Tomamos $h$ instantes ocupados $b_1<\cdots<b_h$ con distancias $g_j=b_{j+1}-b_j$ simétricas y $1\le g_j<s_j$. Los sustituimos por otros $a_1<\cdots<a_h$ definidos por
$$
 a_h=b_1-u,\qquad a_{j+1}-a_j=s_j-g_j .
$$
Hay que tener disponibles los nuevos instantes. Lo garantizaremos para todos los movimientos de §3.1.

La diferencia de valores sube de uno en uno en los $a_j$ y baja de uno en uno en los $b_j$. Tiene $u$ entradas de valor $h$ entre $a_h$ y $b_1-1$. Para cada nivel $j<h$ usa $s_j-g_j$ entradas en la subida y $g_{h-j}=g_j$ en la bajada. Quedan las multiplicidades exactas. Las distancias resultantes son simétricas, positivas y menores que las de la cota $s_j$ para la columna siguiente.

### 3.1. Bloques de movimientos

Agrupamos las columnas en parejas consecutivas del orden anterior, dejando una última sola si hace falta. Formamos bloques de parejas, cortando cada bloque al alcanzar por primera vez el coste $m=\lceil\sqrt D\rceil$ o al agotarlas. La posible columna sola forma otro bloque. Para cada bloque empezamos con $h$ instantes consecutivos.

Hay a lo sumo $m+2$ bloques y su coste individual es a lo sumo $m+H(H+1)L$. Tras cada pareja de columnas $i,i+1$, la distancia en la posición $j$ se incrementa en $s_{i+1,j}-s_{i,j}$. Así la suma de los diámetros finales $d_\nu$ de los bloques es a lo sumo
$$
 (h-1)(m+2+2L).
$$
Contamos las distancias iniciales uno y usamos que las diferencias no negativas suman a lo sumo $L$ por coordenada. El bloque de una sola columna añade a lo sumo otro $L$ por coordenada.

Reordenamos los bloques por coste $D_\nu$ no creciente. Para los primeros instantes iniciales $c_\nu$ ponemos
$$
 c_{\nu+1}-c_\nu=d_\nu+d_{\nu+1}+h+1 .
$$
El promedio final de los $h$ instantes del bloque $\nu$ es $c_\nu+(h-1)/2-D_\nu/h$. Se sigue de que la suma de posiciones disminuye en el coste pagado en cada movimiento. Los promedios finales consecutivos están separados por lo menos en $d_\nu+d_{\nu+1}+h+1$. Todos los instantes finales de un bloque quedan por tanto estrictamente antes que los del siguiente. También las posiciones iniciales tienen esa separación en orden.

Procesamos un bloque por vez. Las posiciones ya finales de los anteriores quedan por debajo de todo su recorrido. Las posiciones iniciales de los posteriores quedan por encima. Esto justifica los movimientos sin colisiones. La suma de las separaciones iniciales es $O_H(m+L)$. Hacia abajo basta espacio adicional de $m+H(H+1)L$ porque ningún bloque mueve un instante más que su coste. Todo se puede trasladar al intervalo pedido.

## 4. El caso general bajo (1)

Separamos por las alturas de las columnas. La altura uno está en §2.1. La altura dos es simétrica por sí sola y se puede ordenar por $s_1$. Hacemos las demás como sigue.

- **Altura tres.** Hacemos la parte simétrica con multiplicidades $(s_2,s_2,s_3)$. Se puede ordenar por $s_2$. En un intervalo disjunto agregamos los $s_1-s_2$ unos de cada columna por §2.1, en ese orden.
- **Altura cuatro con $s_3=2$ o $3$.** Separamos esos dos valores. Para cada uno hacemos la parte simétrica $(s_3,s_2,s_3,s_4)$, ordenada por $s_2$. Agregamos los $s_1-s_3$ unos en el mismo orden por §2.1.
- **Altura cuatro con $s_3\ge4$.** Se usa la misma regla inductiva que sigue, con un resto de altura tres.
- **Alturas mayores.** Para altura común $h\ge4$ en este paso ponemos
$$
 t=\max(2,2(h-1)-6),\qquad q=2 .
$$
Tenemos $s_{h-1}\ge t+2$ por (1) cuando $h\ge5$ y por la separación anterior cuando $h=4$. El resto de altura $h-1$ tiene multiplicidades $s_j-q$ para $j<h$. Son no crecientes, todas de al menos $t$. Cumplen (1) para la nueva altura. La otra parte es simétrica con dos entradas de cada nivel inferior a $h$ y $s_h$ de nivel $h$.

Hacemos primero el resto por inducción. En **su mismo orden** hacemos la parte simétrica en otro intervalo. No se necesita que $s_h\le2$. En §3 el tramo de altura $h$ admite cualquier $u$ positivo y las demás cantidades son constantes dos, por lo que funciona cualquier orden. Si hubiéramos tomado $q=s_{h-1}-t$ podría haber sido necesario reordenar las columnas por $q$ y perder el orden del resto.

Toda la construcción divide el trabajo en un número de intervalos acotado solo en función de $H$. En cada uno tanto el coste como la multiplicidad máxima están acotados por los originales. Se puede elegir por tanto una constante $C_H$ como en el enunciado. Esto prueba el lema. $\square$

## 5. Obstrucción para los niveles de una sola copia

En un transporte con igual cardinal en todos los prefijos, la primera y la última fila de cada columna son nulas. Además las entradas de una columna cambian a lo sumo uno en valor absoluto, por diferencia de dos prefijos. Para aparecer el valor $h$ se debe visitar cada nivel inferior positivo al menos dos veces, una en la subida y otra en la bajada. Así (1) es necesaria para las alturas dos, tres y cuatro.

Para alturas mayores el lema sigue exigiendo más de dos copias del penúltimo nivel. La separación en una parte simétrica y otra de altura menor puede dejar una sola copia en un nivel intermedio si sus multiplicidades son tres. No se decide aquí si bastan siempre dos copias.

[Revisión independiente](REVISION_TRANSPORTE_ALTURAS.md).
