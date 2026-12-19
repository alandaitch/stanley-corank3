# Tamaño fijo arbitrario en las rectas libres de la pila exterior

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Un matroide simple de rango tres tiene una recta completa $T$ de centros de pesos enteros positivos arbitrarios y $n$ puntos exteriores de un peso entero positivo común. Los centros solo tienen rayos de a lo sumo tres exteriores. Las rectas que evitan a los centros, llamadas libres, tienen a lo sumo $H+1$ puntos.

**Teorema.** Para cada entero fijo $H\ge3$ existe $n_0(H)$ tal que el vector $h$ del dual de la expansión es una O-sucesión pura para $n\ge n_0(H)$.

La prueba es a mano. No da un umbral explícito. Generaliza [CUATERNAS_LIBRES_ASINTOTICO](CUATERNAS_LIBRES_ASINTOTICO.md), abreviada CL. Conservamos de esa nota los casos y las referencias a [RECTA_TRES_ASINTOTICO](RECTA_TRES_ASINTOTICO.md), abreviada RT, y a [MEZCLA_HUECOS_BANDAS](MEZCLA_HUECOS_BANDAS.md), abreviada MH.

En un fondo de partes libres, $z_j$ cuenta las de tamaño $j$ en unidades del peso exterior. Inicialmente
$$
 z_1\ge z_2\ge\cdots\ge z_H\ge0 .
$$
En efecto, cada recta de $h+1$ exteriores da una parte de cada tamaño de uno a $h$. Los centros retirados liberan solo partes de tamaños uno y dos. La cuenta del multiconjunto global es la de [COLUMNAS_RAYOS, §2](COLUMNAS_RAYOS.md).

## 2. Pagar las alturas mayores que dos

Una franja de altura $h$ usa $h$ saltos consecutivos de longitudes $a,\ldots,a+h-1$. Su ancho es cero al comienzo. En orden creciente de fila $r$ sube de uno en uno hasta $h$. Se queda en $h$ en las últimas $a$ filas. Usamos como parte única el ancho mientras es positivo, salvo que podemos refinar a unidades en cualquier cantidad de filas finales. Se exige usar al menos una parte de tamaño $h$.

La justificación de CL, §2, no depende de $h$. En los pasos de crecimiento, el estado de entrada no salta y no había cortes interiores. En los restantes se conservan los cortes en posiciones relativas. Por tanto se cumple la ventana desde cualquier estado con saltos disjuntos, en cualquiera de los sentidos de lectura. El estado de salida añade los $h$ saltos.

### 2.1. Elección sucesiva y presupuesto

Procesamos $h=H,H-1,\ldots,3$. Desde las longitudes disponibles tomamos franjas de altura $h$ hasta que por primera vez la suma de sus menores $a$ alcance el número $Z_h$ de partes todavía pedidas de ese tamaño. Si $Z_h=0$ no usamos ninguna. Las longitudes se elegirán en cada aplicación. Denotamos por $p_h$ la cantidad de franjas y por $\delta_h=\sum a-Z_h$ el exceso. Siempre
$$
 p_h\le Z_h,\qquad \delta_h<n .
$$
Las franjas usan en total $Z_h$ partes de tamaño $h$, una de cada tamaño inferior por franja durante la subida y $h\delta_h$ unos en las filas refinadas. Así se consume una parte de cada tamaño inferior el mismo número de veces antes de descontar los unos adicionales. Al comenzar la altura $h$ tenemos
$$
 Z_h=z_h-\sum_{j>h}p_j,\qquad
 \sum_{j\ge h}p_j\le z_h.
$$
Se sigue por inducción descendente y la monotonía de los $z_j$ para $j\ge3$. No pueden faltar partes de tamaño intermedio.

Escribimos $U,V$ para los unos y doses disponibles antes de las franjas. En cada aplicación verificaremos la disponibilidad final de unos y doses, incluso si se gastó una parte de ellos antes. Sean
$$
 P=\sum p_h,\quad L=\sum h\delta_h,\quad J=10(H+1)^2 .
