# Tramos sucesivos con dos centros auxiliares

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

Usamos la geometría de [Masa media por centro](MEDIA_POR_CENTRO.md), en adelante MC. En un matroide simple de rango tres con pesos enteros positivos separamos una base no vacía $Q$ y un conjunto de centros sin tres colineales. Un centro reparte $Q$ en grupos según sus rectas, incluidas las sueltas. Sea $K$ la mayor masa de esos grupos entre todos los centros. Pedimos la entrada de MC, §2, en el orden de centros que vamos a indicar. En particular sirve una base uniforme con grupos de uno o dos puntos en la primera lista.

Dividimos todos los pesos por $K$. Cada grupo de base mide a lo sumo uno. El orden de los centros comienza con dos auxiliares de pesos $J<H$, sigue con tramos no vacíos $T_1,\ldots,T_s$, $s\ge1$, de pesos no decrecientes y termina con un centro libre de peso arbitrario.

Para cada tramo $T_i$ de tamaño $M$ nos interesan $M$ filas, numeradas por $1\le m\le M$. La fila $m$ es la del centro **inmediatamente posterior** al $m$-ésimo centro de ese tramo. Si $m=M$, pertenece al primer centro del tramo siguiente o al centro libre. Llamamos $P$ al conjunto de centros de los tramos anteriores, sin los auxiliares. Sea $I_m$ la masa de los puntos de $Q$ que en esa fila se encuentran en un bloque con un centro de $P$. Los bloques se toman siempre en las contracciones reales. Así $I_m$ suma las masas de los grupos de base que tocan esos centros anteriores, sin contar el peso de los centros mismos.

**Teorema.** Sean $\sigma,L\ge0$. Basta para que el vector $h$ del dual de la expansión sea una O-sucesión pura que se cumpla lo siguiente.

- Cada tramo tiene diferencia entre su mayor y menor peso a lo sumo $\sigma$. El mínimo del primero vale al menos $H+1$. El mínimo de cada tramo posterior supera en al menos uno al máximo del precedente.
- En las $M$ filas de cada tramo se cumple $\max I_m-\min I_m\le L$.
- Poniendo $C=8\sigma+21+5L$, se tiene
$$
 \min(J,H-J)\ge C.                                                \tag{1}
$$

La diferencia de pesos entre centros de tramos distintos no tiene cota superior. El tamaño de cada tramo, la masa total de $Q$ y el máximo de los $I_m$ pueden ser arbitrariamente grandes. El parámetro $L$ solo mide variación dentro de un tramo. En particular $L=0$ sirve si en cada tramo esas masas son constantes.

Por ejemplo, tomemos $J=21,H=42$, tramos de peso constante a partir de $43$ con saltos de al menos uno y $L=0$. Se admiten todas las ternas de un centro compatibles con la entrada, todas las aristas con los auxiliares y las aristas entre centros de un tramo y entre ese tramo y el primer centro del siguiente, siempre respetando la geometría. En ese ejemplo, si no hay otras aristas, en las filas de cada tramo los centros de $P$ no reciben marcas. La primera fila de un tramo en el orden de inserción era la última del tramo anterior en nuestra numeración.

[Franjas sucesivas](FRANJAS_SUCESIVAS.md) permite otros puntos de partida y otras geometrías con una separación multiplicativa. En nuestro resultado la separación entre tramos es aditiva. [Centros recientes](CENTROS_RECIENTES.md) también usa la pérdida de zonas prohibidas para los centros livianos. Aquí no pedimos una cantidad de masa ordinaria por cada centro reciente. De MC usamos la idea de dos sectores desde los bordes y el control posterior de sumas parciales. En todo el argumento se trabaja con $Q$ fijo.

## 2. Forma de la palabra y principio de comparación

Una transición agrega un centro anterior a las letras de la nueva palabra. Denotamos su peso por $W$. Un bloque nuevo de masa $u$ e inicio $z$ impide exactamente los cortes antiguos de $(z,z+u-W)$ por el [lema de zonas](G2_CON_PESOS.md). Podemos leer desde cualquiera de los dos extremos si usamos ese mismo extremo para la comparación de ambas palabras.

