# Una recta de pesos arbitrarios y hasta tres exteriores por recta restante

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ un matroide simple de rango tres. Los puntos de una recta completa $T$, llamados centros, tienen pesos enteros positivos arbitrarios. Los $n$ puntos fuera de $T$, llamados exteriores, tienen un peso común entero positivo $w$. Toda recta distinta de $T$ contiene a lo sumo tres exteriores. Esta condición incluye las rectas que no tocan a $T$.

**Teorema.** Existe una constante absoluta $n_0$ tal que para $n\ge n_0$ el vector $h$ del dual de la expansión es una O-sucesión pura.

El umbral no se calcula. No se limita la cantidad de centros ni la de rayos no unitarios de cada uno. La prueba es a mano. La cota de tres exteriores por recta distinta de $T$ y el peso común exterior siguen siendo hipótesis.

Usamos los siguientes resultados.

- [COLUMNAS_RAYOS](COLUMNAS_RAYOS.md), abreviada CR, para la condición (P), la tabla binaria y el balance.
- [MEZCLA_HUECOS_BANDAS](MEZCLA_HUECOS_BANDAS.md), abreviada MH, para la concentración en perfiles pequeños y para su triángulo de §2.
- [BANDAS_CON_MARGEN](BANDAS_CON_MARGEN.md), abreviada BM, y [TRANSPORTE_INTERIOR](TRANSPORTE_INTERIOR.md), abreviada TI, para los dos bloques de bandas y el transporte entre ellos.
- [TERNAS_PROPORCIONALES](TERNAS_PROPORCIONALES.md), abreviada TP, para dos listas binarias que comparten las mismas columnas.

## 2. Datos y separación de casos

Si el teorema fuera falso tendríamos una sucesión de fallos con $n\to\infty$. Podemos tomar subsucesiones. Escribimos $(t_i,s_i)$ para el perfil del centro $i$. Tiene $t_i$ rayos de tres exteriores y $s_i-t_i$ de dos. Usamos
$$
 e_i=2t_i+s_i,\qquad \tau_i=t_i/n,\quad \sigma_i=s_i/n,\quad \mu_i=e_i/n.
$$
El coste $e_i$ cuenta pares exteriores y satisface $e_i\le n$ por $t_i\le s_i$ y $2s_i+t_i\le n$. Los centros activos tienen $t_i\ge1,s_i\ge2$. Ponemos
$$
 F_0=\binom n2-\sum_{\text{activos}}e_i = B+U_0 .
$$
Aquí $B$ es la suma de cargas $s_i$ de los centros binarios, de $t_i=0$. Retiramos provisionalmente los de perfil $(1,1)$. Entonces $U_0$ cuenta el coste de los pares y ternas libres, es decir, sin centro. Tiene la forma $P_0+3V_0$ con $P_0$ pares y $V_0$ ternas. Pedirá $V_0$ doses y $P_0+V_0$ unos.

Por MH se tiene $F_0=o(n^2)$ y para todo $\alpha>0$ existe $\eta>0$ fijo tal que, desde cierto índice,
$$
 \sum_{\substack{\text{activos}\\ \sigma_i<\eta}} e_i\le\alpha n^2 .
 \tag{1}
$$
De lo contrario, para cada $j$ podríamos elegir un índice creciente con coste superior a $\alpha n^2$ en $\sigma_i<1/j$. En esa subsucesión valdría la hipótesis de MH con $u_n=\lfloor n/j\rfloor$.

Distinguimos dos casos.

**Con margen.** Para algún $0<\rho<1/10$, en una subsucesión hay al menos $4\rho n$ centros activos que cumplen
$$
 \sigma_i\ge\rho,\qquad \mu_i\le1-\rho,\qquad
 \max(1/2-\mu_i,\tau_i)\ge\rho.
 \tag{2}
$$

