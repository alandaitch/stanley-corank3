# Cuaternas libres en la pila exterior

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $T$ una recta completa de pesos enteros positivos arbitrarios en un matroide simple de rango tres. Los $n$ exteriores tienen un peso común entero positivo $w$. Cada recta distinta de $T$ que la toca tiene a lo sumo tres exteriores. Las rectas enteramente exteriores pueden tener **hasta cuatro** puntos.

**Teorema.** Para todo $n$ suficientemente grande el vector $h$ del dual de la expansión es una O-sucesión pura. El umbral es absoluto. No lo calculamos.

Usamos [RECTA_TRES_ASINTOTICO](RECTA_TRES_ASINTOTICO.md), abreviada RT, y [MEZCLA_HUECOS_BANDAS](MEZCLA_HUECOS_BANDAS.md), abreviada MH. En los dos textos se usan tablas de [COLUMNAS_RAYOS](COLUMNAS_RAYOS.md), abreviada CR. Explicamos qué se conserva de cada construcción. La prueba es a mano.

Mantenemos de RT los perfiles $(t,s)$ de centros, donde $t$ cuenta las ternas y $s$ las ternas y pares como grupos. Sus columnas reciben $t$ doses y $s$ unos, además del peso propio. Llamamos activos a los de $t\ge1,s\ge2$. Los incrementos están en unidades de $w$. Hay $Z$ cuaternas libres. Cada una pide una parte de cada tamaño $1,2,3$ sin peso propio. No hace falta mantener juntas las partes de una misma cuaterna por CR, §2. Sea
$$
 F_0=\binom n2-\sum_{\text{activos}}(s+2t)-6Z.
$$
Cuenta el coste restante de centros binarios, centros de perfil $(1,1)$ y rectas libres de dos y tres puntos. Con menos de dos activos basta [RECTA_PERFILES](RECTA_PERFILES.md), que admite cualquier tamaño de recta libre. En efecto los binarios forman una cadena y los de perfil $(1,1)$ junto al posible activo forman otra.

## 2. Una franja que puede llevar treses

Tomamos longitudes distintas $a<b<c$ en $[1,n-1]$. La franja tiene ancho cero en las primeras $n-c$ filas del orden creciente $r=0,\ldots,n-1$. Luego usa $c-b$ filas de ancho uno, $b-a$ de ancho dos y $a$ de ancho tres. Ponemos primero la parte única correspondiente a cada ancho. Podemos además **refinar** la parte de tamaño tres, después de una o más filas con ella, a las partes $(2,1)$ y luego a $(1,1,1)$. Puede faltar cualquiera de las etapas refinadas. Así tenemos los tres saltos de esas longitudes.

Se puede usar cualquier estado de entrada sin saltos en esos tres instantes. A un paso en que aumenta el ancho, el prefijo de entrada no cambia. Los cortes externos quedan fijos o avanzan una unidad y no había cortes interiores. Cuando no aumenta el ancho, cada corte viejo de la franja se conserva respecto del inicio de ella y el prefijo de entrada aumenta cero o uno. Esto da la ventana en la franja, aunque los cortes interiores no se lleven como columnas de (P). El estado de salida mantiene (P). La misma prueba vale leyendo desde la derecha, porque reflejar cambia el adelanto $d$ en $w-d$.

### 2.1. Coste de franjas consecutivas

Para longitudes $a,a+1,a+2$ se paga $3(a+1)$. Usemos $p$ de estas franjas disjuntas, con
$$
 \sum a=Z+\delta,\qquad \delta\ge0,\qquad p\le Z .
$$
Cuando $Z=0$ usamos $p=\delta=0$. Podemos poner $Z$ treses y al menos uno en cada franja. Al principio de cada una se usa un uno y un dos. En las $\delta$ filas de ancho tres que quedan se pueden poner entre cero y $\delta$ parejas $(2,1)$ y completar con ternas de unos. Basta poner las parejas antes que las ternas de unos en cada franja.

Supongamos disponibles $U$ unos y $V$ doses libres, **incluidos** los de las cuaternas, con $U\ge V$. Podemos reservar $q$ doses para otros usos si
$$
 V\ge p+q,\qquad F'=U+2V-3(p+\delta)\ge3q .
$$
En las franjas gastamos $M=\min(V-q,p+\delta)$ doses y $3(p+\delta)-2M$ unos. Si $M=p+\delta$, gastamos la misma cantidad de cada tipo. Si $M=V-q$ quedan $q$ doses y $F'-2q\ge q$ unos. En ambos casos hay entradas suficientes y quedan al menos tantos unos como doses. El coste total de las franjas es
$$
 C=3(Z+p+\delta).