En la fila $m$ de un tramo sean $b$ su mínimo peso y $W$ el del $m$-ésimo centro. Los ordinarios miden a lo sumo uno, y los bloques con los auxiliares o con $P$ a lo sumo $W$ por la separación. Los únicos bloques con posible zona son los de los $m$ centros del tramo, que llamaremos activos aun si no tienen zona. Toda zona tiene longitud a lo sumo uno. Los bloques activos miden entre $b$ y $b+\sigma+1$. Escribimos $J_m,H_m$ para las masas de los bloques de los auxiliares en la fila, de modo que $J\le J_m\le J+1$ y $H\le H_m\le H+1$.

Dejamos a la izquierda todos los bloques de $P$, en cualquier orden. Su masa es $w(P)+I_m$. A continuación van los dos bloques auxiliares, uno a cada lado de una lista $A_m$ formada por los activos y por todos los ordinarios restantes. Así la palabra es de una de las formas
$$
 P\ J_m\ A_m\ H_m,\qquad P\ H_m\ A_m\ J_m.
$$
En cada paso interno del tramo los auxiliares intercambian sus lugares. El lado izquierdo es siempre el mismo lado físico. En lo sucesivo el lado $H$ o el lado $J$ de una fila designa aquel desde el que se entra en $A_m$ por el auxiliar correspondiente.

Denotemos $\delta=H-J$. Al pasar de una fila a la siguiente del mismo tramo, la entrada en $A_m$ desde su lado $H$ está adelantada respecto de la entrada en $A_{m-1}$ desde ese mismo lado físico en una cantidad entre
$$
 \delta-L-1\quad\text{y}\quad\delta+L+1.                           \tag{2}
$$
Desde el nuevo lado $J$ se sustituye $\delta$ por $-\delta$. Esto cuenta también la diferencia de masas de $P$ cuando se mide desde la izquierda.

Sean $\mu_m$ el promedio de los pesos de los $m$ centros activos y $D_m$ la masa de base dentro de $A_m$, contando las adhesiones. Entonces
$$
 |A_m|=m\mu_m+D_m,\qquad
 D_m=w(Q)-I_m-(J_m-J)-(H_m-H).
$$
Aquí las barras de $A_m$ indican masa. En un tramo la variación de los $D_m$ es a lo sumo $R=L+2$. Además $0\le k(\mu_m-\mu_{m-1})\le\sigma$ si $m\ge2$, $0\le k\le m$, porque $W$ es el máximo peso de los activos.

## 3. Filas con abundancia de ordinarios

Fijamos en cada tramo
$$
 d=\sigma+2,\qquad m_0=\left\lfloor\frac{\min_m D_m}{d}\right\rfloor .
$$
Para $1\le m\le m_0$ repartimos los activos entre dos sectores leídos desde los extremos de $A_m$ hacia su interior. En $m=1$ el único activo puede ponerse en cualquiera de los dos sectores. Esta libertad se usará al comenzar el tramo. Luego se conservan los tamaños por lado físico añadiendo una posición en el lado que ahora es $J$. Por tanto el nuevo sector $H$ tiene tantas posiciones como el anterior $J$ y el nuevo $J$ tiene una más que el anterior $H$. No exigimos equilibrio de los tamaños ni conservar las identidades.

Desde el borde de $A_m$ correspondiente a cada sector, el activo de índice $j$, numerando desde cero, comienza en el intervalo
$$
 [j(\mu_m+d)-1,\ j(\mu_m+d)] .                                    \tag{3}
$$
El primero comienza exactamente en cero. Se rellenan los objetivos con bloques ordinarios, sin partirlos ni superar el objetivo. El incremento de objetivos supera a la masa activa intermedia en al menos $d-\sigma-1=1$. Si hay $a$ sectores no vacíos, con $a=1$ o $2$, la suma de sus últimos objetivos más las masas de sus últimos bloques activos es a lo sumo
$$
 (m-a)(\mu_m+d)+a(b+\sigma+1)
 \le m\mu_m+md\le |A_m|.
$$
Restando todos los bloques activos y usando que las necesidades de relleno de cada sector son crecientes, hay masa ordinaria suficiente. El déficit al redondear hacia abajo es a lo sumo uno por el tamaño máximo de un ordinario. Los sobrantes van entre los dos sectores o al otro extremo si solo hay uno.

Para $2\le m\le m_0$ comparamos los inicios de activos.