**Sin margen.** Para cada $\rho>0$ fijo suficientemente pequeño, los centros de (2) son $o(n)$ en cantidad. En efecto, una cota inferior positiva para su proporción en alguna subsucesión daría el primer caso disminuyendo $\rho$.

En ambos casos separaremos en pequeños y grandes a los activos según $\sigma_i<\eta$ o $\sigma_i\ge\eta$. Algunas columnas se reservan en el exterior de la tabla. Los grandes restantes se reparten en dos bloques de costes $E_1,E_2$ con diferencia $O(n)$. Basta ordenarlos por coste y alternarlos. En el caso con margen hacemos esto por separado con los de (2) y los demás. Los $D$ pares de coste de las columnas pequeñas restantes se colocarán entre esos dos bloques mediante TI, §1. Llamamos $L$ al mayor $s_i$ de esas columnas, o cero si no hay ninguna.

Recordamos la convención de TI. Un salto en el instante $j\in[1,n-1]$ agrega una unidad desde la fila $j$ y tiene longitud $n-j$. Un estado $P$ de instantes distintos da sumas $H_P(r)=\#\{j\in P:j\le r\}$. Su coste es la suma de las longitudes. Construiremos los tramos exteriores de estados $P,Q$ **desde sus extremos respectivos**. El derecho se lee desde la derecha. Al invertirlo para terminar la tabla, cada prefijo dentro de ese tramo es $r$ menos un prefijo contado desde la derecha. Por eso cumple (P) si éstos la cumplen. Se entra en el primer bloque con $H_P$ y se debe salir del segundo con $r-H_Q(r)$.

## 3. Tres observaciones para los tramos exteriores

1. **Binarios.** Para coste $B'=o(n^2)$ dado por cargas binarias de a lo sumo $n/2$ podemos usar $o(n)$ saltos posteriores a $n/5$. Si $0<B'<n$, usamos una longitud si $B'\le n/2$ y, si no, las longitudes $\lfloor n/2\rfloor+1$ y el resto cuando sea positivo. Para $B'\ge n$ usamos $a=\lfloor 2B'/n\rfloor\ge2$ longitudes distintas de media $B'/a$. Están a distancia a lo sumo $a+1$ de la media. Se obtienen con enteros consecutivos de suma máxima que no supere $B'$ y aumentando en uno los últimos tantos como el defecto. Como $n/2\le B'/a<3n/4$ y $a=o(n)$ sirven los instantes pedidos. Estas longitudes mayorizan las cargas, por las sumas iniciales de los promedios o por construcción si $B'<n$. Para $B'=0$ la lista es vacía. Por CR, §3, el bloque va desde el estado vacío al elegido. También puede agregarse desde cualquier estado que no use esos mismos instantes, pues las diferencias de las sumas de filas no cambian.
2. **Dos listas.** En una familia de columnas de perfiles $(t_i,s_i)$, si los saltos de dos listas disjuntas mayorizan respectivamente las cargas $t_i+s_i$ y $t_i$ con igualdad de totales y todos los primeros preceden a todos los segundos, usamos TP, §5. Se exige que la primera lista tenga tantos saltos como columnas. La segunda puede tener menos. Se hace una tabla binaria por lista en el mismo orden de columnas. Al comenzar los saltos de la segunda, la primera ya es toda de unos. Así las entradas se suman en las mismas columnas y se recuperan los perfiles. La regla se puede aplicar después de otro estado con instantes disjuntos de ambas listas. Cada tabla binaria se hace con el estado que le corresponde como en TP.
3. **Unidades libres.** Un conjunto de saltos se puede repartir en columnas con una unidad desde el instante de su salto. Pueden añadirse a un estado disjunto. En cada tramo de unidades contiguas de anchos $g_r$ por fila se pueden fusionar $\sum_r\lfloor g_r/2\rfloor$ parejas como máximo y cualquier cantidad menor. Antes de fusionar usamos (P) en toda la tabla. Los testigos de ventana son exactos o adelantados en $w$. Si una fusión borra un testigo, el otro candidato es un extremo de la pareja y sigue disponible.