$$
Usaremos siempre a lo sumo $n-1$ longitudes, por lo que $P\le n$ y $3P+L\le Jn$. Quedan
$$
 U'=U-P-L,\qquad V'=V-P,\qquad
 F'=U'+2V'=U+2V-3P-L .
$$
Si $U\ge V-e$, se cumple
$$
 3V'\le F'+Jn+e. \tag{1}
$$
El coste $C$ de las franjas es $\sum_{h\ge3}h z_h+3P+L$, porque se han pagado todas las partes de alturas mayores que dos.

### 2.2. Fondo pequeño sin margen de coste

Supongamos en cambio que hay que gastar el fondo completo $\sum j z_j=o(n^2)$ en un extremo sin ninguna pérdida. Se puede con $o(n)$ saltos posteriores a $n/5$, de los que solo una cantidad acotada puede tener longitud $o(n)$. Si $z_2>0$ se puede dar al extremo en la fila $n-1$ una parte de tamaño al menos dos. Trabajamos en subsucesiones como en CL.

Cuando $z_3=0$ vale RT, §4.1. Si $z_3=o(n)$ y $z_1=o(n)$, basta la columna ordenada de las partes. Tiene a lo sumo $H$ saltos, porque las alturas presentes son consecutivas desde uno y $\sum z_j=o(n)$. Si solo $z_3=o(n)$, hacemos esa columna con todas las alturas desde tres y con $z_3$ unos y $z_3$ doses. El resto tiene coste de orden al menos $n$ en una subsucesión donde $z_1/n$ está acotado inferiormente. Se hace por RT, §4.1, cuyas longitudes quedan a distancia proporcional a $n$ de cero. La columna con alturas mayores puede ponerse más afuera, por disjunción de los saltos.

Resta $z_3\ge c n$ para algún $c>0$ fijo. Tras tomar subsucesiones hay $d\ge3$ tal que $z_d\ge c' n$ para cierto $c'>0$ y $z_{d+1}=o(n)$, poniendo $z_{H+1}=0$. Si $d<H$ hacemos primero una columna ordenada con las alturas mayores que $d$ y $z_{d+1}$ copias de cada altura de uno a $d$. Tiene $O(1)$ saltos de longitud $o(n)$. Quedan al menos $c'n/2$ copias de cada altura hasta $d$.

