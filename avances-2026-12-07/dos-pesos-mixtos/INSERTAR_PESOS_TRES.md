# Insertar pesos tres en el borde de un tablero

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Dos criterios para las transversales de masa a lo sumo seis

Sea $N$ de rango tres sin lazos, con los pesos enteros positivos de su simplificación dados por las multiplicidades de las clases paralelas. Sea $p$ un punto cualquiera, llamemos rayos a las rectas por $p$ sin el propio $p$ y transversales a las rectas que lo evitan. Suponga que las transversales tienen masa a lo sumo seis y que para cada rayo los pesos uno y dos de los **otros** rayos suman al menos 85. Un triple es un punto de peso tres fuera de $p$.

**Teorema candidato a mano.** El vector $h$ del complejo de independencia de $N^*$ es una O-sucesión pura en cualquiera de los casos siguientes.

1. A lo sumo un rayo contiene a la vez algún triple y algún punto de peso uno o dos. Puede haber cualquier cantidad de rayos formados solo por triples.
2. Se cumple el criterio de reparto del §3. Puede usarse sin distinguir rayos o dejando libre de ese criterio un rayo cualquiera con triples.

Esto amplía [Tiras de cuatro filas](TIRAS_DE_CUATRO_FILAS.md), abreviado TC. En particular la hipótesis sobre las transversales vale cuando $a_p\ge6$ y $h_{r-4}\ge h_{r-5}$, donde $r$ es el rango de $N^*$, por [Contacto y rectángulos](CONTACTO_Y_TRES_CAIDAS.md), abreviado CT, §1.

Retire los puntos de pesos cuatro y cinco fuera de $p$. Si los hay, todos los triples deben estar en el mismo rayo que ellos porque dos puntos de rayos distintos están en una transversal. En tal caso sirve el primer criterio y dejaremos ese rayo primero para reponer los pesos cuatro y cinco por TC, §1. Si no hay triples se aplica TC directamente.

Quite ahora todos los triples. El tablero que queda se obtiene por TC. Mantendremos el orden de los rayos a menos que se indique otro. Usamos coordenadas desde cero. Un rayo de masa actual $g_j$ aporta la franja de ancho $g_j$, extremo izquierdo $x_j=\sum_{l<j}g_l$ y altura $y_j=\sum_{l>j}g_l$. La edad de una celda es la distancia mínima a una marca subiendo o avanzando a la derecha. Su histograma se lee como un polinomio en $t$.

Escribimos $[w]=1+t+\cdots+t^{w-1}$. Al agregar un triple se necesita sumar, por cada transversal que lo contiene en la nueva configuración, un polinomio
$$
                                  [3][c],                            \tag{1}
$$
donde $c$ es la masa de sus otros puntos, $1\le c\le3$. Esto se sigue de CT, (1), tomando el triple primero. Solo hay un punto por rayo en esa transversal. La suma de los $c$ es la masa de los otros rayos. En particular una transversal con dos triples es una pareja y pide (1) con $c=3$ al insertar el segundo de ellos.

## 2. Inserción que conserva las celdas antiguas

Para cada rayo consideramos dos segmentos del borde, con índices $0\le r<g_j$.
$$
    V_j(r)=(x_j-1,y_j+r),\qquad H_j(r)=(x_j+r,y_j-1).
$$
Se omite el segmento cuando la coordenada fija es negativa. Son, respectivamente, celdas sin vecina a la derecha y sin vecina arriba. La condición de borde será
$$
 \text{edad}\le2,\qquad
 \text{edad}=2\ \Longrightarrow\ r\equiv g_j\bmod 3                  \tag{2}
$$
en ambos segmentos de cada rayo. Vale inicialmente porque el tablero de TC tiene edad a lo sumo uno en todas esas celdas.

**Lema.** Al aumentar en tres la masa de un rayo $i$, incluso nuevo, se puede añadir a la serie de edades una suma de términos (1) sin cambiar las edades antiguas y conservando (2), siempre que los $c$ se repartan en grupos de sumas $g_j$ para $j\ne i$, un grupo por cada otro rayo.

### Las tiras nuevas