## 4. Caso con margen

Elegimos primero $\epsilon,z$ de BM y $\kappa$ de TI para el $\rho$ de (2). Estas tres constantes no dependen de $\eta$. Luego aplicamos (1) con $\alpha$ suficientemente pequeño y reducimos $\eta<\rho$ para que
$$
 40(\sqrt{\alpha}+\eta)<\kappa .
$$
También tomamos $\alpha<1/100$. Esto garantiza la cota de TI, §2, para los pequeños. A continuación elegimos los bordes $v_j$ y $b$ de BM. En cada bloque quedarán al menos $\rho n$ columnas de (2) pues solo apartaremos una cantidad acotada de ellas. Cada coste $E_i$ estará entre $n^2/8$ y $n^2/2$ por la cuenta de pares y la división de §2.

### 4.1. Los tramos de coste $F_0$

En el extremo izquierdo usamos el bloque binario para $B$ de §3. En el derecho usamos un tramo libre de coste $U_0$. Construimos sus saltos como en TP, §4.1.

- Para $U_0\le2$ basta una longitud si el coste es positivo.
- Para $3\le U_0\le2n/3$ tomamos $\lfloor(U_0-1)/2\rfloor$ y el resto. La menor alcanza $\lfloor U_0/3\rfloor$.
- Para $U_0>2n/3$ usamos el menor entero par $a$ con $U_0/a\le n/3$. Es $o(n)$ y la media es al menos $n/6$. Tomamos $a$ longitudes distintas a distancia a lo sumo $a+1$ de la media, como en §3.

En el último caso la suma de las menores de los pares de longitudes es al menos $U_0/2-O(a^2)\ge U_0/3$ desde cierto índice, porque $a^2=o(U_0)$. Por tanto alcanzan las parejas en este tramo para $V_0$. Todos sus saltos son posteriores a $n/5$ y solo una cantidad acotada puede tener longitud $o(n)$. Lo mismo vale para el bloque binario. Las dos listas pueden compartir instantes, como se permite en la variante con margen de TI.

### 4.2. Reservar las transiciones de borde

Elegimos filas $h_j$ con $h_j/n\to v_j$ de modo que los $2b$ pasos de cada intervalo de borde eviten todos los saltos de §4.1. Es posible desplazando cada fila en $o(n)$ posiciones porque hay $o(n)$ prohibiciones y $b$ es fijo. Repartimos esos pasos alternativamente a izquierda y derecha.

En cada lado, hacia el interior, agregamos un bloque de $M$ centros de (2), con $M$ una constante suficientemente grande. Detallamos la aplicación de TP, §§4.2 y 4.3. Se puede elegir una subfamilia de cardinal creciente en que $t_i/n\to\tau$ y $(t_i+s_i)/n\to x$ uniformemente, por celdas de lado del orden de $n^{-1/4}$ y paso a una subsucesión. Tenemos $0\le\tau<x\le2/3$. Se puede fijar $M$ después de conocer los límites.

Elegimos $\tau<\omega<x$. Si $\tau=0$ tomamos también $\omega<1-\max_j v_j$. Usamos las dos listas de §3 con los instantes de borde asignados a ese lado. Los instantes hasta $\lfloor n(1-\omega)\rfloor$ van a la primera y los posteriores a la segunda. Para la primera, y también para la segunda si $\tau>0$, completamos con $M$ longitudes en total por lista, como en TP. Las nuevas longitudes divididas por $n$ se eligen cerca de $x$ y $\tau$ respectivamente, a distancia fija de cero, del umbral y de $4/5$. Se imponen las sumas totales y la mayoración.