$$

### 2.2. Fondo pequeño en un extremo

Si $U+2V+3Z=o(n^2)$ y $U\ge V\ge Z$, se puede gastar exactamente ese fondo en un extremo. Usamos $o(n)$ saltos de instantes posteriores a $n/5$. Solo una cantidad acotada de ellos puede tener longitud $o(n)$. Cuando $V\ge1$ podemos pedir parte exterior de al menos dos en la fila $n-1$.

Si $Z=0$ sirve RT, §4.1. Si el coste es a lo sumo $n/10$ y $Z>0$ usamos una franja sin refinar con longitudes $Z,Z+V,Z+V+U$. Supongamos coste mayor y $Z>0$.

- Si $Z<n/200$, usamos una franja sin refinar de longitudes $Z,Z+1,Z+2$.
- Si $Z\ge n/200$, tomamos $p=\lceil1000Z/n\rceil=o(n)$ franjas con $\sum a=Z$. Elegimos las $a$ a distancia $O(p)$ de la media y con separación al menos tres. Basta usar una progresión de paso tres de suma máxima que no supere $Z$ y sumar uno a los últimos términos necesarios. La media está entre $n/1200$ y $n/1000$. Así todas las longitudes están entre $n/2000$ y $n/500$ desde cierto índice.

Quedan $U-p$ unos y $V-p$ doses con $p=1$ en el primer caso. El coste restante es al menos $0.08n$ en el primero y al menos $0.014n$ en el segundo, pues allí es al menos $3Z-3p$. Lo ponemos más afuera con RT, §4.1. Sus longitudes superan todas las de las franjas. En efecto para coste hasta $2n/3$ la menor es al menos la mitad del coste menos uno. Por encima se usa media al menos $n/6$ con desvío $o(n)$. Si queda un dos, se fusiona al extremo en la fila $n-1$. Si no queda ninguno ponemos **las franjas más afuera** para obtener parte exterior tres. La disjunción de los saltos permite ambos órdenes por §2 y por la regla de unidades libres de RT, §3. Se justifican todas las afirmaciones.

## 3. Cuando se dispone de una fracción positiva de coste pequeño o libre

Supongamos una sucesión de fallos con $n\to\infty$. Pasamos a subsucesiones. Primero suponemos que, con $c>0$ fijo y $u_n=o(n)$,
$$
 F_0+6Z+\sum_{\text{activos con }s\le u_n}(s+2t)\ge c n^2 .
 \tag{1}
$$
Modificamos MH, §§4 a 8. Como allí, si hay una proporción positiva de coste en activos de $s\ge\zeta n$ para algún $\zeta>0$, ya tenemos columnas grandes. También podemos obtenerlas si $F_0+6Z$ es de orden $n^2$.

En estas situaciones retiramos los centros binarios en una cadena y los de perfil $(1,1)$ en otra. Tenemos inicialmente $U\ge V\ge Z$ y $U+2V+3Z=F_0+6Z$. Si hace falta crear grandes, formamos las columnas adicionales de base cero de MH, §4, usando $U,V$ en lugar del fondo de esa nota. Como $U+2V\ge(F_0+6Z)/2$, se consigue coste de orden $n^2$ en esas columnas. Se usa a lo sumo una cuarta parte de las parejas de partes $(2,1)$ o una cuarta parte de los unos sobrantes. Queda al menos $3/4$ de los doses y se mantiene la desigualdad entre unos y doses. Si $Z=o(n^2)$ y se usaron doses, se usaron solo cuando había una cantidad de orden $n^2$.

Llamamos $E_G,E_P$ a los costes grandes y pequeños para el corte fijo $\eta n$ de MH. Escribimos todavía $U,V$ para lo que queda libre. Tomamos $\eta$ menor que $\zeta$ si corresponde, menor que $1/5$ y con $C_0\eta<\sqrt c/10$, donde $C_0$ es la constante de MH, §2. Al reducir $c$ si hace falta tenemos
$$
 \frac{2(E_P+U+2V+3Z)}{n^2}\longrightarrow\beta^2,\qquad
 1>\beta\ge\sqrt c>0,\qquad
 E_P+U+2V\ \ge\ (c/4)n^2
$$
desde cierto índice para la última cota. En efecto los pequeños de (1) permanecen y el fondo restante sin los treses retiene al menos tres octavos del coste libre inicial.

