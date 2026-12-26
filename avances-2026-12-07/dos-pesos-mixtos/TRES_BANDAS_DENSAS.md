# Tres bandas para muchos centros con casi todas las ternas

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $T$ una recta completa en un matroide simple de rango tres. Los centros en $T$ tienen pesos enteros positivos arbitrarios. Los $n$ exteriores tienen un peso común entero positivo $w$. Cada recta distinta de $T$ tiene a lo sumo tres exteriores. El perfil de un centro es $(t,s)$, con $t$ rayos de tres exteriores y $s-t$ de dos.

**Teorema.** Existen $\delta>0$ y $n_0$ absolutos con la siguiente propiedad. Sea $n\ge n_0$. Si cada centro con $t>0$ y $s\ge2$ cumple
$$
 t\ge (1/3-\delta)n ,
$$
el vector $h$ del dual de la expansión es una O-sucesión pura.

No se limita la cantidad de centros. Se permiten todos los perfiles binarios y los de perfil $(1,1)$. No se pide una proporción positiva de pares libres. El resultado se prueba a mano. No obtenemos valores de las constantes.

El punto nuevo es una tabla con dos filas intermedias fijas. En la primera de las tres bandas todos los centros usan cero y uno. En la última usan uno y dos. En la del medio se alternan los dos tipos. La alternancia permite cambiar la distribución entre los dos tipos sin perder el control de los prefijos.

## 2. Un lema para bordes fijos

En las filas $r=0,\ldots,n-1$ hay $p$ columnas. Pedimos sumas de fila $k_r$. Hay un entero fijo $A_r$ a la izquierda. Escribimos
$$
 P_r(c)=A_r+\sum_{i=1}^c x_{ri}\qquad(0\le c\le p).
$$
Queremos que todos los $P_r(c)$ aumenten en cero o uno por paso. Fijamos dos filas completas $h<H$ con entradas enteras. En cada uno de los tres intervalos abiertos de filas restantes, cada columna $i$ admite dos enteros consecutivos $d_i,d_i+1$, que pueden depender del intervalo. Fijamos su suma entera en ese intervalo.

**Lema.** Basta una solución fraccional de las sumas y las cotas por entrada en que se cumpla, para $j=h,H$ y todos los prefijos,
$$
 \min(0,r-j)\le P_r(c)-P_j(c)\le\max(0,r-j).
 \tag{1}
$$
Suponemos que $A_r$ y $A_r+k_r$ aumentan en cero o uno por paso.

*Prueba.* Restamos las bases $d_i$. En cada intervalo distribuimos las demandas de las columnas entre las filas. De cada columna mandamos a la posición correspondiente de cada fila entre cero y uno. En cada fila encadenamos sus posiciones de izquierda a derecha. El flujo que sale de la posición $c$ es la suma de ese prefijo sin las bases. Le ponemos las cotas enteras de (1), descontando $A_r$ y las bases. En el último arco fijamos la demanda de la fila. Hay flujo fraccional, luego hay flujo entero.

Entre las soluciones enteras de esos datos minimizamos $\sum_{r,c}P_r(c)^2$. En empate maximizamos $\sum_{r,c}rP_r(c)$. Tomemos dos filas consecutivas en un mismo intervalo. En las columnas donde difieren las entradas binarias, alternamos los unos. Si el incremento de $A$ es cero empezamos por la fila de índice mayor. Si es uno empezamos por la menor. Para cada prefijo, los dos $P$ resultan el piso y el techo de su media, en ese orden de filas de índice creciente. El prefijo final conserva ambas sumas por la hipótesis sobre $A+k$.

Las cotas inferiores de (1) para $P$ aumentan en cero o uno entre las dos filas. Lo mismo vale para las superiores. Por tanto el piso y el techo las respetan. Por ejemplo, entre inferiores $l,l+1$ la suma previa era al menos $2l+1$. La operación conserva las demandas de cada columna. Si algún incremento no era cero o uno, mejora estrictamente el primer objetivo o el segundo. En las transiciones con una fila fija basta (1). Esto prueba el lema. $\square$