Para explicitar la adaptación, en cada lista hay solo $O(1)$ instantes prescritos. Al tomar $M$ suficientemente grande la media requerida de las longitudes adicionales, dividida por $n$, se acerca cuanto queramos al límite elegido. Quedan $o(n)$ prohibiciones al evitar las longitudes usadas por cualquiera de los dos lados y los instantes prescritos. Salvo las dos últimas se eligen las longitudes adicionales a distancia $o(n)$ de su media. Para las dos últimas queda una suma igual al doble de esa media salvo $o(n)$. Elegimos una en un intervalo de largo proporcional a $n$ un poco por debajo de la media y la otra por la suma. Las prohibiciones directas y las reflejadas son $o(n)$. Como en TP, §4.3, la mayor y la menor de las longitudes de cada lista dan un margen de orden $n$ para todas las sumas centradas propias por concavidad. Las cargas centradas tienen sumas parciales $o(n)$ pues $M$ es fijo. Se obtiene la mayoración.

Cuando $\tau=0$, la segunda lista no tiene instantes prescritos. Su coste $T'=\sum t_i$ es $o(n)$ y al menos $M$. Usamos dos longitudes $j,T'-j$ con $1\le j\le M/3$. Se elige $j$ evitando colisiones. Cerca de cero solo hay una cantidad acotada de prohibiciones por §4.1, además de la otra lista de dos longitudes si ya se eligió. Por eso basta $M$ grande. Como $\max t_i\le T'-(M-1)$ se cumple la mayoración. Ambos instantes son posteriores al umbral.

Así se obtienen $P,Q$ con todos los requisitos de TI. Los nuevos instantes no prescritos son posteriores a $n/5$ y los primeros prescritos están cerca de $\epsilon n$. Las columnas retiradas para ambos lados tienen coste $O(n)$. Se reparten las demás como en §2 y se aplica TI. Hacemos las fusiones de §4.1. Si se retiraron centros de perfil $(1,1)$, usamos la pareja derecha de la fila $n-1$ entre las $V_0$ fusiones, sin perder capacidad emparejando desde ese extremo. Hay tal pareja porque $V_0\ge1$. La pared derecha permite reinsertar esos centros por [PARED_LATERAL](PARED_LATERAL.md). El balance de CR concluye este caso.

## 5. Caso sin margen

Tomamos $\eta=1/5$. Los pequeños cuestan en conjunto $D_0=o(n^2)$. En efecto, para cada $0<\delta<1/5$, los de $\delta\le\sigma_i<1/5$ satisfacen
$$
 \mu_i\le3/5,\qquad \max(1/2-\mu_i,\tau_i)\ge1/10 .
$$
Para la segunda desigualdad basta separar según $\mu_i\le2/5$ o $\mu_i>2/5$. Por ausencia del primer caso solo hay $o(n)$ de ellos para $\delta$ fijo. Ahora usamos (1) con $\alpha$ arbitrario y $\delta$ suficientemente pequeño. Además $D_0$ puede incluir columnas aisladas de tamaño proporcional a $n$. En §5.1 ajustaremos el corte y la cota requerida para ese máximo.

### 5.1. Una precisión sobre tamaños intermedios

Usamos una pequeña extensión de los lemas de bandas. En BM, sin margen, podemos pedir
$$
 |k_r-2Wr/n|\le zn,\qquad k_r\le2W
$$
con el mismo $z$ del caso con margen. En efecto la condición (1) de BM solo se usó para permitir que la suma pedida superase $2W$ en la banda final. En esa banda la elección sin margen garantiza máximo al menos $2W$. La cota inferior tiene la misma holgura en ambos casos. Los bordes, el ajuste inicial y los ajustes interiores admiten el mismo error $zn$ con solo el conjunto $C$ de al menos $\rho n$ columnas de $\sigma_i\ge\rho$. Las cotas relativas de BM, §§4 y 5, no usan (1) de BM.

