# Dos bandas hasta la mitad de los centros

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Mantenemos los datos y las hipótesis de pesos de [CENTROS_DOS_BANDAS](CENTROS_DOS_BANDAS.md). Hay un núcleo uniforme de rango tres con pesos enteros positivos de mínimo $l$ y máximo $B$. Los $m$ centros tienen un peso entero positivo común $A$. Cada recta de al menos tres puntos que toca el núcleo tiene un centro y dos puntos del núcleo. Sea $K$ el mayor tamaño de una recta interna entre centros. Las condiciones de pesos, con $\Delta=B-l$, son las siguientes. Basta una de ellas.

- Todos los emparejamientos sobre el núcleo son perfectos y $A\ge4\Delta$.
- El núcleo tiene tamaño par y $A\ge B+4\Delta$.
- El núcleo tiene tamaño impar y $A\ge B+5\Delta$.

**Teorema asintótico.** Existe $m_0$ absoluto tal que, si $m\ge m_0$ y
$$
 K\le\lfloor m/2\rfloor+1 ,
 \tag{1}
$$
la serie del dual de la expansión se realiza por un ideal puro en tres variables.

La condición (1) es necesaria para el tablero de dos bandas fijado en CENTROS_DOS_BANDAS. En efecto, se necesita una parte de tamaño $K-1$ y la mayor banda mide $\lfloor m/2\rfloor$. La prueba es a mano. No da un valor de $m_0$.

Suponemos una sucesión de fallos con $m\to\infty$. Tomamos subsucesiones siempre dentro de esos fallos. Usamos la construcción por cadenas de [D′](../../continuacion-2026-11-27/informe.md) con el crédito y la dispersión de [DOS_ASINTOTICO](DOS_ASINTOTICO.md). Cambian la separación entre ofertas, el número de tableros y la primera cadena.

## 2. El tablero

En el piso $s=1,\ldots,m$, las dos bandas miden $\lfloor(m-s)/2\rfloor$ y $\lceil(m-s)/2\rceil$. Contamos posiciones desde el extremo exterior de cada banda. En cada transición la banda pierde una posición o conserva su longitud. Para cada corte en el piso siguiente se requiere uno en la misma posición o una después en el piso actual. Se permiten los extremos.

Sean $e$ la cantidad de rectas internas, incluidos los pares, y $x=\sqrt e$. Escribimos
$$
 J=K-2,\qquad D_i=\sum_F(|F|-1-i)^+,\qquad
 \beta_i=D_i-D_{i+1}=\#\{F:|F|\ge i+2\}.
$$
Las demandas significan que en todas las composiciones juntas hay $D_i$ partes de tamaño al menos $i+1$ para $1\le i\le J$. Es lo requerido por [CENTROS_DOS_BANDAS, §2](CENTROS_DOS_BANDAS.md). La identidad de área es
$$
 \binom m2=2D_1+D_2+\cdots+D_J+e .
 \tag{2}
$$
Podemos suponer $K\ge4$ por el resultado para ternas de esa nota.

### Filas y cadenas

Una posición de banda da una fila de tablero cuya longitud es la cantidad de pisos en que existe. Las longitudes de la banda derecha son $m-1,m-3,\ldots$ y las de la izquierda $m-2,m-4,\ldots$, en ambos casos hasta la última positiva.

Una cadena con etiquetas enteras $u_1>u_2>\cdots>u_p>0$ paga $u_i$ en el nivel $i$. Se asignan todas sus etiquetas a filas de **una misma banda**, cada etiqueta a una fila de longitud al menos la etiqueta. La primera requiere dos filas. Las filas se usan una sola vez.

En el piso $s$ una cadena con $u_1\ge s$ da una parte de tamaño uno más la cantidad de etiquetas al menos $s$. Las filas asignadas permiten ubicar todas las partes activas. El resto se completa con unidades. Al cambiar de piso, cada parte disminuye a lo sumo en uno. Si disminuye, soltamos una unidad a su derecha, en el orden desde el exterior. Una parte de dos que disminuye deja de ser activa y su resto también es unidad. Si la banda pierde una posición y hay disminuciones, la última parte que disminuye se acorta sin soltar la unidad. El corte tras ella tiene como testigo su antiguo final una posición después. Las disminuciones anteriores conservan su antiguo final y el corte nuevo se apoya en ese mismo final. Si la banda pierde una posición sin disminuciones se borra una unidad, disponible por capacidad del piso siguiente. Los demás cortes se conservan o retroceden una posición. Esto da las ventanas. El número de pisos en que una cadena tiene tamaño al menos $i+1$ es exactamente $u_i$ si existe esa etiqueta, y cero en otro caso.