- Desde el nuevo lado $H$ un inicio de índice $j$ se compara con el antiguo de igual índice. El avance está entre $\delta-L-2$ y $\delta+L+2+\sigma$ por (2), (3) y el cambio de media. Es positivo y no supera $b-1$ por (1) y $b-\delta\ge J+1$.
- Desde el nuevo lado $J$ y con $j\ge1$ se compara con el índice viejo $j-1$. El avance está entre $b+d-\delta-L-2$ y $b+2\sigma+d-\delta+L+2$. También está entre cero y $b-1$. Esto resulta al escribir $j\mu_m-(j-1)\mu_{m-1}=\mu_m+(j-1)(\mu_m-\mu_{m-1})$.
- El activo inicial junto a $J$ llega después del bloque de $J_m$ y, si se lee desde la izquierda, de los bloques de $P$. Medido desde el comienzo del auxiliar antiguo $H_{m-1}$, su inicio está entre $J-L$ y $J+1+L$. Su zona cabe dentro de ese bloque, pues $J\ge L$ y $J+L+2\le H$.

En los dos primeros casos la zona completa está contenida en el intervalo del antiguo bloque activo, de masa al menos $b$. El uso simultáneo de las dos lecturas es válido por complementos.

## 4. Filas posteriores y enlace

Ponemos $x_m=|A_m|/m$. Para $m>m_0$ construiremos $A_m$ de modo que en cualquiera de los dos sentidos, en todo corte de masa $t$ con $k$ activos leídos, se tenga
$$
 |t-kx_m|\le E,\qquad E=3\sigma+5+R.                               \tag{4}
$$
También tendremos (4) en $m=m_0\ge1$ si esa fila existe.

En efecto, en $m>m_0$ se cumple $D_m<md+R$. Restamos $x_m$ a cada bloque activo y nada a los ordinarios, con suma total cero. Los valores quedan entre $-(x_m-b)$ y $\sigma+1$. Como en MC, §4, se pueden ordenar con sumas parciales en $[0,(x_m-b)+\sigma+1]$, pues se toma un valor positivo cuando el acumulado es menor que $x_m-b$ y uno negativo en otro caso, hasta agotar un signo. El intervalo tiene longitud a lo sumo
$$
 2\sigma+1+D_m/m\le 2\sigma+1+d+R\le E .
$$
Por suma total cero se puede rotar cíclicamente la lista y también invertirla, conservando la oscilación máxima de las sumas parciales. Se puede así poner un activo en el extremo de $A_m$ que elijamos y vale (4). Elegiremos el extremo junto a $J_m$, salvo en la primera fila si se precisa el otro extremo para la entrada.

Para el enlace $m=m_0\ge1$, escribimos $D_m=md+\tau$ con $0\le\tau<d+R$. Todo corte con $k$ activos en un sector de tamaño $l$, leído desde el borde de ese sector, satisface
$$
 t\ge k(\mu_m+d)-(d+\sigma+1)
$$
por el final del activo precedente cuando $k>0$, con cota inmediata si $k=0$. Para $k<l$ el siguiente inicio da además $t\le k(\mu_m+d)$. Se tiene $kx_m=k(\mu_m+d)+k\tau/m$, así que el error por debajo no supera $2d+\sigma+1+R=E$. Para los cortes del hueco tras los $l$ activos, incluida toda la masa sobrante entre los dos sectores, se usa también la cota inferior desde el otro extremo. En efecto los dos errores al tomar complementos son opuestos. Esto prueba (4) en ambos sentidos, incluso con un sector vacío.

En el paso a $m>m_0$, $m\ge2$, leemos desde el nuevo lado $H$. La fila anterior ya cumple (4). Vale
$$
 |k(x_m-x_{m-1})|\le \sigma+d+2R\qquad(0\le k\le m-1).
$$
En efecto $m(x_m-x_{m-1})=W+D_m-D_{m-1}-x_{m-1}$ y $x_{m-1}=\mu_{m-1}+D_{m-1}/(m-1)$. Incluso si $m-1=m_0$ se cumple $D_{m-1}<md+R$. Por tanto
$$
 |k(x_m-x_{m-1})|\le
 \frac{(m-1)(\sigma+R)+md+R}{m}
 \le \sigma+d+R .