Por tanto en TI, sin margen, conservamos las condiciones de cardinal y $D=o(n^2)$, pero para $L$ basta la misma desigualdad
$$
 40(\lceil\sqrt D\rceil+L)\le \kappa n
 \tag{3}
$$
del caso con margen. Elegimos el cardinal de $X$ como en la variante sin margen. Es $n/2+o(n)$ y da $k_r\le2W_i$ en ambos bloques por la monotonía. Para ajustar las dos igualdades en TI, §2, usamos $l=\lfloor\gamma n\rfloor$ como en la variante con margen. Las cotas (7) de TI y el error final de suma de fila se verifican exactamente como allí. Esto prueba la extensión. En particular $\kappa$ se puede elegir independiente de $\eta$.

Usamos $\rho=1/100$. Al menos $(1/2-o(1))n$ centros tienen $\sigma_i\ge1/5$ porque el coste allí es $(1/2-o(1))n^2$. Reajustamos ahora el corte de pequeños a un valor **fijo** de $\eta$ suficientemente bajo para (3). Lo reduciremos además por una constante absoluta en §6.2. Seguimos llamando $D_0$ al coste de los pequeños, que sigue siendo $o(n^2)$. No se pretende que su máximo sea $o(n)$.

### 5.2. Una cadena para financiar los bordes

Entre los centros de $\sigma_i\ge1/5$ se puede escoger una cantidad constante arbitraria $K$ de un mismo valor de $t_i$. Para verlo, salvo $o(n)$ centros, $\tau_i$ está a distancia arbitrariamente pequeña de cero o de $1/3$. En efecto, si $\tau_i\ge\delta$ y $1/3-\tau_i\ge\delta$, entonces
$$
 \mu_i\le(1+3\tau_i)/2\le 1-3\delta/2 .
$$
Son centros de (2) con otro parámetro fijo suficientemente pequeño. Tomando $\delta$ en función de $K$, los dos intervalos extremos de valores de $t_i$ no pueden contener tantos centros con multiplicidad menor que $K$. Esto permite elegir $K$ **después** de todos los parámetros de las bandas.

Retiramos $K$ de esos centros junto con los de perfil $(1,1)$ en una cadena. Su coste adicional $E_*$ cumple $E_*\ge Kn/5$. Usaremos $K$ suficientemente grande respecto de $b$ y de la cantidad de bordes. La cadena se reinsertará por la izquierda. En §6 puede aparecer otra cadena, de pequeños, para la derecha.

## 6. Aportar los saltos finales cuando no hay margen

Tomamos una subsucesión donde $D_0/n$ queda acotado o tiende a infinito. En el primer caso llevamos todos los pequeños al transporte de TI. Aumentaremos $K$ según la cota de $D_0/n$.

En el segundo caso construiremos un tramo adicional derecho, de coste procedente de los pequeños. Tendrá al menos $3D_0/n$ saltos, todos de longitud menor que $n/8$. Todos los restantes pequeños van al transporte. Esos saltos sirven para que la fila final no exija a los bloques densos más de dos por columna.

Sea $C_0$ la constante de MH, §2, y $H=\sqrt{D_0}$. Fijemos $C_1>10^{10}(1+C_0)$. Llamamos muy pequeños a los perfiles pequeños con $s\le H/C_1$.

### 6.1. Si los muy pequeños cuestan al menos $D_0/2$

Sea $T'$ su coste. Al dividirlos según el valor de $t$ hay a lo sumo $H/C_1$ clases. Una de ellas cuesta al menos $C_1 H/2$. Retiramos de esa cadena centros hasta alcanzar por primera vez un coste $F_s\ge10^8H$. Dejamos los otros muy pequeños para una tabla propia. Las rectas liberadas por ese retiro dan $U_s$ unos y $V_s$ doses con $U_s\ge V_s$ y $U_s+2V_s=F_s$.

Tomamos el mayor $k$ con
$$
 \binom{k+1}2\le T'-5H,\qquad R=T'-\binom{k+1}2.