Elegimos $D$ de MH, §§5 y 6, incluido su aumento en función de $\beta$. Pedimos
$$
 U+2V\ge (D+10^8)n .
$$
Si no alcanza, los activos pequeños de (1) cuestan una fracción positiva de $n^2$. Retiramos una cadena de un mismo $t$ como en MH, §5. Se puede pedir el nuevo fondo porque hay $o(n)$ valores de $t$. Esta cadena prolonga la de $(1,1)$. Los rayos retirados pasan al fondo sumando tantos o más unos que doses. Se mantiene $E_P+U+2V$. Si $t_*$ es la cantidad de ternas del mayor perfil de esa cadena, o cero sin cadena, se tiene $t_*=o(n)$. Después de estas operaciones se cumple
$$
 V\ge p+t_*
$$
para cualquier $p\le Z$ con $p=O(n)$ que necesitemos. Si se habían destinado doses a las grandes, quedaron de orden $n^2$. En otro caso las cuaternas aportan $Z$ y la cadena aporta al menos $t_*$.

### 3.1. Un triángulo más corto

Tomamos el mayor $K$ tal que
$$
 \binom{K+1}2\le E_P+U+2V+3Z-Dn,\qquad
 R=E_P+U+2V+3Z-\binom{K+1}2 .
$$
Así $K/n\to\beta$ y $Dn\le R<(D+1)n$. Desde $K$ hacia abajo agrupamos longitudes consecutivas de tres en tres. Paramos al alcanzar por primera vez $\sum a\ge Z$, con $a$ la menor de cada terna de longitudes. No tomamos ninguna si $Z=0$. Si hay $p$ ternas y $k=K-3p$, tenemos
$$
 \binom{k+1}2=E_P+U+2V-R-3(p+\delta),\qquad
 0\le\delta<n .
$$
Hay lugar para detenerse. Si se agotaran las ternas sin llegar a $Z$, se tendría $\binom{K+1}2<3Z+3n+4$, imposible por el fondo. Además $k\ge \sqrt c\,n/2$ desde cierto índice por la cota de $E_P+U+2V$. Tenemos $p\le Z$.

Pagamos esas franjas por §2.1 con reserva $q=t_*$. Queda coste libre $F'=U+2V-3(p+\delta)\ge(D+10^7)n$ y al menos tantos unos como doses. Apartamos el coste exterior $R$ como en MH, §5, con el mínimo entre los doses restantes y $\lceil R/3\rceil$. Incluye los $t_*$ pedidos. El triángulo de $k+1$ filas satisface las hipótesis de MH, §2, con los pequeños y el coste libre $F'-R$. En particular su máximo $s$ cumple $C_0s<k+1$.

### 3.2. Estados y paredes

Usamos al extremo izquierdo la unidad de longitud $n-1$ de MH, §6. A continuación hacemos el triángulo de $k+1$ filas, anteponiendo filas nulas. Sus saltos están en las longitudes de uno a $k$. Añadimos después las franjas de §3.1, que usan las longitudes de $k+1$ a $K$. Por §2 se tiene la ventana en cada franja y al final los saltos son precisamente $[1,K]$ y el de longitud $n-1$.

Desde este estado la prueba de MH, §§6 y 7, se aplica con $K$ en lugar de su $k$. En efecto $K/n\to\beta$ y el fondo reservado fuera es $R$, con los mismos límites de esa nota. Se cambia el estado en los bordes con unos libres. Los saltos derechos, disjuntos del estado cambiado, dan a las grandes la curva de MH, §3. Se pagan las fusiones en las unidades derechas. Los binarios se reinsertan desde la izquierda y la cadena de $t_*$ desde la derecha. La reserva de alguna cantidad de orden $n$ no es necesaria para esas fusiones obligatorias pues $t_*=o(n)$. Las franjas conservan las multiplicidades globales y el balance de CR da la serie.

## 4. Si casi todo el coste está en activos de tamaño sublineal

Dentro de (1) quedaba $F_0+6Z=o(n^2)$ y coste $o(n^2)$ en los activos de $s\ge\zeta n$ para cada $\zeta>0$. Usamos MH, §8. Precisamos cómo se reserva el sitio para las franjas con treses.