## 3. Reducción y unidades libres

Si fallara el teorema habría una sucesión de fallos con $n\to\infty$ y todos los perfiles del enunciado con $t=n/3+o(n)$ uniformemente. También $s=n/3+o(n)$, pues $t\le s$ y $2s+t\le n$. Los llamamos centros grandes. Si son $p_0$, podemos suponer $n/4-O(1)\le p_0\le n/2+o(n)$. Para el límite inferior basta [RESERVAS_CENTROS](RESERVAS_CENTROS.md). Para el superior, cada uno usa $2t+s=n+o(n)$ pares exteriores.

Fijamos tres constantes enteras
$$
 b=10^5,\qquad C=10^7,\qquad K=10C .
$$
Primero descontamos los centros grandes de la cuenta de pares. Escribimos
$$
 F_0=\binom n2-\sum_{\text{grandes}}(2t_i+s_i).
$$
Hacemos una de dos reducciones.

- **Caso libre.** Si $F_0\ge Cn$, quitamos todos los centros binarios en una cadena y todos los de perfil $(1,1)$ en otra. Tomamos $L=0$.
- **Caso ajustado.** Si $F_0<Cn$, quitamos los de perfil $(1,1)$ junto con $100K$ centros grandes de un mismo valor de $t$. Forman una cadena. Hay suficientes porque los valores de $t$ ocupan $o(n)$ enteros y hay al menos $n/4-O(1)$ centros grandes. Conservamos los centros binarios. Tomamos $L=K$.

En ambos casos quedan $p$ centros grandes, con $n/4-O(1)\le p\le n/2+o(n)$. Usamos
$$
 E=\sum_{i=1}^p(2t_i+s_i),\qquad F=\binom n2-E.
$$
En el caso ajustado $F\ge90Kn$ desde cierto índice. En particular, en ambos casos
$$
 F\ge (L+4b+2000)n .
 \tag{2}
$$
Los rayos de los centros quitados pasan a ser rectas enteramente exteriores. Sean $V$ sus ternas y las ternas que ya evitaban $T$, contadas juntas. Se cumple $3V\le F$. Cada una pide un dos y un uno. El resto de los pares libres pide solo unos. En el caso ajustado el coste de las columnas binarias conservadas también está incluido en $F$.

## 4. La suma de fila de los grandes

Fijamos
$$
 h=\lfloor3n/8\rfloor,\qquad H=n-h .
$$
Vamos a elegir enteros $k_r$ de cero a $2p$, con $k_0=0$, incrementos cero o uno y suma $E$. Además
$$
 k_r=2pr/n+o(n)
 \tag{3}
$$
uniformemente. Queremos que $k$ sea constante en cada uno de los intervalos
$$
 [0,L+4],\qquad [h-b,h+b],\qquad[H-b,H+b].
 \tag{4}
$$

Para verlo, sea $f_0=0$ y hagamos subir $f$ en uno por fila salvo dentro de los tres intervalos, donde queda constante. Así $S=\sum_r f_r\ge\binom n2-(L+4+4b)n$. Por (2), para $c=E/S$ tenemos $c\ge1/3$ y $1-c\ge2000/n$ desde cierto índice. Empezamos con
$$
 k_r=\min(2p,\lfloor c f_r\rfloor).
$$
Como $E\le pn$, $c f_r\le 2pr/n+O(1)$ con constante absoluta, aunque grande. Por tanto el recorte a $2p$ solo afecta a $O(1)$ filas y resta $O(1)$ en total. El defecto respecto de $E$ es menor que $2n$ desde cierto índice. Tenemos (3) pues $E=pn+o(n^2)$.

En el intervalo $[\alpha,\beta]$ de extremos $\lfloor n/10\rfloor,\lfloor n/4\rfloor$, podemos aumentar hasta
$$
 k'_r=\min(k_\alpha+r-\alpha,\ k_\beta,\ k_r+100).