$$
Se tiene $H/2\le k\le2H$ desde cierto índice y $5H\le R<5H+k+1$. Apartamos para el fondo exterior $V'=\min(V_s,\lceil R/3\rceil)$ doses y $R-2V'$ unos. Como en MH, §5, las cantidades alcanzan y en el triángulo quedan al menos tantos unos libres como doses libres. Queda coste libre $F_s-R\ge10^6(k+1)$ y $k+1\ge C_0 H/C_1$. El lema de MH, §2, produce la tabla de $k+1$ filas. Anteponiendo filas nulas llega al estado de longitudes $1,\ldots,k$. El número de saltos cumple $k\ge3D_0/n$ desde cierto índice pues $H=o(n)$. Todas las longitudes son $o(n)$.

El mayor perfil $(t_*,s_*)$ de la cadena de pequeños retirada tiene $s_*\le H/C_1=o(n)$. Se cumple $V'\ge t_*$. En efecto $V_s$ incluye sus ternas y $\lceil R/3\rceil\ge t_*$. Guardaremos esas fusiones en el extremo derecho de la tabla completa.

### 6.2. Si los muy pequeños cuestan menos de $D_0/2$

En este caso $R=V'=0$ y no se retira ninguna cadena de pequeños. Dividimos los otros pequeños en escalas $S\le s<2S$ para potencias de dos $S$. En cada escala dividimos $t/S$ y $(t+s)/S$ en intervalos de longitud $1/100$. Hay un número absoluto máximo $J$ de celdas por escala porque ambas coordenadas están en $[0,4]$.

Sea $M$ el menor entero par que alcanza $4D_0/n$. Podemos elegir $M$ centros de una misma celda. En efecto, si no, el coste de los pequeños que no son muy pequeños sería menor que
$$
 6MJ\sum_{S\le\eta n}S\le12MJ\eta n\le60J\eta D_0
$$
desde cierto índice. Elegimos en §5.1 un corte fijo $\eta<\min(1/100,1/(200J))$ además del límite de (3). Así se contradice que el coste de esas escalas supera $D_0/2$.

Para la celda elegida tenemos $S>H/(2C_1)$ y $M=o(S)$ porque $H=o(n)$. Las cargas $x_i=t_i+s_i$ están en un intervalo de largo $S/100$, y lo mismo ocurre con las cargas $t_i$. Denotemos las medias por $\bar x,\bar t$.

Para la primera lista tomamos $M$ longitudes distintas de suma $M\bar x$. Elegimos la mitad a distancia $o(S)$ de $\bar x-S/10$ y la otra mitad a distancia $o(S)$ de $\bar x+S/10$. Se puede fijar la suma de la primera mitad al entero más cercano a $(M/2)(\bar x-S/10)$ y la de la otra por el resto, usando en cada una el redondeo con enteros consecutivos de §3. La mitad superior supera cada carga y la inferior está por debajo de todas. Por ello se cumple la mayoración, mirando las sumas iniciales hasta la mitad y luego los complementos.

Si $\bar t\ge S/4$ usamos la misma receta con $\bar t$ para la segunda lista. Si $\bar t<S/4$, cada $t_i$ es menor que $0.26S$. Para la segunda lista tomamos las longitudes sucesivas desde $\lfloor S/2\rfloor$ hacia abajo mientras quepan en la suma pedida y luego el resto si es positivo. Hay a lo sumo $M$ longitudes pues $M=o(S)$ y cada una de las primeras $M$ candidatas supera cada carga. Así se conserva la mayoración.

En todos los casos las longitudes de la segunda lista son menores que las de la primera pues $\bar x-\bar t\ge S$. Todas son positivas y menores que $5S\le5\eta n<n/8$. Aplica §3. El estado final tiene por lo menos $M\ge3D_0/n$ saltos.

## 7. Reservas exteriores y capacidad final