Permitimos $g_i=0$ si se abre un rayo. Las celdas antiguas se quedan en sus posiciones. Las nuevas son exactamente las de las siguientes tiras disjuntas, en intervalos semiabiertos de enteros.

* Para $j<i$, una tira horizontal $[x_j,x_j+g_j)\times[y_j,y_j+3)$.
* Para $j>i$, una tira vertical $[x_j,x_j+3)\times[y_j,y_j+g_j)$.

En efecto, a la izquierda de la franja $i$ las alturas aumentan en tres. Debajo de su altura $y_i$ las filas se alargan en tres. Los dos sectores están separados a la vez por filas y por columnas. En cada uno se descartan los rayos vacíos.

Describimos la colocación en una tira horizontal. Para una vertical se intercambian los ejes y se invierte el orden de rayos. La trasposición intercambia los segmentos $V,H$ sin invertir sus índices locales.

Ordene las partes $c$ de la tira con los doses primero, luego los unos y al final los treses. Use rectángulos de ancho $c$ y alto tres con una marca en la esquina superior derecha. Hacemos un cambio en dos supuestos.

* Si $g_j=2$ y las partes son dos unos.
* Si la primera parte es uno y la celda antigua $V_j(2)$ existe y tiene edad dos.

En el segundo supuesto $g_j\equiv2\bmod3$ por (2). Al no haber doses, el número de unos es congruente con dos, luego hay al menos dos. En cualquiera de los dos supuestos sustituya los primeros dos rectángulos por la pieza de edades
$$
                       10\qquad 21\qquad 02 ,
$$
con las filas leídas de arriba abajo, marcando los dos ceros. Da $2[3]$, como los dos rectángulos sustituidos.

### Comprobación del contacto

Las edades se verifican mediante la regla local. Toda celda sin marca debe tener edad uno más el mínimo de las edades de sus vecinas superior y derecha presentes, y debe tener al menos una de ellas. Las marcas tienen edad cero.

En la tira no hay vecinas sobre la fila superior. En el extremo derecho de cada pieza o rectángulo la única edad que necesita protección es la inferior, de valor dos. En el interior de la tira la primera celda inferior de la pieza siguiente nunca es una marca porque la pieza especial solo puede ser la primera. Al pasar a la tira contigua de la derecha, si la hay, la caída entre alturas es su ancho $g_{j+1}$. Para ancho al menos tres no hay vecina. Para ancho uno se ve la fila del medio sin marca. Para ancho dos se ve la primera celda superior, también sin marca, tanto con un dos como con la pieza especial. Si es la última tira horizontal tampoco hay vecina en la esquina considerada. Esto asegura las edades de las celdas nuevas.

Las celdas antiguas que pueden adquirir una vecina a la derecha en la tira están en $V_j$, con índices cero, uno o dos. Las que pueden adquirir una vecina arriba en la tira están en $H_j$. Todas tienen edad a lo sumo dos. Para conservarlas basta que ninguna marca nueva sea vecina de una de edad dos. Sin la pieza especial, el único riesgo está en la fila superior de la primera columna si se empieza por un uno. Es justamente el caso que se corrigió cuando $V_j(2)$ tiene edad dos. Con la pieza especial, la marca inferior izquierda toca a lo sumo $V_j(0)$ y $H_j(0)$ entre las celdas antiguas. Ninguna de esas dos puede tener edad dos porque $g_j\equiv2\bmod3$. Las demás marcas tampoco afectan edades antiguas.

### Conservación de (2)

En un rayo $j<i$, el nuevo $H_j$ es la fila superior de la tira. La edad dos solo puede aparecer al comienzo de una parte de tamaño tres. Como esas partes van al final, su índice es congruente con $g_j$ módulo tres. Para el nuevo $V_j$, si existe, se quitan las primeras tres posiciones del anterior y se agregan las edades $2,1,0$ en orden de abajo arriba, tomando solo el sufijo de longitud $g_j$ de la lista ampliada si $g_j<3$. Esto se debe a la última columna de la tira de la izquierda. La posición de un dos, antiguo o nuevo, cumple la congruencia. Para $j>i$ se usa la trasposición. En el propio rayo $i$ los segmentos presentes se prolongan con $2,1,0$ y la longitud aumenta en tres. Esto incluye el caso $g_i=0$. El lema queda probado. $\square$