### Estimaciones

Fijamos una recta máxima y ponemos $k=m-K$. Si $y$ cuenta los exteriores a ella en cada otra recta que la corta, $\sum y=Kk$ y $\sum y^2\le k(k-1)+Kk$. Por Cauchy
$$
 e-1\ge K^2 k/(m-1).
 \tag{3}
$$
Como $k\ge m/2-1$ y $\binom m2\le e\binom K2$, resulta $x\to\infty$, $K=O(x)$ y $m=O(x^2)$. Además $D_1\le eK=O(x^3)$.

Para $v=\beta_i$ contamos las repeticiones de puntos en las $v$ rectas activas en ese nivel. En cada punto con multiplicidad $a>0$ hay $a-1\le\binom a2$ repeticiones y dos rectas se cortan a lo sumo una vez. Por tanto
$$
 D_i\le m+\binom v2-(i+1)v .
 \tag{4}
$$

## 3. La primera cadena

Se usa la banda derecha. Las filas se indexan desde cero, con $f_i=m-1-2i$. La fila $f_J$ existe por (1). Sea $b$ el mayor $i\ge1$ con $D_i>f_i$ entre los niveles hasta $J$, o cero. Si hay tal desigualdad, $v=\beta_i$ no puede ser uno pues $K-1-i\le f_i$ por (1) e $i\le K-2$. Por (4),
$$
 D_i-f_i\le (v-2)(v-1-2i)/2 .
 \tag{5}
$$
Se sigue que $v\ge2i+2$. Por eso cuando $b>0$ se cumple $D_i>f_i$ para todo $1\le i\le b$. En efecto, las diferencias $\beta_i$ hasta allí son mayores que dos. También
$$
 b=O(m^{2/3})=o(m)
 \tag{6}
$$
porque $\beta_b\binom{b+2}2\le\binom m2$ cuando $b>0$.

Si $b>0$ pagamos $f_i$ en los niveles $1,\ldots,b$ y retiramos las filas de cero a $b$. Por encima de $b$ en índice pagamos todo $D_i$, reservando las menores filas suficientes, en orden de pedidos creciente. El primer nivel usa dos filas si $b=0$. Hay sitio pues $D_i\le f_i$ en la cola y la asignación por índice es posible. Elegir las menores suficientes preserva la factibilidad por intercambio. Las etiquetas de la cadena decrecen estrictamente.

La pérdida es la diferencia entre área retirada y pagos ponderados como en (2). El prefijo pierde dos unidades si existe. En la cola los pedidos son enteros distintos, excepto la eventual duplicación del mayor. Al asignarlos en orden creciente, el primero se desplaza a lo sumo una unidad por paridad. Cada desplazamiento siguiente crece a lo sumo en uno respecto del anterior, pues las filas disponibles de origen están espaciadas de dos en dos. La duplicación del último añade a lo sumo dos al desplazamiento anterior. Así la pérdida total de la ronda es
$$
 C\le K^2/2+O(K).
 \tag{7}
$$
Si $b=0$ ya está todo pagado. De lo contrario, quedan activos los niveles $1,\ldots,b$.

## 4. Continuación en la banda con más filas

Mostramos que basta $e-C\ge\eta e$ con $\eta>0$ fijo. Al comienzo de una ronda de continuación, tomamos la banda con más filas libres, resolviendo los empates de cualquier modo. Sean $f_0>f_1>\cdots$ sus longitudes libres y $\rho_i$ los restos positivos para $i=1,\ldots,p$. Exigimos que exista $f_p$. Su falta será el único fallo posible.

Desde la segunda ronda hay un crédito de $i-1$ en cada frontera $i\ge2$. Es un saldo inicial único. Escribimos $d_i$ para el saldo restante. Elegimos el mayor $q$ con $\rho_q\ge f_q$, o cero. Para $q>0$ usamos
$$
 u_q=f_q,\qquad u_{i-1}=\min(f_{i-1},u_i+2+d_i)\quad(q\ge i\ge2).
 \tag{8}