$$
Sea un inicio de activo nuevo tras $k$ activos. Por (2) y (4), su avance respecto de todo corte antiguo de $A_{m-1}$ con $k$ activos está entre
$$
 \delta-(L+1+2E+\sigma+d+2R)=\delta-C,\qquad \delta+C .
$$
Para un corte antiguo de $k+1$ activos, el inicio nuevo queda antes en por lo menos $x_{m-1}-\delta-C\ge b-\delta-C\ge1$. Así la zona está libre de cortes internos de $A_{m-1}$.

Los cortes anteriores al tramo activo antiguo ya quedaron a la izquierda, pues la comparación con $k$ vale incluso para el origen de $A_{m-1}$ si $k=0$. Después de ese tramo se encuentra el antiguo auxiliar $H_{m-1}$. El extremo de cualquier zona nueva llega como máximo al final de ese auxiliar. Para verlo, a la masa total nueva se le resta $W$ y la masa posterior al bloque activo nuevo. Ésta incluye al menos $J_m$ y, si $P$ queda al final de la lectura, también la masa nueva de $P$. El resultado es a lo sumo la masa total antigua menos la masa del $P$ antiguo posterior a $H_{m-1}$, porque $J\ge L$. El comienzo del antiguo $H_{m-1}$ ya es un corte de $A_{m-1}$. Esto cubre también $k=m-1$, cuando no hay corte con $k+1$ activos.

## 5. Entrada y comienzo de cada tramo

Se empieza con la base y el auxiliar $J$ por la entrada de MC. La palabra del auxiliar $H$ tiene un único bloque de centro, el de $J$. Lo ponemos en el extremo correspondiente al grupo de base de la recta por los dos auxiliares en la fila anterior, si existe. Esa zona queda resuelta exactamente por el grupo. Los demás bloques pesan a lo sumo uno. En el extremo opuesto colocamos el grupo de la recta del auxiliar $H$ con el primer centro del primer tramo, si existe. Es un ordinario distinto por la ausencia de tres centros en una recta.

En la palabra del primer centro del primer tramo se tienen los bloques de ambos auxiliares. Solo el de $H$ puede tener zona no vacía. Se lo coloca en el extremo que se acaba de preparar, quedando su zona nuevamente resuelta por el grupo real. Para el resto de la prueba llamaremos derecha al lado de ese extremo. Estas tres filas iniciales no requieren ninguna ordenación posterior de los demás bloques.

Al comenzar la fila $m=1$ de cada tramo hay un único activo, el primer centro del tramo, que es ahora la nueva letra. El conjunto $P$ se pone a la izquierda. Elegimos el auxiliar que quedará en el extremo derecho de la manera siguiente.

- Si en la palabra anterior estaba a la derecha el auxiliar $H$, ahora ponemos $J$ a la derecha y el activo justo después de $J_1$ leyendo desde la derecha. Su inicio está entre $J$ y $J+1$, y su zona cabe en el antiguo $H$ pues $H-J\ge2$.
- Si en la palabra anterior estaba a la derecha $J$, ahora ponemos $H$ a la derecha y el activo justo después de $H_1$ desde la derecha. En este caso exigimos que en la palabra anterior hubiera un activo inmediatamente después de $J$ desde la derecha. El inicio nuevo es al menos $H$ y a lo sumo $H+1$. El antiguo bloque de $J$ mide a lo sumo $J+1$ y a continuación estaba ese activo de peso al menos $H+1$. Así la zona completa queda dentro del intervalo de este último bloque.

La exigencia de la segunda regla se consigue en cada fila terminal del tramo anterior que tiene a $J$ a la derecha. En $m=1$ si $J$ quedó a la derecha el activo se puso allí mismo. En $m\ge2$ con dos sectores, siempre hay un activo en el nuevo lado $J$ y comienza exactamente al inicio de ese sector. En las filas construidas por (4) se permitió la rotación para lograrlo. La transición inicial de un tramo no usa ni (2) ni una cota sobre el cambio de $I_m$ entre dos tramos distintos.

Quedan verificadas todas las ventanas sin separar ningún grupo de base ni apartarlo de su centro cuando comparten bloque. Las listas siguen siendo las de los rayos de las contracciones reales. La proyección inicial y el [Teorema 1 de la raíz](../../RESULTADO.md) dan la serie y la pureza buscadas. $\square$

[Revisión independiente](REVISION_DOS_AUXILIARES.md).