**Variante con primer rayo fijo.** Si el primer rayo tiene masa al menos tres y se hacen las inserciones posteriores en otros rayos, basta que $H_1$ cumpla la cota de edad dos, incluso sin la congruencia. En efecto $V_1$ no existe y no se utiliza la pieza especial en la primera tira. Las demás comprobaciones no cambian.

## 3. Criterio de reparto conjunto

Se decide primero si se deja libre un rayo con triples. De dejarlo, se reponen todos sus triples al principio, con él en primer lugar, por los §§4–5. Para los demás triples, o para todos si no se elige rayo libre, fije un orden de inserción. Se agregan al final de la lista de rayos los que todavía no tengan ningún punto, en el momento de abrirlos. En cada paso anote dos listas.

* Las partes son los $c$ pedidos por (1) en ese paso.
* Las capacidades son las masas actuales de los otros rayos, antes de esa inserción.

Junte todas las listas de partes y todas las listas de capacidades. **Basta poder repartir las partes en esas capacidades, llenándolas exactamente.** En efecto, a cada paso se le asignan los grupos que llenan sus capacidades, sin necesidad de conservar la lista original de partes del paso. El lema del §2 permite sumar sus histogramas y la suma final es la correcta por CT, (1). Los pasos intermedios solo requieren (2). Para el caso de rayo libre se usa la variante del final del §2.

### Prueba numérica del criterio

Sean $n_1,n_2,n_3$ las cantidades de partes de los tres tamaños. Para cada capacidad $w$ ponga $f_w=\lfloor w/3\rfloor$ y $\delta_w=1$ si $w$ es impar y $f_w>0$, con valor cero en otro caso. Cuente con repeticiones en las sumas. Sea $o$ la cantidad de capacidades impares y defina
$$
      p_0=\sum_w\delta_w,\qquad
      T=\sum_w\left(\delta_w+2\lfloor(f_w-\delta_w)/2\rfloor\right).
$$
El reparto existe si y solo si
$$
  n_3\le\sum_w f_w,\qquad
  n_1\ge\max\{o-n_3,\ o-p_0+((n_3-p_0)\bmod2),\ o-p_0+n_3-T\}.       \tag{3}
$$
El residuo módulo dos se toma en $\{0,1\}$.

En efecto, una vez situados los treses, hay que reservar un uno para cada resto impar. Si alcanzan, la suma de los tamaños garantiza que se pueden poner los doses y completar con unos. Para minimizar el número de restos impares coloque primero un tres en cada capacidad con $\delta_w=1$ hasta agotar los treses o llegar a $p_0$. Cada tres quita un resto impar y no puede rendir más. Si sobran, agregue de dos en dos hasta llegar a $T$ o a una distancia de a lo sumo uno de la meta. Hasta $T$ se acepta un último tres suelto cuando la paridad lo pide. Hay siempre al menos $o-p_0$ restos impares y su número tiene la paridad de $o-n_3$, luego se alcanza el mínimo en este tramo.

Sobre $T$ cada plaza restante agrega un resto impar. Es óptimo porque, para exceder $T$, se debe exceder la cantidad $\delta_w+2\lfloor(f_w-\delta_w)/2\rfloor$ en al menos $n_3-T$ capacidades distintas. Cada una solo puede excederla en uno y entonces deja un resto impar adicional a los $o-p_0$ forzados. Esto prueba (3).

Por ejemplo se pueden asignar directamente los treses de las parejas de triples a sus rayos naturales. En cada paso quedan por llenar las masas de unitarios y dobles de los otros rayos. Si todas las transversales con triples son de dos puntos, basta usar los pesos de esos puntos en sus rayos. También pueden existir transversales de tipo $113$. En ausencia de $123$ y $1113$, si en cada rayo hay un número par de unitarios, todos los espacios que quedan son pares y cualesquiera partes uno y dos de la masa total correspondiente caben.

## 4. Dejar libre un rayo

Suponga que se reponen primero los triples de un rayo $I$. Haga que $I$ sea el primero de los rayos con unitarios o dobles si contiene alguno de esos puntos. Si $I$ está vacío antes de las reposiciones, lo agregamos al principio. En este último caso elija como primer rayo del tablero de TC uno de masa al menos dos cuando exista. Si hay una única masa impar, puede elegir primero una masa par. Si no existe masa al menos dos, todas son uno.