$$
Pagamos $u_i$ en $1,\ldots,q$, retiramos las filas de cero a $q$ y descontamos $u_{i-1}-u_i-2\ge0$ de la frontera $i$. Los niveles $i>q$ salen con sus restos completos. Reservamos para ellos las menores filas suficientes de la banda, dos para el nivel uno si sale. Retiramos los ceros terminales.

Para justificar estos pasos probaremos, antes de cada ronda y aun antes de un primer fallo, que
$$
 \rho_{i-1}-\rho_i\ge 2+d_i\qquad(2\le i\le p).
 \tag{9}
$$
Además, para $i\to\infty$ esta diferencia es al menos $i/2$. Con (9), los pagos regulares caben por inducción hacia atrás. Los restos regulares quedan no crecientes y los ceros solo pueden ser terminales. Las salidas tenían $\rho_i<f_i$ y sus pedidos decrecen estrictamente con el índice. Las filas por índice bastan, aun con duplicación. La transición en las etiquetas desde el prefijo a las salidas es estricta pues $u_q=f_q$.

### Vida de los niveles

Fijemos un nivel $i\ge2$ que sigue activo con $v=\beta_i$. Hubo $a$ pagos en ese nivel después de la primera ronda. Todos fueron regulares. En uno de ellos, si faltaban $t$ de esos pagos incluido el actual, quedaban al menos $(i+1)t$ filas libres entre ambas bandas. La elegida tenía al menos la mitad. Con $N$ filas libres en ella la longitud de índice $j$ es al menos $2(N-j)-1$. Por (8) se cumple
$$
 u_i\ge 2(N-i)-1\ge(i+1)t-2i-1 .
$$
Sumando y recordando la primera ronda,
$$
 (i+1)\binom a2-ia<D_i-(m-1-2i)\le (v-2)(v-1-2i)/2 .
 \tag{10}
$$
Así $a\le v/\sqrt{i+1}+O(1)$ con constante absoluta. La diferencia de restos es al menos
$$
 v-2-2a-(i-1)+d_i .
 \tag{11}
$$
Aquí el dos inicial se gastó en la primera ronda. Si $i\to\infty$, entonces $v\ge2i+2$ y $a=o(v)$. Esto da las dos conclusiones de (9) desde cierto índice.

Falta el caso de $i$ fijo. Veremos $a=o(v)$. Si $v=\Omega(m)$, Cauchy y la cuenta de pares dan $D_i\le\sum_{F\text{ activa}}|F|\le\sqrt{2m^2v}$. De (10), usando también su cota intermedia por $D_i$, sale $a=o(v)$.

Si $v=o(m)$, la suma de los restos de niveles $j\ge i$ tras la primera ronda es $o(m^2)$. Para verlo, las rectas activas en $i$ de tamaño a lo sumo $2\sqrt m$ aportan juntas $O(vm)=o(m^2)$ incluso antes de pagar. Las de tamaño mayor suman a lo sumo $2m$ incidencias. En efecto, si hay $h$ de esas rectas y $I$ incidencias, la suma de cuadrados de las multiplicidades de puntos es a lo sumo $I+h(h-1)$. Cauchy da $I\le m+h\sqrt m$ y $I\ge2h\sqrt m$. En los $b=o(m)$ niveles que quedan su aporte es $o(m^2)$.

Tras la primera ronda quedan $m-K\ge m/2-1$ filas en total. Hasta el último de los $a=O(v)=o(m)$ pagos posteriores no pueden quedar menos de $m/4$ filas al término de una ronda. Si sucediera por primera vez, hasta esa ronda todos los pagos regulares se harían con $N\ge m/8$ y tendrían tamaño al menos $m/8$ desde cierto índice, pues $b=o(m)$. Habría solo $o(m)$ retiros regulares de niveles $j\ge i$ por la cota de sus restos. Los de niveles menores serían $O(ia)=o(m)$ y las reservas posteriores a la primera ronda serían a lo sumo $b+1=o(m)$. No se explica la pérdida de tantas filas. Así los $a$ pagos cuestan al menos $am/8$. Por (10), $a=O(v^2/m)=o(v)$ también aquí.

Por subsucesiones esto cubre todo $i$ fijo. Si $v$ se mantiene acotado, $a=0$ desde cierto índice y $v\ge2i+2$ basta en (11). Si $v$ crece, (11) también da (9). Estas estimaciones son uniformes por contradicción con cualquier sucesión de primeros fallos de (9).

## 5. Costes de la continuación