Para $h=d,\ldots,3$ tomamos franjas de §2.1 con $\delta_h=0$. Sean $\xi_h>0$ constantes elegidas de modo que los intervalos $[\xi_h/3,2\xi_h]$ sean disjuntos y estén dentro de $(0,\min(c'/100,1/100))$. Tomamos
$$
 p_h=\left\lceil Z_h/(\xi_h n)\right\rceil .
$$
Son $o(n)$ franjas para cada altura. Así en cada paso $Z_h\ge c'n/3$ desde cierto índice. La media $Z_h/p_h$ queda entre $\xi_h n/2$ y $\xi_h n$. Elegimos las $a$ con esa suma, separación al menos $h$ y desvío $O_H(p_h)$ respecto de la media. Se logra con una progresión de paso $h$ de suma máxima que no pase la pedida y sumando uno a los últimos términos necesarios. Todas las longitudes divididas por $n$ quedan en su intervalo. Las franjas consumen solo $p_h$ copias de cada altura inferior.

Quedan al menos $c'n/3$ unos y otros tantos doses, con al menos tantos unos como doses. Usamos RT, §4.1. Sus longitudes son mayores que las anteriores, pues hasta coste $2n/3$ la menor vale al menos la mitad del coste menos uno y por encima la media es al menos $n/6$ con desvío $o(n)$. Si $c'$ es grande basta la cota $1/100$ impuesta a las franjas. Ponemos al extremo una de las franjas de altura al menos tres. El orden es libre por la disjunción de los saltos. Esto prueba la afirmación.

## 3. Una fracción positiva de coste libre o sublineal

Supongamos una sucesión de fallos. Usamos (1) de CL reemplazando $6Z$ por el coste de todas las rectas libres de tamaño al menos cuatro. Los demás sumandos no cambian. Si hay menos de dos activos ya vale RECTA_PERFILES como en CL.

### 3.1. Cuando hay columnas grandes o podemos crearlas

Seguimos CL, §3. Antes de crear columnas adicionales, el coste en unos y doses de todo el fondo es al menos la fracción
$$
 \frac{3}{\binom{H+1}2}
$$
de su coste, por el aporte de cada recta. Por tanto si el fondo cuesta una fracción positiva de $n^2$ podemos crear grandes exactamente como allí. Si se gastan doses al crearlas quedan de orden $n^2$. En otro caso no se gastan doses. Aún se tiene $U\ge V$. Disminuyendo la constante positiva $c$ en función de $H$ se conservan las cotas de CL, §3, con el coste $\sum_{h\ge3}h z_h$ en vez de $3Z$. En particular $E_P+U+2V\ge (c/4)n^2$.

Elegimos $D$ como en CL y pedimos además $D>10^4J$. Aumentamos la reserva inicial a
$$
 U+2V\ge (D+10^8J)n .
$$
La elección por un mismo $t$ de CL, §3, permite cualquier factor fijo. Fijamos $K,R$ como allí con el reemplazo anterior. Ahora desde $K$ hacia abajo tomamos longitudes consecutivas por el procedimiento de §2.1. Caben todas las alturas. En efecto, si faltara una franja quedarían menos de $H$ longitudes y se habrían gastado a lo sumo $\sum_{h\ge3}h z_h+Jn$ de coste. Para esta cuenta cada altura acabada aporta al exceso a lo sumo $h\delta_h$ y la altura inconclusa no tiene exceso. Los pasos de subida en unos y doses cuestan a lo sumo $3n$. Pero
$$
 \binom{K+1}2=E_P+U+2V+\sum_{h\ge3}h z_h-R
$$
y $R<(D+1)n$. La diferencia supera con holgura el coste de menos de $H$ longitudes.

Queda el intervalo de uno a $k$, con
$$
 \binom{k+1}2=E_P+F'-R,\qquad F'\ge (D+10^7J)n.
$$
Los unos alcanzan porque $U\ge (U+2V)/3$ y $P+L\le Jn$. Los doses alcanzan incluso reservando $t_*$ para la cadena. Si se crearon grandes con doses quedaron de orden $n^2$. En otro caso $P\le z_3$ y la cadena aporta los $t_*$ aparte.

### 3.2. Reparto del fondo

Para el coste exterior $R$ elegimos
$$
 V_{\rm ext}=\min\left(V',\left\lceil(R+Jn)/3\right\rceil\right)
$$
doses y $R-2V_{\rm ext}$ unos. Es una cantidad válida de unos porque $R\ge Dn$. Si se usan todos los doses basta $R\le F'$. Si quedan doses dentro, la desigualdad (1) con $e=0$ garantiza que dentro quedan al menos tantos unos como doses. La reserva cubre $t_*=o(n)$.

Se aplica MH, §2, al mismo triángulo que en CL, §3.1. La cota inferior de $k$ se conserva porque $Jn=o(n^2)$ y $E_P+U+2V\ge (c/4)n^2$. Después del triángulo agregamos las franjas y se alcanza el mismo estado final de CL, §3.2. En la aplicación de MH, §§6 y 7, las unidades finales tienen coste $R'\ge R-(1+2bm)n$, donde $b,m$ son el radio y la cantidad de bordes. Admiten al menos $(R'-n)/2$ fusiones. Esta cota supera $V_{\rm ext}$ por $D>10^4J$ y $D>10^7(1+bm)$. Se conservan las dos paredes y el balance.

## 4. Concentración en activos de tamaño sublineal

Queda en el caso anterior la rama de CL, §4. Multiplicamos por $J$ tanto el corte de coste $10^8 nS$ de [LINEAL_HUECOS, §2](LINEAL_HUECOS.md) como el objetivo de retirar $10^6n$ en una cadena. Se puede porque el coste descartado es $O_H(nu'_n)=o(n^2)$ con $u'_n=o(n)$. En la clase 2 la reserva previa de esa nota cuesta $O(S^2)=o(nS)$. Sigue habiendo suficientes centros para el arranque.

Con $K=n-1$ y el procedimiento de §2.1 se usan $o(n)$ longitudes. En efecto $\sum_{h\ge3}h z_h=o(n^2)$ y el coste adicional es a lo sumo $Jn$. Agotar una fracción positiva de las mayores longitudes costaría una fracción positiva de $n^2$. En particular todas las franjas caben. Queda $k=n-o(n)$.

Tenemos $F'\ge (10^6-1)Jn$. Los unos cubren los preparativos y los recorridos porque $3V'\le F'+Jn$ por (1), de donde $U'\ge (F'-2Jn)/3$. Se conservan los doses pedidos al inicio por $P\le z_3$ y el aporte de la cadena retirada. La capacidad para doses al final es al menos
$$
 (F'-11000n-n)/2\ge (F'+Jn)/3 .
$$
Las demás verificaciones son las de CL, §4, con el mismo extremo $k$. Se agregan las franjas al llegar a él.

## 5. Fondo y perfiles sublineales de coste despreciable

Si no hay subsucesión del caso de §3, se usa CL, §5. Con margen hacemos todo el extremo derecho por §2.2 y queda la misma justificación que en CL, §5.1.

Sin margen conservamos las reservas de RT, §§5 y 6. Elegimos en §2.1 las longitudes consecutivas **desde** $\lfloor n/8\rfloor+1$ en orden creciente. Todas quedan en $[n/8,n/7]$ desde cierto índice. En efecto todo lo pagado cuesta $o(n^2)+Jn$, así que se usan $o(n)$ longitudes de orden al menos $n$. En esa región no hay interferencia con el tramo adicional derecho de RT, §6.

Usamos $U_b,V_b$ de CL, §5.2. El coste $U_b$ no incluye las rectas libres de tamaño al menos cuatro. Tenemos $3V_b\le U_b+2$. A esos unos y doses agregamos los de las rectas mayores. Quedan $U',V'$ tras las franjas. Por $P\le z_3$, los doses de $V_b$ quedan disponibles. Por (1) con $e=2$ el coste ordinario restante $F'$ satisface
$$
 3V'\le F'+Jn+2,\qquad F'\ge U_b-Jn .
$$
Tomamos la constante $K$ de RT, §7, con $K/5-J>100(2bm+10+J)$ y, si corresponde, $K/5-J>2C_2+10$. Es posible por RT, §5.2. Así alcanzan los unos y el coste ordinario $F'$ satisface las cotas pedidas allí para $U$. En particular $T_0\ge 9F'/10$ y $(T_0-n)/2\ge V'$.

Se intercalan las franjas en el lugar de CL, §5.2. Se evitan sus longitudes al elegir los bordes. Con coste $C$ de las franjas, el número de sus saltos es al menos $2C/n$ porque todas sus longitudes son menores que $n/2$. Esta es la única cota sobre esa cantidad usada en la verificación de cardinales de CL. Se conservan el transporte, las reservas de pared y las fusiones finales. Queda descartada la última sucesión de fallos, como se quería probar. $\square$

## 6. Límite de esta extensión

Refinar a unidades las filas sobrantes de cada franja puede gastar más unos que doses. El defecto alcanza orden $n$ incluso para una sola altura si la última franja tiene longitud proporcional a $n$ y solo hace falta una copia de esa altura. La desigualdad (1) y la reserva ampliada evitan imponer un balance falso tras el refinamiento.

El coste de esa corrección crece con $H$. También se usa que hay solo una cantidad fija de alturas en §2.2. No se concluye el caso de tamaños libres sin cota ni el de rayos de cuatro en los centros.

[Revisión independiente](REVISION_RECTAS_LIBRES_ACOTADAS.md).