Para agregar el primer triple de $I$ anteponemos tres columnas, trasladando el tablero antiguo tres unidades a la derecha. Las columnas nuevas tienen altura $H$, la masa total fuera de $I$ sin contar $p$. En ellas apilamos rectángulos de ancho tres y alturas $c$ dadas por (1), con los de altura tres juntos abajo si $I$ ya tenía algún punto. **Si $I$ estaba vacío, los de altura tres se ponen juntos arriba.** Marcamos la esquina superior derecha de cada rectángulo. Las columnas antiguas conservan sus edades. Dentro de las nuevas, los contactos al subir entre rectángulos no acortan edades pues las tres columnas están alineadas. En el lado derecho solo necesitan protección las celdas inferiores derechas de los rectángulos de altura tres, de edad dos. Si hay $t$ de esos rectángulos basta que en la primera columna antigua queden sin marca las posiciones
$$
 \begin{cases}
   0,3,\ldots,3(t-1) &\text{si }I\text{ tenía algún punto},\\
   H-3t,H-3t+3,\ldots,H-3 &\text{si }I\text{ estaba vacío}.
 \end{cases}                     \tag{4}
$$
Una posición fuera del tablero no requiere protección. Cada rectángulo de altura tres procede de un tipo $123$ o $1113$ porque aún no hay triples en los otros rayos. Sin el triple, queda una transversal de masa tres. Son distintas por sus parejas. En la notación de TC, $t\le M$.

En el tablero de TC antes de partir dominós, la primera columna de la primera pareja no tiene marcas en la altura común. Así, para las posiciones (4) en esa altura, si un dominó contiene alguna de ellas lo reservamos. Las reservas adicionales son a lo sumo $t$ y se puede llegar al total requerido $M+\beta$, pues las reservas de TC son a lo sumo $\beta$. Si la primera franja del tablero antiguo tiene ancho al menos dos, la primera pareja tiene alturas iguales. Si todas las franjas tienen ancho uno el único desnivel de la primera pareja tiene una celda y está arriba del todo, fuera de (4). Estas comprobaciones se hacen en el orden efectivo de construcción de TC. Si se ha prescrito primero un rayo de masa impar al ser éste el único impar, se aplicará la precisión siguiente.

**Orden cuando hay una sola masa impar.** Si $B\ge L$ en TC se puede poner directamente primero el rayo impar, pues ya basta $x\le\beta/2$ y no se usa la cuenta de parejas impares del §4 de TC. Si $B<L$, las únicas posibilidades en TC, §5, son un único unitario o una distribución de unitarios $(2,1)$. En ambos casos el rayo de masa impar tiene un solo unitario. Cuando ese rayo es $I$, el primer caso tiene $t=0$ y el segundo $t\le2$ porque cada transversal de masa tres usada necesita un unitario exterior distinto.

Para $B<L$ con $I$ el único rayo impar, construya TC con $I$ último y trasponga. En el caso $(2,1)$, por TC, §5, se tiene $\beta\ge39$, pues $B<L$ implica $x>0$. Antes de trasponer necesitamos las celdas de la fila inferior en abscisas cero y tres sin marca si están pedidas por (4). Si $\alpha>0$, la primera pareja comienza por un rectángulo de altura cuatro y la segunda por otro o por un cuadrado de protección. Si $\alpha=0$, ponga una copia de altura tres en cada una de las dos primeras parejas al comenzar el reparto de TC, §4. Tienen ambas altura común impar porque los rayos anteriores a $I$ tienen masa par, y $b_3\ge s-5$ permite las dos copias. Las dos celdas quedan sin marca en ambos casos. Con esto vale (4) después de trasponer.

Falta el caso en que $I$ tenga masa uno antes de agregar triples y se use el orden directo con $I$ primero. Se trata en el §5.

### Reposiciones posteriores