Ponemos $R=V'=0$ si $D_0/n$ está acotado. Sea $J_*$ el conjunto de instantes del tramo adicional derecho de §6, vacío si no lo hay. El coste libre sin los binarios es ahora
$$
 U=U_0+E_*+R .
$$
Denotamos por $V$ el número de doses libres que se deben pagar con ese coste. Se tiene $3V\le U+2$, porque los sumandos $U_0,E_*$ aportan a lo sumo un dos por tres unidades y $V'\le\lceil R/3\rceil$. Además $U=o(n^2)$ y $U\ge Kn/5$.

Sea $m$ la cantidad de bordes de BM para el corte elegido. Elegimos $K$ tan grande que
$$
 K/5>100(2bm+10).
$$
Si $D_0/n\le C_2$ también pedimos $K/5>2C_2+10$.

### Instantes

Formamos la tabla binaria para $B'=B+n$ añadiendo $n$ columnas libres de carga uno a los centros binarios. Su estado de §3 tiene al menos $2B/n$ saltos y todos tienen longitudes entre $n/2-o(n)$ y $3n/4+o(n)$. No toca los dos primeros instantes ni los de $J_*$. Elegimos los $h_j$ a distancia $o(n)$ de $v_jn$ evitando los saltos de esa tabla y $J_*$ en todos los intervalos de $2b$ pasos. Esto es posible porque ambas listas tienen $o(n)$ saltos. También se evitan los dos primeros instantes.

Dividimos los pasos de borde alternativamente entre los dos lados. Reservamos además los instantes uno y dos a la izquierda. El coste total $J_0$ de estas reservas ordinarias es a lo sumo $(2bm+2)n$. Quedan
$$
 T_0=U-n-J_0\ge 9U/10
$$
unidades de coste. Usamos a la derecha $a=\lceil4T_0/n\rceil$ saltos adicionales de suma $T_0$. Podemos escogerlos distintos con longitudes entre $n/5$ y $3n/10$, evitando todas las longitudes ya usadas. En efecto $a=o(n)$ y la media $T_0/a$ queda entre $0.24n$ y $0.25n$ por la elección de $K$. Solo los $O(bm)$ instantes de borde pueden prohibir posiciones cercanas. Para los primeros $a-2$ términos elegimos enteros distintos a distancia $O(a+bm)$ de la media, con suma igual a $(a-2)T_0/a$ salvo $O(a+bm)$. Basta elegir alternadamente a un lado y otro, siempre del lado que corrija el error acumulado, saltando los prohibidos. Los dos últimos se toman con la suma restante. En un intervalo de largo proporcional a $n$ alrededor de la media hay opciones incluso quitando las $o(n)$ prohibiciones directas y reflejadas y el posible punto medio.

### Orden y prefijos

Desde la izquierda ponemos primero las unidades de los instantes uno y dos y de las reservas izquierdas de borde. Siguen las columnas binarias de coste $B+n$ con el estado de entrada indicado por esas reservas. Se puede por §3. Desde la derecha ponemos primero las unidades de los $a$ saltos adicionales y de las reservas derechas de borde. Después va el tramo derecho de §6, si existe.

En §6.2 se aplica la regla de dos listas de §3 desde el estado de unidades derechas, con instantes disjuntos. En §6.1 basta anteponer las unidades a la tabla pequeña leída desde la derecha. Todos sus saltos son anteriores al instante $n-k$ porque las longitudes de las unidades son al menos una constante positiva por $n$, y $k=o(n)$. La tabla pequeña es nula hasta entonces y las unidades ya no cambian cuando empiezan sus pasos. Así se cumple (P).