Como allí elegimos para el arranque solo activos de $s\le u'_n=o(n)$ y escogemos la clase de [LINEAL_HUECOS](LINEAL_HUECOS.md), abreviada LH. Estos activos cuestan $(1/2-o(1))n^2$ y permiten la elección. Retiramos la misma cadena de esa clase y los perfiles de $s\le1$. La cadena tiene $t>0$, por lo que no hay una segunda cadena. Conservamos los binarios de $s\ge2$. La cadena elegida sola da al menos $10^6n$ de coste libre en unos y doses. A ellos se agregan los de otras rectas libres y los de las cuaternas. El número de doses pedidos en la primera columna de [ESCALAS_HUECOS, §3](ESCALAS_HUECOS.md), abreviada EH, es $q=o(n)$ y los aportan los centros de la clase retirada. En particular $V\ge Z+q$.

Hacemos la elección de §3.1 empezando en $K=n-1$. Como $Z=o(n^2)$ se usan $p=o(n)$ ternas de longitudes y queda $k=n-o(n)$. Para verlo, cualquier fracción positiva suficientemente pequeña de $n$ ternas iniciales aportaría un coste de orden $n^2$ en la suma de sus menores. Se tiene $\delta<n$. Pagamos con §2.1 reservando los $q$ doses. Queda coste libre al menos $(10^6-6)n$ con al menos tantos unos como doses. Trabajamos con todas las longitudes de uno a $k$.

Aplicamos ahora los recorridos de MH, §8, en los que el extremo final se toma en $k$ en vez de $n-1$. Verificamos los cambios.

- La escala elegida $S$ es $o(n)$. Todo el arranque está dentro de $k$, incluidas las posiciones $8S,8S+1$ cuando hacen falta. Las reservas iniciales alcanzan por la elección de $q$. Se ajusta la paridad al nuevo extremo $k$.
- Todos los $t+s$ son a lo sumo $2n/3$. Al llegar a las columnas de $s\ge2S$ ya se gastó más de $n^2/3-O(n)$, como en MH. Por tanto los cruces tienen la misma separación. Las posiciones de filas anteriores al instante $n-k$ apenas agregan ceros porque los estados solo usan longitudes hasta $k$.
- El presupuesto conjunto de $11000n$ de EH, §8, sigue dentro del fondo. Sin lugar para el próximo cruce solo quedarían a lo sumo $2n+7$ de coste disponible, insuficiente para el fondo pendiente. La suma de las diferencias de los pares de huecos finales es a lo sumo $n$ como en MH. La capacidad para doses alcanza un tercio del fondo posterior al pago de las franjas por la misma cuenta de EH.

Se llega al estado de longitudes $[1,k]$. Se agregan las franjas reservadas con salida $[1,n-1]$. La primera columna permite reinsertar la cadena. Esto termina el caso (1).

## 5. Si el fondo y los perfiles sublineales cuestan poco

Si no hay subsucesión de (1), tenemos $F_0+6Z=o(n^2)$ y la cota (1) de RT. Sigue la separación con o sin margen de RT, §2. Al retirar los perfiles $(1,1)$ escribimos $F_0=B+U_0$ como allí, donde $B$ es la suma de las cargas binarias y $U_0$ el coste de pares y ternas libres, sin las cuaternas.

### 5.1. Con margen

En RT, §4.1, a la derecha ponemos el fondo $U_0+6Z$ con §2.2. Si hay algún perfil $(1,1)$ retirado, se necesita parte exterior de al menos dos en la última fila. Se puede por la última afirmación de §2.2. El estado de salida tiene $o(n)$ instantes, todos posteriores a $n/5$, y solo una cantidad acotada de longitudes $o(n)$. Se puede hacer sin cambios la elección de bordes y de ambas listas de RT, §4.2. La disposición derecha se lee desde el extremo como allí. Solo se requiere (P) en el estado que entrega y ventana en su interior. Esto prueba el caso con margen.

### 5.2. Sin margen

Usamos RT, §§5 y 6, con las mismas columnas grandes apartadas de coste $E_*$ y el mismo posible tramo adicional derecho de instantes $J_*$. En §6.2 de esa nota conservamos $\eta<1/100$, de modo que todas las longitudes de $J_*$ son menores que $n/20$ desde cierto índice, también si se usa §6.1. El coste libre ordinario de RT, §7, antes de incorporar las cuaternas es
$$
 U_b=U_0+E_*+R .
$$
Llamamos $V_b$ a los doses de ese coste. Así $3V_b\le U_b+2$. Se necesitan $q=t+t_*$ fusiones obligatorias para las dos cadenas en RT, §8, tomando cero si falta una. Se cumple $q\le V_b$ y $q\le n$.