$$
El recorte previo no interviene aquí. Los tres límites suben en cero o uno y conservamos ambos extremos. En $n/6\le r\le n/5$ vale $k'_r=k_r+100$ por las cotas sobre $c,1-c$. Esto permite ganar más de $2n$. Podemos aumentar unidad por unidad. En efecto, desde la primera posición donde faltan unidades hay igualdad con la posición anterior en la secuencia actual. Si no se puede subir porque hay igualdad con la siguiente, avanzamos hasta el último lugar de esa meseta. Allí sigue faltando por monotonía del objetivo y existe un salto posterior inmediato porque el extremo final ya coincide. Podemos subir en ese lugar. Paramos al completar $E$. Esto conserva (3) y (4).

Definimos
$$
 q_r=\min(L,(r-2)^+),\qquad R_r=r-k_r-q_r.
$$
El bloque de demanda $q$ se usará para los centros binarios conservados. Por (4) las sucesiones $R,q$ tienen incrementos cero o uno. A izquierda y derecha del bloque de centros grandes dejamos respectivamente
$$
 A_r=\lceil R_r/2\rceil,\quad B_r=\lfloor R_r/2\rfloor
$$
unidades, salvo en el caso ajustado. En ese caso ponemos las dos primeras unidades de $R$ a la izquierda y dividimos las restantes por techo y piso, respectivamente. Siempre $A_r+B_r=R_r$ y $A,A+k$ aumentan en cero o uno.

## 5. Las dos filas fijas y los márgenes

Repartimos los $p$ centros grandes en dos clases $X,Y$ de tamaños $x,y$ que difieren en a lo sumo uno. En la fila $h$ todos los de $Y$ valen uno. Los de $X$ son binarios con $k_h-y$ unos. En la fila $H$ todos los de $X$ valen uno. Los de $Y$ valen uno o dos con $k_H-p$ doses. Son cantidades admisibles por (3). Las asignaciones dentro de cada clase son libres. En una primera tabla auxiliar repetimos estas dos filas en los intervalos completos de radio $b$ de (4).

Llamamos $J_1,J_2,J_3$ a las filas restantes antes, entre y después de esos dos intervalos, respectivamente. En particular $0\in J_1$. En cada $J_j$ asignaremos entre cero y uno a cada columna después de restar las bases de esta tabla.

| Intervalo | Base en $X$ | Base en $Y$ |
|---|---:|---:|
| $J_1$ | 0 | 0 |
| $J_2$ | 0 | 1 |
| $J_3$ | 1 | 1 |

Sean $m_j=|J_j|$, $d=2b+1$ y $z_i=n-s_i-t_i$. Denotamos por $D_{ji}$ la suma residual entera requerida de la columna $i$ en $J_j$. La suma residual de una fila es $u_r=k_r$ en $J_1$, $k_r-y$ en $J_2$ y $k_r-p$ en $J_3$. Está en $[0,p]$ por (3) y las cotas sobre $k$.

- Para $i\in Y$, ponemos $D_{1i}=m_1-z_i$. Todos sus ceros estarán allí. Distribuimos el resto de $\sum_{r\in J_1}u_r$ entre los $D_{1i}$ de $X$ a partes iguales salvo redondeo.
- Para $i\in X$, ponemos $D_{3i}=t_i$. Todos sus doses estarán allí. Distribuimos el resto de $\sum_{r\in J_3}u_r$ entre los $D_{3i}$ de $Y$ a partes iguales salvo redondeo.
- En $J_2$ fijamos las demandas restantes. Para $i\in X$ pedimos
$$
 D_{2i}=m_1+m_2-z_i+d(1-x_{hi})-D_{1i}.
$$
Para $i\in Y$ pedimos
$$
 D_{2i}=t_i-d(x_{Hi}-1)-D_{3i}.
$$

Se cuentan así exactamente los ceros y los doses de cada centro. Los unos quedan determinados. La suma de las demandas de $J_2$ es $\sum_{r\in J_2}u_r$ por el coste total. En cada clase las demandas divididas por $n$ difieren en $o(1)$ uniformemente. Sus límites son los siguientes.