Acotamos las pérdidas hasta terminar o hasta un primer fallo por falta de filas. Llamamos reserva a cada fila retirada por una salida, incluidas las de la primera ronda. Hay $O(K)=O(x)$ reservas en total.

### Pagos regulares

Sumamos sobre las rondas de continuación con $q\ge i$ y ponemos
$$
 G_i=\sum(f_{i-1}-f_i-2),\qquad
 V_i=\sum(f_i-u_i),\qquad G=\sum_iG_i.
$$
Entre filas libres consecutivas de la misma banda cada salto en exceso de dos proviene de reservas anteriores. Los retiros regulares siempre se hacen desde arriba en esa banda. Cada reserva intermedia aporta dos a lo sumo una vez, pues ambos extremos del salto se retiran juntos. Así $G=O(x)$.

Para $i\ge2$ se cumple
$$
 V_{i-1}\le(V_i+G_i-(i-1))^+ .
$$
En efecto, cuando $q=i-1$ el pago en esa posición no pierde nada. En las rondas con $q\ge i$ la relación (8) da como pérdida en $i-1$ la de $i$ más el exceso de salto, menos el saldo gastado allí. Si hubo pérdida en $i-1$ se agotó el crédito de esa frontera. Esto prueba la desigualdad.

Como en [DOS_ASINTOTICO, §3](DOS_ASINTOTICO.md), al iterar con igualdad desde los índices altos resulta una cota convexa en los $G_i$ para $G_1+2V_1+\sum_{i\ge2}V_i$. Basta concentrar $G$ en un índice. Al atravesar $j$ fronteras se descuentan al menos $j(j+1)/2$ mientras quede una cantidad positiva. La cota es $O(G^{3/2}+G)$. Falta pagar dos por cada prefijo regular, por la diferencia entre $f_0$ y $f_1$ sin reservas intermedias. Hay $O(\sqrt{D_1}+1)$ prefijos por la misma suma de ofertas que en (10) con $i=1$. Se obtiene una pérdida regular de $O(x^{3/2})=o(e)$.

### Salidas posteriores a la primera ronda

**Dispersión.** Para todo $B_0>0$ fijo, cualquier intervalo de longitud $B_0x$ contiene $o(x)$ pedidos de estas salidas. La primera ronda se excluye.

En efecto, si hubiera $\Omega(x)$ pedidos en un intervalo, podemos quedarnos con $\Omega(x)$ de índices $i\ge\epsilon x$ para algún $\epsilon>0$ fijo, pues cada nivel sale una vez como máximo. En una misma ronda sus restos están separados por $\epsilon x/2$ por (9) y la cota que sigue allí. Podemos retener uno por ronda y todavía tener $\Omega(x)$.

Sea $m_i$ la cantidad de rondas regulares en el nivel $i$ antes de salir, contando la primera. Estos números son distintos en los pedidos retenidos y no crecientes con $i$. Son $O(x)$ porque cada una de sus rondas retira al menos $\epsilon x$ filas y hay $m-1=O(x^2)$. Ordenando por $i$, las diferencias sucesivas de índices suman $O(x)$ y las caídas de $m_i$ también. Por tanto para ciertos enteros fijos $d,l_0>0$ hay $\Omega(x)$ pares consecutivos de la forma
$$
 (i,i+d),\qquad m_i-m_{i+d}=l_0 .
 \tag{12}
$$
En efecto, descartando las diferencias que superen una constante bastante grande se pierde menos de la mitad de los pares. Después se elige el tipo más frecuente.

Sea $P_r$ la fila máxima de la banda elegida en la ronda $r$, con $P_1=m-1$, y $A_j=\sum_{r=1}^jP_r$. Para el pedido de salida $w_i$ se tiene
$$
 D_i=A_{m_i}-2i m_i+w_i+O(x) .
 \tag{13}
$$
Por cada ronda regular de ese nivel la diferencia entre $P_r-2i$ y $f_i$ cuenta dos veces las reservas intermedias por encima de $f_i$. El descuento $f_i-u_i$ se acota por dos veces las reservas entre $f_i$ y $f_q$ por (8). Todas las filas de cero a $q$ se retiran juntas. Para un índice fijo, una reserva solo se cuenta una vez en esa estimación. La primera ronda no tiene descuentos.

Antes de cada ronda, si $M$ es el número total de filas libres en ambas bandas, se cumple
$$
 P_r=M+O(x) .
 \tag{14}