Para $Z>0$ elegimos $p=\lceil8Z/n\rceil=o(n)$ ternas de longitudes consecutivas, agrupando desde $\lfloor n/8\rfloor+3$ hacia arriba. Así las menores son $\lfloor n/8\rfloor+3j$, $1\le j\le p$. Para evitar un exceso acumulado cuando $p$ crece, **paramos** al alcanzar $\sum a\ge Z$. Seguimos llamando $p$ al número efectivo de ternas. Se cumple $p\le Z$, $\delta<n$ y todas las longitudes están entre $n/8$ y $n/7$ desde cierto índice. Con $Z=0$ no hay ternas.

El coste consumido es $C=3(Z+p+\delta)$. El coste libre que queda será
$$
 U=U_b+6Z-C\ge U_b-6n.
$$
Podemos aumentar la constante $K$ de RT, §7, para tener $K/5-6>100(2bm+10)$ y, si corresponde, $K/5-6>2C_2+10$. Así $U\ge (K/5-6)n$.

En las franjas de §2 gastamos $M=\min(V_b+Z-q,p+\delta)$ doses. Esta vez puede haber hasta dos unidades de defecto en la comparación entre unos y doses. Si $M=p+\delta$ basta pagar la misma cantidad de cada tipo. Hay suficientes unos porque inicialmente hay al menos $V_b+Z-2$ de ellos y también al menos $(U_b-4)/3+Z$, que supera $p+\delta$. Si $M=V_b+Z-q$ quedan $q$ doses y $U-2q\ge q$ unos. Se conserva por tanto la cota $3V\le U+2$ para los doses restantes y quedan las fusiones obligatorias.

Realizamos las elecciones de RT, §7, con este $U$. Los nuevos saltos se evitan junto con $J_*$ al desplazar los bordes. Son disjuntos de las longitudes binarias de esa sección y de las longitudes adicionales entre $n/5$ y $3n/10$. Desde la derecha, después de las unidades y **antes** del tramo de $J_*$, colocamos nuestras franjas. Si hay tabla triangular de RT, §6.1, las franjas ya alcanzaron su ancho máximo cuando la tabla empieza a crecer. En la otra variante los saltos son disjuntos. La regla de §2 justifica todos los pasos incluso si algún salto de las unidades derechas queda entre dos de las franjas.

Para la cuenta de los instantes extremos en RT, §7, el déficit de referencia cambia a
$$
 n-1-2(W_1+W_2)
 =2(B+U_0+E_*+D_0+6Z)/n .
$$
Las franjas agregan $3p$ instantes al mínimo $2B/n+3U/n+|J_*|$ de esa nota. Se cumple $3p\ge 2C/n$ porque cada una de sus $3p$ longitudes es menor que $n/2$. Al usar $U+C=U_0+E_*+R+6Z$ queda la misma holgura $U/n+|J_*|-2D_0/n$ o una mayor. Así sigue valiendo la cota de cardinal del transporte. Los costes son exactos, todos los saltos nuevos quedan lejos de la zona inicial y su número es $o(n)$. Aplicamos RT, §§7 y 8, con las mismas reservas de pared y con las fusiones de los $V$ doses restantes. Los cortes interiores de las franjas siguen cubiertos porque las fusiones en las unidades solo borran cortes internos de esas unidades.

En todos los casos se obtiene la ventana, el balance de CR y las paredes para las cadenas retiradas. No puede existir la sucesión de fallos. Queda probado el teorema. $\square$

## 6. Obstrucción al uso de una columna por cuaterna

En una tabla con (P), cada entrada de una columna puede cambiar a lo sumo una unidad entre filas consecutivas. Esto se obtiene restando los incrementos de los dos prefijos en sus extremos. Si se obliga a poner los valores $1,2,3$ de cada cuaterna en una columna propia y todo lo demás cero, el tres debe ir en la última fila. Para llegar a él se gastó el único dos y ya no se podría bajar. Así ese método falla si $3Z>n-1$. Es posible tener tantas cuaternas libres. Por ejemplo, en una cuadrícula de cuatro por cuatro se pueden tomar sus ocho filas y columnas como rectas de cuatro y completar los demás pares sin repetir ninguno. Se agrega $T$ disjunta y se completan igualmente los pares restantes.

La obstrucción también se aplica a los centros con un solo rayo de cuatro, ningún rayo de tres y cualquier cantidad de rayos de dos. Los treses con peso propio no se pueden reagrupar automáticamente con los libres. Queda abierto el caso con rayos de cuatro en los centros por esta vía.

[Revisión independiente](REVISION_CUATERNAS_LIBRES_ASINTOTICO.md).