| Intervalo | $D_{ji}/n$ en $X$ | $D_{ji}/n$ en $Y$ |
|---|---:|---:|
| $J_1$ | $23/96$ | $1/24$ |
| $J_2$ | $5/96$ | $19/96$ |
| $J_3$ | $1/3$ | $13/96$ |

En efecto, los largos relativos son $3/8,1/4,3/8$. Las sumas de las dos medias normalizadas de cada fila de la tabla son las integrales de $4v,4v-1,4v-2$ en esos intervalos consecutivos de $[0,1]$, por (3) y $x/p,y/p\to1/2$. Las entradas de $Y$ en $J_1$ y $X$ en $J_3$ resultan directamente de $z_i/n,t_i/n\to1/3$. Las fórmulas del medio dan la segunda fila. Todos los límites están en el interior de los intervalos permitidos.

## 6. Distribución fraccional

En cada $J_j$ empezamos dando en una misma fila $r$ valores residuales comunes a cada clase. Hay una elección equilibrada que da $u_r/p$ a ambas. En $J_1,J_3$ hay otra elección que maximiza la parte de $X$, dando $\min(1,u_r/x)$ a cada uno de $X$ y distribuyendo el resto en $Y$. En $J_2$ minimizamos la parte de $X$, dando $(u_r-y)^+/x$ a cada uno de $X$.

Las sumas para una columna de $X$, divididas por $n$, tienen estos límites.

| Intervalo | Equilibrada | Requerida en promedio | Extrema |
|---|---:|---:|---:|
| $J_1$ | $9/64$ | $23/96$ | $1/4$ |
| $J_2$ | $1/8$ | $5/96$ | $1/32$ |
| $J_3$ | $15/64$ | $1/3$ | $11/32$ |

Por ejemplo, en $J_2$ se integran $2v-1/2$ y $(4v-2)^+$ entre $3/8$ y $5/8$. En $J_3$ se integran $2v-1$ y $\min(1,4v-2)$ entre $5/8$ y uno. Las desigualdades son estrictas. En cada banda una combinación convexa de las dos elecciones da exactamente la media $\bar D_{jX}$ de las demandas de $X$ y, por las sumas de fila, también $\bar D_{jY}$. El coeficiente de la elección equilibrada se mantiene separado de cero.

En cada $J_j$ tomamos un intervalo central de $\lfloor n/16\rfloor$ filas. Allí los valores de ambas clases se mantienen separados de cero y de uno por la contribución equilibrada. En esas filas sumamos a la entrada de cada columna $i$ de clase $Z$ la cantidad
$$
 (D_{ji}-\bar D_{jZ})/\lfloor n/16\rfloor .
$$
Es $o(1)$ uniformemente. No cambia la suma de fila. Así se cumplen todas las sumas y cotas. Solo falta ordenar las columnas y verificar (1).

## 7. Ordenar vectores de suma cero

Usaremos esta forma del lema de Steinitz. Si unos vectores de dimensión $a$ suman cero y sus coordenadas tienen valor absoluto a lo sumo uno, hay un orden cuyas sumas parciales tienen coordenadas de valor absoluto a lo sumo $2a+1$. Damos una prueba.

Sea $V$ la matriz de los vectores. Partimos de $z=0$ en el poliedro $Vz=0$, $0\le z_i\le1$. Mantenemos linealmente independientes las columnas de las posiciones fraccionarias. Esto caracteriza a los vértices, ya que una dependencia permitiría mover el punto en ambos sentidos y cualquier segmento que lo tenga en el interior conserva todos los ceros y unos.

Si todavía no llegamos al vector de unos, congelamos los unos actuales. Llamamos $I$ a las posiciones en cero y $J$ a las fraccionarias. Hay algún cero, pues en caso contrario la dirección hacia el vector de unos sería una dependencia en $J$. Elegimos una dirección $v$ con $Vv=0$, nula en las posiciones congeladas, no negativa en $I$ y con suma sobre $I$ igual a uno. Maximizamos $\sum_i v_i$. El máximo es positivo por la dirección normalizada hacia los unos. Existe por compacidad, pues los valores sobre $I$ son acotados y los de $J$ quedan determinados por columnas independientes.