Después de la primera reposición en $I$, la nueva primera columna no tiene ninguna marca. Se pueden anteponer así las columnas de los demás triples de $I$ con todas las partes que pidan. Si $I$ estaba vacío antes de la primera reposición, aparece un nuevo segmento vertical $V_j$ para el rayo $j$ que antes era primero. Se encuentra en la última columna antepuesta y ocupa las alturas desde $H-g_j$ hasta $H-1$. Gracias al segundo orden de (4), las edades dos de la columna solo están a alturas congruentes con $H$ módulo tres. Sus índices locales son así congruentes con $g_j$. Esto preserva (2) en el segmento que se acaba de crear. El único segmento antiguo que se prolonga de forma distinta del §2 es el horizontal del primer rayo. En las tres columnas antepuestas sus edades superiores son $2,1,0$, así que se cumple la variante del §2 aunque falle la congruencia en él. Los segmentos de los demás rayos se trasladan con el tablero sin cambios.

En el caso 2 del teorema se continúa con el §3. En el caso 1 se elige $I$ como el único rayo que tiene triples junto a otros puntos, si lo hay, y como cualquier rayo de triples en otro caso. Los demás rayos por reponer son enteros de triples. Se pueden anteponer sucesivamente de la misma manera, ya que cada primera columna queda sin marcas y no hay que respetar la condición (2) para ningún paso posterior. Si se habían retirado pesos cuatro o cinco su rayo sigue siendo el primero porque todos los triples están en él.

## 5. El primer rayo de masa uno

Nos queda verificar (4) al comenzar por un rayo $I$ que solo tiene un unitario en el tablero reducido y al que se van a agregar triples. Trabajamos en el orden directo. Sean $k$ el número de masas impares, $h=\lfloor k/2\rfloor$ y $n$ el número de unitarios fuera de $I$. Cada una de las $t$ posiciones necesita un unitario distinto fuera de $I$ en su transversal, luego $t\le n$.

Si $k\ge2$, elija como segundo rayo uno de masa impar mínima entre los disponibles. Para $k$ par se pueden poner juntas las masas impares primero. Para $k$ impar quedan los lugares de signo positivo de CT, (6), ocupados por las menores impares disponibles, incluido el segundo rayo. Si $k=1$ elija segundo un rayo de masa mínima entre los demás, todos de masa par. En cada caso se mantienen las cotas de TC. Sea $v$ la masa del segundo rayo. El desnivel de la primera pareja ocupa las posiciones de $H-v$ a $H-1$ de la primera columna.

Sea $m$ la cantidad de posiciones de (4) en ese desnivel. Para $m=0$ basta lo hecho en el §4. En otro caso reserve para cada una el dominó vertical que empieza allí y sube un paso. Los dominós son disjuntos porque las posiciones distan tres y la última es a lo sumo $H-3$. Complete el desnivel con tantos dominós como sea posible en los huecos y marque las celdas sueltas. El número de estas sueltas no supera $m+1$, una por cada hueco. Respecto de TC hemos agregado un número par $e$ de sueltas, con
$$
      0\le e\le m+1-(v\bmod2),\qquad v\ge H-3t+3m .                  \tag{5}
$$
La segunda desigualdad se obtiene de que $3(t-m)$ está en el desnivel. Para conservar la construcción basta probar
$$
                              S\ge h+e.                              \tag{6}
$$
En efecto se mantienen los cuadrados y rectángulos usados en TC. Las sueltas pasan a $h+e$ y hay $M+\beta+(S-h-e)/2$ dominós antes de partir los sobrantes. Contando los de este desnivel y los que protegen otras posiciones de (4) se han reservado a lo sumo $t$ dominós adicionales. Los de la construcción anterior no necesitaban el desnivel.

Para estimar $S$ usamos que cada recta por el unitario de $I$ con $l$ unitarios exteriores aporta $\lceil l/2\rceil$. Por tanto $S\ge\lceil n/2\rceil$, y también $S\equiv h\bmod 2$ por TC. Hay al menos dos rayos fuera de $I$, pues la masa fuera de cada rayo es al menos 85.

### $k=1$