$$
En efecto, la diferencia entre los números de filas libres de las dos bandas es a lo sumo $K$. Al comienzo es cero o uno. Siempre retiramos a lo sumo $K-1$ filas de la banda con más filas, también en la primera ronda. En una banda con $N$ filas libres la mayor longitud es $2N+O(K+1)$ por las paridades y las reservas que quedan por debajo de esa longitud.

Restando (13) en cada par de (12) queda
$$
 D_i-D_{i+d}=A_{m_i}-A_{m_i-l_0}+O(x).
 \tag{15}
$$
Los términos de los pedidos difieren en $O(x)$ por el intervalo común. Los productos $2i m_i$ difieren también en $O(x)$ por (12). El lado izquierdo de (15) no crece con $i$ por la monotonía de los $\beta_j$. Entre el primer par y el último sus $m_i$ disminuyen en $\Omega(x)$. Todas las rondas intermedias hasta el mayor de ambos $m_i$ fueron regulares al menos hasta el índice del primer par. Cada una retiró al menos $\epsilon x$ filas. Por (14), al pasar del primer par al último las $l_0$ longitudes sumadas a la derecha crecen cada una en $\Omega(x^2)$. Esto contradice (15) y prueba la dispersión.

**Desplazamientos.** Al asignar un pedido tardío $w$ a una fila de longitud $v$, el desplazamiento es a lo sumo uno por paridad y dos por cada longitud de la banda en $[w,v)$ ya reservada. No puede haber allí un retiro regular, pues quedaba libre $v$. Esto incluye la primera reserva de un pedido duplicado al asignar la segunda. Así $v-w=O(x)$. Cada reserva recibe cargos solo por pedidos en un intervalo de longitud $O(x)$ y por dispersión recibe $o(x)$ cargos. Son $O(x)$ reservas y $O(x)$ redondeos de paridad. La pérdida en las salidas tardías es $o(e)$.

### Imposibilidad del fallo con margen

Si faltara la fila de índice $p$, ambas bandas tendrían a lo sumo $p$ filas libres cada una. Por (14) sus longitudes libres serían $O(x)$, usando para ambas la misma estimación por reservas. El área libre sería $O(e)$ y los restos ponderados también por (2) y las cotas de pérdida. Si $p\ge\epsilon x$ en una subsucesión, la cota de las diferencias tras (9) obligaría a restos ponderados de orden al menos $x^3$. En efecto, hay $\Omega(x)$ diferencias consecutivas de orden al menos $x$ entre $p/2$ y $p$. Por tanto $p=o(x)$ y el área libre es $o(e)$. Pero esa área es la demanda ponderada pendiente más $e-C$ menos las pérdidas de la continuación. Estas suman $o(e)$, lo que contradice $e-C\ge\eta e$. Concluye el criterio anunciado en §4.

## 6. El extremo con poco margen

Por (3) y (7), al excluir el criterio de §4 solo queda, por subsucesiones,
$$
 K/m\to 1/2,\qquad e/K^2\to1/2.
 \tag{16}
$$
En efecto $e/K^2\ge(m-K)/(m-1)\ge1/2-o(1)$ y $C\le K^2/2+o(e)$. Una brecha positiva de la primera razón sobre $1/2$ daría el criterio.

Fijamos la recta máxima de §2 y llamamos secundarias a las demás. Distinguimos las que cortan a la máxima y las que son enteramente exteriores. Si $y$ es el número de exteriores de cada secundaria, la cuenta de pares da
$$
 e-1-Kk+\binom k2
 =\sum_{\text{cortan}}\binom{y-1}2+
   \sum_{\text{exteriores}}\left(1+\binom y2\right)
 =o(m^2).
 \tag{17}
$$
Para una secundaria de tamaño $g\ge4$ que corta a la máxima, $\binom g2-1\le5\binom{y-1}2$ porque $g=y+1$ y $y\ge3$. Para una enteramente exterior su coste $\binom g2-1$ es menor que su término en (17). Así las secundarias con $g\ge4$ piden en total área $U=o(m^2)$ en partes no unitarias, incluido su dos. El mayor tamaño de estas secundarias es $o(m)$. Las ternas secundarias piden una pareja cada una y son a lo sumo $\binom k2$, pues cada una contiene al menos un par de exteriores.