Entre los máximos elegimos uno con el menor número de positivos en $I$. En el conjunto $J$ unido a esos positivos hay una sola dimensión de dependencias. En efecto, si hubiera dos podríamos combinar para obtener una dependencia no nula de suma cero en $I$. No se anula en todo $I$ por independencia en $J$. Ambos sentidos son factibles en un paso pequeño. Por maximalidad la suma total no cambia y podemos avanzar hasta perder un positivo de $I$. Es una contradicción.

Por tanto intervienen a lo sumo $a+1$ posiciones. Avanzamos en $v$ hasta la primera frontera de la caja. Al menos una de las posiciones con dirección no nula deja de ser fraccionaria o llega de cero a uno. Las nuevas columnas fraccionarias son independientes por unicidad de la dependencia. Hemos llegado a otro vértice con mayor suma total. Como hay finitos vértices, terminamos en los unos.

Ordenamos por el momento de llegar a uno con empates arbitrarios. Al finalizar cada paso, la suma de las columnas ya elegidas es la opuesta a una combinación de a lo sumo $a$ columnas fraccionarias con coeficientes entre cero y uno. Dentro de un paso se añaden a lo sumo $a+1$ columnas. Esto prueba la cota.

## 8. Prefijos y paso entero

Emparejamos un centro de $X$ con uno de $Y$ hasta que sobre a lo sumo uno. A cada pareja le asignamos un vector de ocho coordenadas en $[0,1]$. Son el valor de $X$ en $h$, el de $Y$ en $H$ menos uno y los seis valores $D_{ji}/n$ de ambos centros. Restamos la media sobre las parejas y ordenamos por §7. Escribimos cada pareja como $X,Y$ y dejamos al final el posible sobrante.

En toda fila de la solución fraccional, incluida cada fila de los intervalos repetidos, se cumple
$$
 \left|\sum_{i=1}^c x_{ri}-ck_r/p\right|\le 1000 .
 \tag{5}
$$
En efecto, sobre parejas completas se comparan primero las sumas con el mismo número de parejas promedio. Las filas repetidas cuestan a lo sumo 17 de error. En las filas de la corrección fraccional de §6 solo intervienen dos coordenadas del vector, con factor $n/\lfloor n/16\rfloor\le20$ cada una. El error es a lo sumo $2\cdot17\cdot20$. En las demás filas la suma por pareja es constante. Una pareja a medio escribir y el posible sobrante cuestan menos de diez más, incluyendo la diferencia entre la media de las parejas y la media global por columna.

Comparamos una fila $r$ con $j=h,H$. Si distan a lo sumo $b$, sus entradas son iguales y basta la monotonía de $A$. Si distan más, recorremos desde la de menor índice a la de mayor. Denotamos por $\Delta$ cualquier diferencia final menos inicial. En el recorrido hay al menos $b$ pasos seguidos de incremento de $R$ en uno por (4), cerca de $j$. Se tiene $\Delta A,\Delta B\ge b/2-3$. Por (5) el incremento de cada prefijo completo con $A$ es al menos $\Delta A-2000$. La distancia en filas menos ese incremento es al menos $\Delta B-2000$, pues $k,q$ son no decrecientes. Resulta (1).

Aplicamos el lema de §2, fijando **solo** las filas $h,H$. Para las filas restantes de sus intervalos de radio $b$ usamos las bases de la banda abierta en que caen. Las entradas repetidas son admisibles en cualquiera de las bandas contiguas. Como demandas de columna de una banda abierta usamos sus sumas auxiliares, enteras por §5 y por las filas repetidas. Resulta una solución entera con todos los incrementos de prefijo en cero o uno. Cada columna mantiene sus multiplicidades, pues en cada banda abierta solo admite dos valores consecutivos y se conserva su suma. Ya no hace falta que se repitan las filas junto a los bordes.

## 9. Completar la tabla y reinsertar