Por $H\ge2v$ y (5) se obtiene $m\le t/2$. El número $n$ es par. Si $S=n/2$, todas las rectas por el unitario de $I$ tendrían un número par de unitarios exteriores y ninguna otra transversal podría contener dos unitarios. Como $n>0$, hay una de las primeras rectas con dos unitarios exteriores, de rayos distintos. En uno de esos dos rayos hay otro unitario por paridad. Forma con el unitario del otro rayo una pareja cuya transversal no pasa por el de $I$, contradicción. Así $S\ge n/2+1\ge m+1$.

### $k\ge3$

Como $H\ge(k-1)v$ y $H\ge3t$, (5) da $m\le t/(k-1)$. Además $v$ es impar y $e\le m$. Podemos suponer que $e\ge2$.

* Para $k=3$, $S\ge n/2\ge m\ge e$ y $S$ es impar. Se tiene $S\ge e+1$.
* Para $k=4$, $S\ge3m/2$. Si $m\ge4$ se alcanza $m+2$. Si $m=2,3$, entonces $e=2$ y $S$ es par y al menos tres, como se necesita.
* Para $k\ge5$, $S\ge m(k-1)/2\ge m+h$ porque $m\ge2$ y $k-3\ge h$.

### $k=2$

Aquí $h=1$ y $e\le m\le t-1$ porque la posición cero queda por debajo del desnivel. Mostramos $S\ge n$.

Sea $l$ el mayor número de unitarios en un rayo exterior. Si $l=1$, entonces $n=1$ por la paridad de los rayos. Si $l\ge3$ las transversales por el unitario de $I$ ya aportan al menos $l$, pues los $l$ unitarios del rayo elegido están en rectas distintas por ese punto. Cada uno de los otros $n-l$ unitarios exteriores forma al menos $l-1$ parejas con el rayo elegido en transversales que no pasan por el unitario de $I$. Cada una de esas transversales, con $j$ unitarios, contiene $j-1$ de tales parejas y aporta $\lfloor j/2\rfloor\ge(j-1)/2$. Así $S\ge l+(n-l)(l-1)/2\ge n$.

Si $l=2$, en los $b$ rayos exteriores que contienen unitarios hay un caso con uno y $b-1$ con dos, y $n=2b-1$. Las rectas por el unitario de $I$ aportan al menos $b$. Cada una contiene a lo sumo $b$ unitarios exteriores, por lo que entre todas usan a lo sumo $\binom b2+\binom{b-1}2$ parejas exteriores de unitarios. Esta cota agrupa los $2b-1$ puntos con la mayor concentración permitida. Quedan en otras transversales al menos
$$
        \binom{2b-1}2-(b-1)-\binom b2-\binom{b-1}2=(b-1)^2
$$
parejas. Cada una de esas transversales, con $j\le b$ unitarios, aporta $\lfloor j/2\rfloor\ge\binom j2/b$. La contribución adicional es al menos $\lceil(b-1)^2/b\rceil=b-1$, como se quería.

Esto completa (6) y la prueba del §4. En ambos criterios se obtiene el histograma requerido y CT, §2, proporciona el ideal puro. $\square$

## 6. Comprobaciones auxiliares

El [programa](control_insertar_pesos_tres.py) usa dos rutinas del [control de TC](control_tiras_de_cuatro_filas.py) para el cálculo independiente del objetivo por transversales y la preparación del ejemplo con tres unitarios. El [registro](insertar_pesos_tres.log) se reproduce desde la carpeta de la nota con Python 3.12 y aserciones activas.

~~~sh
python3 -B control_insertar_pesos_tres.py | diff - insertar_pesos_tres.log
~~~

Se contrasta (3) con la enumeración de repartos para todas las particiones de masa hasta 21, en total 130 086 consultas. Para el lema local se prueban 2 090 inserciones con verificación de (2) o su variante y de las edades de todas las celdas. Incluyen 176 cambios en tiras de longitud dos y 147 en tiras mayores.

Para las protecciones de los §§4–5 se usan nueve geometrías. El rayo inicial tiene un solo unitario antes de agregarle un triple. La construcción usa hasta 56 sueltas adicionales y en el último ejemplo usa la trasposición. En cada caso se añaden luego otros dos triples por el §2 y se compara con la suma de CT, (1). Otros dos ensayos crean el primer rayo desde cero con $H=86,179$ y comprueban la segunda disposición de (4) seguida por otra inserción. Ninguna comprobación interviene en la prueba.