Obtenemos estados $P,Q$ disjuntos, sin instantes en $[\epsilon n/4,9\epsilon n/10]$. Fuera de las reservas de borde y de los dos primeros instantes, todos los demás son posteriores a $n/5$. Las reservas de borde tienen el patrón de TI. En total hemos usado $o(n)$ instantes. Los dos bloques de grandes suman el coste de todos los activos grandes salvo los $K$ retirados. El transporte recibe el coste $D\le D_0$ de los pequeños que no se emplearon en las reservas ni en el tramo adicional. Se cumple la identidad de costes (2) de TI porque el reparto es exacto, incluido $R$ en §6.1.

### Cantidad de saltos

El número de instantes en los extremos cumple
$$
 |P|+|Q|\ \ge\ 2B/n+3U/n+|J_*|.
$$
En efecto $a\ge4T_0/n\ge3U/n$. Por otra parte
$$
 n-1-2(W_1+W_2)=2(B+U_0+E_*+D_0)/n .
$$
Se obtiene el margen adicional de dos pedido por TI. Si $D_0/n$ está acotado sirve $U/n\ge K/5>2C_2+10$. Si tiende a infinito usamos $|J_*|\ge3D_0/n$.

Aplicamos TI con la extensión de §5.1. Los bloques tienen suficientes columnas de $\sigma_i\ge1/5$ por el reparto de §2, y $E_i/n^2\to1/4$. El coste interior es $o(n^2)$ y $L\le\eta n$ verifica (3) por la elección inicial de $\eta$.

## 8. Fusiones y reinserciones sin margen

En el tramo derecho de unidades caben al menos $(T_0-n)/2$ parejas. Alcanza para $V\le(U+2)/3$ por $T_0\ge9U/10$ y la cota de $K$. También podemos usar el tramo izquierdo. Para la cadena retirada de los grandes tomamos el mayor perfil $(t,s)$ y su composición con primero las ternas, después los pares y luego los grupos unitarios. El criterio de [PARED_LATERAL, §2](PARED_LATERAL.md) pide una primera parte de al menos $2w$ al comienzo de cada terna y de al menos $w$ al de cada par. En el comienzo de una terna tras $j$ posiciones la fila es $r=n-1-j\ge2$. Se pueden fusionar las dos primeras unidades allí por las reservas de los instantes uno y dos. En cada comienzo de par basta la unidad inicial en toda fila positiva. Tenemos $t$ fusiones disponibles por los centros retirados de esa cadena.

Si se retiró otra cadena en §6.1, el máximo de su $s_*$ es $o(n)$ y $V'\ge t_*$. Los comienzos que necesita están entre las últimas $o(n)$ filas en índice creciente. En todas ellas existen dos unidades al extremo derecho por las $a$ longitudes mayores que $n/5$ o iguales. Reservamos las fusiones necesarias para esas $t_*$ ternas. Emparejar en ese tramo desde la derecha no baja la capacidad. Completamos en el mismo tramo todas las fusiones restantes. Los recuentos $t$ y $t_*$ proceden de sumandos distintos de $V$. Por §3 queda la ventana. Refinamos hacia atrás para las dos cadenas y aplicamos las paredes opuestas de [VIAJE_HUECOS, §3](VIAJE_HUECOS.md).

En ambos casos hay al menos dos centros en el núcleo. Por el balance de CR, §2, la tabla y las ventanas dan la serie y la pureza requeridas. Las reinserciones contradicen la sucesión de fallos. Queda probado el teorema. $\square$

## 9. Límites del argumento

Intentar usar solo el transporte para todos los pequeños puede dejar la última fila sin cabida. El transporte conserva el cardinal del estado intermedio. Si los grandes apenas alcanzan dos unidades por columna en la última fila, un déficit de $2D_0/n$ puede superar cualquier reserva constante. El tramo de §6 aporta suficientes saltos aun cuando ese déficit tiende a infinito.

El resultado es asintótico. No da todas las tablas finitas. No trata rectas con cuatro o más exteriores ni pesos exteriores distintos.

[Revisión independiente](REVISION_RECTA_TRES_ASINTOTICO.md).