Las $A_r$ unidades iniciales y las $B_r$ siguientes al bloque de grandes pueden ponerse de una en una con la primera en cada tramo activada cuando se alcanza uno, la segunda cuando se alcanza dos, y así sucesivamente. En el tramo inicial todos los prefijos suben en cero o uno. En el de $B$ se interpola entre $A+k$ y $r-q$ con la misma propiedad porque $B$ es no decreciente.

En el caso ajustado falta a la derecha un bloque binario con demandas $q_r$. Las columnas binarias conservadas cuestan en total menos de $Cn$ y tienen carga a lo sumo $n/2$ cada una. Añadimos columnas libres de un único uno hasta sumar $\sum q_r$. Hay sitio porque $q_r=K$ a partir de $K+2$. Para $j\le K$, las $j$ mayores cargas suman a lo sumo $jn/2$, mientras $\sum_r\min(j,q_r)\ge j(n-K-2)$. Para $j>K$ basta la suma total. Por [COLUMNAS_RAYOS, §3](COLUMNAS_RAYOS.md), el bloque se puede intercalar entre el estado de sumas $r-q_r$ y el de sumas $r$ respetando los prefijos. Las columnas libres añadidas se pagan con las unidades sueltas. En efecto, $\sum q_r\le Ln$ y $F-2V\ge F/3>Ln$.

Para pagar los $V$ doses fusionamos parejas disjuntas dentro de los tramos de $A$ y $B$. Caben al menos
$$
 \sum_r(\lfloor A_r/2\rfloor+\lfloor B_r/2\rfloor)
 \ge (F-Ln-2n)/2\ge F/3\ge V .
$$
Aquí usamos $F\ge3(L+2)n$. En el caso ajustado sale de $F\ge90Kn$ y $L=K$. En el libre basta $F\ge Cn$ con $L=0$.

Los cortes de la tabla previa daban como testigo el mismo corte o uno situado $w$ más adelante. Si la fusión borra un testigo, uno de los dos extremos de la pareja es el otro testigo posible. Esto permite fusionar independientemente por fila como en [CUATRO_TIEMPOS, §4](CUATRO_TIEMPOS.md). La tabla previa cumple (P). Después de las fusiones basta la ventana. La serie y la pureza son las de [COLUMNAS_RAYOS, §2](COLUMNAS_RAYOS.md).

Verificamos los bordes para [PARED_LATERAL](PARED_LATERAL.md).

- En el caso libre hay al menos una unidad inicial en toda fila positiva. Sirve para la cadena binaria. Si se retiraron centros $(1,1)$ hacemos una de las fusiones en las dos últimas unidades de $B$ en la fila $n-1$. Existen por (4), y $V\ge1$. Emparejando desde la derecha no perdemos capacidad. La última parte permite reinsertar esa segunda cadena como en [VIAJE_HUECOS, §3](VIAJE_HUECOS.md).
- En el caso ajustado hay una unidad inicial en la fila uno y al menos dos desde la fila dos por (4) y la elección de $A$. Para el mayor perfil $(t_*,s_*)$ de la cadena quitada colocamos primero sus $t_*$ ternas, luego sus pares y al final los grupos unitarios. Cada inicio de terna tras $c$ posiciones exige una primera parte de tamaño al menos $2w$ en la fila $n-1-c\ge2$. Fusionamos las dos primeras unidades en esas $t_*$ filas. Hay $V\ge t_*$ y no se pierde capacidad si se empareja desde la izquierda. Los inicios de pares requieren solo $w$ en filas positivas. Refinamos hacia atrás para el resto de la cadena.

Las reinserciones contradicen la sucesión de fallos. Esto prueba el teorema. $\square$

**Obstrucción del intento anterior.** Si $p$ centros con $t=s=n/3$ siguen alturas no decrecientes, en la fila $n/3$ ya piden $p$ unidades. Con $p>n/3$ no caben. Las reservas previas tampoco arreglan esa cuenta. Aquí una parte de los centros sigue admitiendo ceros cuando otra parte ya admite doses. La prueba usa estrictamente las desigualdades entre las tres columnas de la tabla de §6. No da el caso de perfiles dispersos arbitrarios.

[Revisión independiente](REVISION_TRES_BANDAS_DENSAS.md).