**Recta máxima.** En la banda derecha ponemos al principio una parte de tamaño $K-s$ en cada piso $1\le s\le K-2$. Cabe por (1), pues $K-s\le\lceil(m-s)/2\rceil$. Esto paga la máxima. Hacia el núcleo queda un tramo para unidades y parejas. El corte nuevo al acortar la parte inicial tiene como testigo el antiguo final. Los demás cortes tienen testigo por los saltos de a lo sumo dos en el tramo. Al desaparecer la parte anterior medía dos.

**Secundarias de tamaño al menos cuatro.** Si las hay, reservamos desde el exterior de la banda izquierda un ancho
$$
 c=\lceil6U/m\rceil+2g_* ,
$$
donde $g_*$ es su mayor tamaño. Tenemos $c=o(m)$. Cabe un rectángulo de ancho $c$ y altura $T=\lfloor m/2\rfloor$ desde el primer piso, porque la duración mínima es $m-2c$.

En él usamos las operaciones de [CENTROS_DOS_BANDAS, §4](CENTROS_DOS_BANDAS.md) solo para estas secundarias. Abrimos cada columna con el ancho del mayor tamaño pendiente. En la altura libre $h$, para el mayor tamaño pendiente $j$ con $a$ partes por pagar, ponemos ese tamaño durante $\min(a,h-j+2)$ pisos. Luego lo acortamos por pisos hasta dos. Si queda pendiente el mismo tamaño se llenó la columna. Si se agotó ese tamaño y hay sitio para la operación del siguiente con su descenso completo, seguimos en la misma columna. En otro caso cerramos la columna. Los pagos menores alcanzan por la monotonía de sus cantidades, como en esa sección. Cada nueva columna dispone de toda la altura $T\ge g_*$.

Para una columna cerrada antes de terminar, sean $j_0,j_1$ los tamaños de sus operaciones primera y última, respectivamente. En ella se usan al menos $T-g_*$ pisos. En cada operación el promedio del tamaño pagado en sus pisos es al menos $j_1/2$, pues un descenso completo desde $j$ hasta dos promedia $(j+2)/2$ y los pisos adicionales valen $j$. La columna paga entonces al menos $j_1m/6$ unidades desde cierto índice. Así la suma de todos esos $j_1$ no supera $6U/m$. La suma de las diferencias $j_0-j_1$ no supera $g_*$ por monotonía de tamaños en todo el proceso. Queda sitio para otra columna siempre que se necesite. Esto justifica el ancho elegido.

Dentro del ancho reservado dejamos unidades en todos los lugares sin uso mientras existan. El último piso del rectángulo solo tiene parejas o unidades. Al pasar a los pisos posteriores no se pierde la ventana. Si no había tales secundarias tomamos $c=0$.

**Ternas secundarias.** En cada banda y piso queda un tramo para unidades y parejas. En la derecha se descuenta la parte de la máxima si está presente. En la izquierda se descuenta el ancho reservado o todo el ancho si ya es menor que $c$. Las parejas pueden ponerse arbitrariamente en los tramos. En la izquierda se conserva el borde fijo mientras existe y después no queda tramo. En la derecha se verificó la ventana arriba. La capacidad, descontando una unidad por paridad por tramo, es al menos
$$
 \frac12\left(\binom m2-\binom K2-mc-2m\right)
 =\left(\frac3{16}+o(1)\right)m^2 .
$$
Supera $\binom k2=(1/8+o(1))m^2$. Así se pagan todas las ternas secundarias. Esto contradice también los fallos en (16) y prueba el teorema. $\square$

## 7. Límites e intentos

Aplicar sin cambios las ofertas de D′ resta una unidad entre niveles, pero cada banda tiene longitudes espaciadas de dos en dos. En un prefijo sin reservas esa elección ya puede perder un área cuadrática en el número de niveles por ronda. Aquí el paso de dos en (8) permite usar el crédito solo para las reservas. La doble caída exige volver a probar la vida de los niveles. La cota (10) por sí sola no da $2a<v$ para todos los índices pequeños. La cuenta de incidencias y filas de §4 da $a=o(v)$ para esos índices.

Tampoco alcanza comparar solo (7) con (3). Cuando $K/m\to1/2$ las dos cotas pueden coincidir en orden principal. La descomposición (17) permite absorber las ternas con parejas libres en ese caso. Para $K>\lfloor m/2\rfloor+1$ se necesitaría cambiar las bandas o usar otra construcción. La prueba no cubre pesos arbitrarios de centros ni incidencias mixtas arbitrarias.

[Revisión independiente](REVISION_BANDAS_MITAD.md).
