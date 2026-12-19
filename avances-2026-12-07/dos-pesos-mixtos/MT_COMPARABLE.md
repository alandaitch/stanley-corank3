# Centros en una recta cuando las restantes son de orden cuadrático

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $r\ge2$ fijo. En una recta $L$ de un matroide simple de rango tres marcamos $r$ centros de pesos enteros positivos propios. Los demás puntos son ordinarios y tienen un peso entero positivo común $w$. Hay $d$ ordinarios en $L$ y $k$ fuera de ella. Llamamos restantes a las rectas distintas de $L$ que no pasan por centros. Sean $e$ su cantidad.

**Teorema asintótico.** En cualquier sucesión con $k\to\infty$ y $e=\Theta(k^2)$ vale Stanley desde cierto índice para el dual de la expansión. El índice es independiente de los pesos. La prueba es a mano. No da un umbral efectivo.

La idea es reservar las torres de los centros y una sola cadena ordinaria. Después de reservarla faltarán solo partes ordinarias de tamaño $O(\sqrt k)$. Se las puede formar con unidades que persisten durante muchas transiciones. Hay que tratar el caso en que la suma de los máximos de las torres y de la cadena excede la masa inicial disponible. Para eso se aplaza el comienzo de algunas partes.

Usamos el balance de [MT](../../avances-2026-11-29/algoritmo-t/TEOREMA_MT.md) con [peso común](../h-salto/MT_DENSO.md), en la forma de [RECTA_TRANSVERSAL, §1](RECTA_TRANSVERSAL.md). Recordamos las condiciones.

- Hay $k$ pisos de espesor $w$. La masa en el piso $s$ es $\sum_v a_v+(k+d-s)w$, donde $a_v$ son los pesos de los centros.
- En cada piso hay una parte $a_v+w j_s(v)$ por centro. Para cada $v$ los rayos fuera de $L$ parten los $k$ puntos en grupos de tamaños $g$. Los $j_s(v)$ deben recorrer, como multiconjunto, la lista $0,\ldots,g-1$ por cada grupo.
- Una restante de tamaño $\ell$ pide, en toda la pila, una parte ordinaria de cada tamaño $2,\ldots,\ell-1$ medido en unidades de $w$. Se completa con unidades de ese peso.
- Todo corte propio $l$ del piso siguiente debe tener un corte propio anterior en $[l,l+w]$.

Con estas condiciones basta la fórmula de las escaleras, pues la serie depende de las frecuencias globales de las partes y se conserva la ventana. Hay al menos dos partes por piso por los centros. No exigiremos que todas las partes nazcan en el primer piso.

## 2. Las longitudes principales y los pagos ordinarios

Supongamos una sucesión de fallos y pasemos a subsucesiones. Tenemos $d=O(k)$. En efecto, cada uno de los $dk$ pares de un ordinario en $L$ y otro fuera está en una restante. Una de ellas con $u$ puntos fuera y uno en $L$ cubre $u\le1+\binom u2$ pares de ese tipo. Luego $dk\le e+\binom k2$.

Sea $h_v$ el máximo $g-1$ para el centro $v$. Sea $H$ la mayor longitud de una restante. Ponemos $J=H-2$ y $h_0=H-1$ si $H\ge3$. Para $H=2$ ponemos $J=h_0=0$. El índice cero designará la cadena ordinaria. Sea
$$
 B=\binom{r+1}2,\qquad F=B+3.
$$
Una recta por cada máximo, omitiendo los nulos, da
$$
 \sum_{v=0}^r h_v\le k+B.
 \tag{1}
$$
En efecto, cada elegida tiene al menos $h_v$ puntos fuera de $L$. Se pierde a lo sumo un punto por pareja de rectas.

Tomamos límites de $d/k$ y de cada $h_v/k$. Llamamos grandes a los índices con límite de $h_v/k$ positivo. Si $d=o(k)$, ningún máximo alcanza uno en el límite. Si una recta cubriera $k-o(k)$ puntos fuera de $L$, todas las otras restantes tendrían que identificarse por pares con al menos un punto fuera de esa recta. Solo habría $o(k^2)$ pares así, contando también los $d$ ordinarios de $L$. Contradicción.

Para los centros tomamos primero la lista no creciente de sus valores $j_s(v)$. La llamaremos lista original. Para $i\ge1$ ponemos
$$
 z_i(v)=\sum_g(g-i)^+ .
$$
El número de pisos originales con $j_s(v)\ge i$ es $z_i(v)$. La lista baja a lo sumo de uno en uno.

Para las restantes escribimos
$$
 D_i=\sum_{M\text{ restante}}(|M|-1-i)^+,\qquad \beta_i=D_i-D_{i+1}\qquad(i\ge1).
$$
Elegimos una función lineal de $i$ para limitar el pago de una cadena ordinaria. En el tercer caso $A$ es un entero constante.
$$
 b_i=\begin{cases}
 k-i & \lim d/k>0,\\
 k-i-F-1 & d=o(k),\quad 0\text{ grande},\\
 k-F-A(i+1) & d=o(k),\quad 0\text{ no grande}.
 \end{cases} \tag{2}
$$
Para el tercer caso, si $\theta=\lim\sum_{v=1}^r h_v/k<1$ tomamos $A\ge1$ con $1/A<1-\theta$. Si $\theta=1$ usamos $A=1$.

Para $i\le J$ las cotas $b_i$ son positivas y $b_{J+1}\ge0$ desde cierto índice. En efecto, $H\le k+1$ y, si $d=o(k)$, tenemos $H\le (1-\epsilon)k$ con $\epsilon>0$ fijo. En la tercera rama $H=o(k)$. Formamos la cadena con las etiquetas positivas
$$
 c_i=\min(D_i,b_i),\qquad 1\le i\le J.
$$
Son estrictamente decrecientes. Su parte ordinaria en el piso original $s$ mide
$$
 v_s=1+\#\{i:c_i\ge s\}
$$
si alguna etiqueta llega a $s$. En otro caso ponemos $v_s=0$ y omitimos la parte. La parte baja de a lo sumo uno mientras vive y desaparece al bajar de dos. Si $J=0$ no hay cadena.

### 2.1. Solo faltan tamaños pequeños

Extendemos $c_i$ con ceros después de $J$. Los restos $R_i=D_i-c_i$ son no negativos, convexos y no crecientes. En efecto, hasta $J+1$ son $(D_i-b_i)^+$, convexos porque las $\beta_i$ no crecen y $b_i$ es lineal. Terminan en cero y se extienden con ceros. Para cada $j\ge2$ quedan por colocar
$$
 N_j=R_{j-1}-R_j
$$
partes de tamaño exacto $j$. La sucesión $N_j$ es no negativa y no creciente.

Sea $m=\lceil4\sqrt k\rceil$. Afirmamos $R_i=0$ para $i\ge m$. Basta considerar $i\le J$. Sea $f=\beta_i$ el número de restantes activas y $I$ la suma de sus tamaños fuera de $L$. Por intersecciones de pares y Cauchy,
$$
 I^2\le k(I+f^2),\qquad I\ge(i+1)f .
$$
Así $I\le2k$ y $f\le 2k/(i+1)\le i/8$. Como cada activa tiene al menos $|M|-1$ puntos fuera de $L$, las repeticiones dan
$$
 D_i\le k+\binom f2-if .
$$
En la primera rama de (2) esto basta para $D_i\le b_i$. En la segunda también basta cuando $f\ge2$, pues $if-\binom f2\ge15if/16\ge i+F+1$ para $k$ grande. Con $f=1$ basta $H\le(1-\epsilon)k$. En la tercera rama basta la misma cuenta cuando $f\ge2A$. Si $f<2A$, entonces $D_i\le2A H=o(k)$ y $b_i=k-o(k)$. Se prueba la afirmación. En particular $N_j=0$ para $j>m$.

## 3. Si se llenaría el primer piso

Primero decidimos si aplazar algunos comienzos. Solo lo hacemos cuando
$$
 d=o(k),\qquad \lim\sum_{v=0}^r h_v/k=1.
 \tag{3}
$$
En este caso hay al menos dos índices grandes por §2. Para cada uno elegimos una recta que realiza su máximo. La unión de las elegidas cubre $k-o(k)$ puntos fuera de $L$ por (1) y el recuento de intersecciones. Toda otra recta distinta de $L$ tiene $o(k)$ puntos fuera de $L$, pues corta a cada elegida a lo sumo una vez. Así, en cada índice grande la lista original comienza con $h_v,h_v-1,\ldots,h_v-F$. En los centros esto se sigue de que el segundo grupo es pequeño. Para la cadena ordinaria, si es grande, en sus niveles más altos aporta una sola restante. Sus primeros $F+1$ tamaños tampoco sufren truncación porque $b_J\to\infty$.

Elegimos dos índices grandes. Ponemos sus partes en los extremos. Esta elección puede incluir la cadena ordinaria. En los otros centros anteponemos $F$ ceros a la lista original, quitando otros tantos ceros del final. Hay suficientes. Una recta grande de otro índice obliga a tener al menos una cantidad proporcional a $k$ de grupos por ese centro, pues cada grupo la corta en a lo sumo un punto. Si la cadena ordinaria no es uno de los dos extremos, anteponemos también $F$ pisos sin esa parte, quitando $F$ pisos vacíos del final de su lista. Esto es posible por (2).

En los primeros $F$ pisos todos los demás centros llevan solo su peso propio. La suma de las dos alturas extremas iniciales es a lo sumo $k+d-1$. En efecto, con dos rayos se suman los tamaños exteriores de sus rectas menos dos y la intersección cuesta a lo sumo uno. Si una extrema es ordinaria y la recta correspondiente corta $L$, se puede perder una unidad en esa cuenta, pero entonces $d\ge1$.

Durante cada uno de los primeros $F$ pasos los dos extremos pierden una unidad. Esto permite **agregar una unidad en cualquier lugar entre ellos**, en una frontera entre partes. La masa total disminuye así en una unidad. Los cortes intermedios anteriores al lugar elegido se desplazan $w$ a la izquierda y los posteriores quedan fijos. La frontera elegida da ambos cortes, cada uno con su testigo permitido.

En el piso $F+1$ se dispone entonces de
$$
 k+d-1-h_{v_1}-h_{v_2}+F
 \ \ge\ \sum_{v\ne v_1,v_2} h_v
$$
unidades entre los dos extremos, además de los pesos propios centrales. Esto permite iniciar simultáneamente todas las listas aplazadas. Para verlo, distribuimos esas unidades por adelantado en los tramos junto a cada centro y en un tramo para la cadena si se aplazó. Las unidades iniciales se colocan donde corresponda en el primer piso. Las otras $F$ se agregan en los tramos de destino, una por paso. En el piso $F+1$ se fusionan las que corresponden a cada parte inicial con su centro o entre sí para la cadena ordinaria. Estas fusiones solo quitan cortes. Las unidades sobrantes quedan libres.

Fuera de (3) usamos todas las listas originales sin aplazar nada.

## 4. Capacidad en los demás pisos

Escribimos $a_s(v)$ para la altura del índice $v$ en el piso $s$ tras el posible aplazamiento, sin contar los pesos propios de los centros. En el índice cero es el tamaño de la parte ordinaria o cero. Afirmamos
$$
 \sum_{v=0}^r a_s(v)\le k+d-s . \tag{4}
$$

Basta descartar una sucesión de violaciones. Pasamos a una subsucesión con límite de $s/k$.

**Límite cero.** Fuera de (3) basta $a_s(v)\le h_v$ y (1) con los límites tomados. Bajo (3) ya tratamos los primeros $F+1$ pisos. Si $s>F+1$ y $s=o(k)$, los dos extremos elegidos han bajado cada uno en $s-1$ unidades, porque todos los demás grupos de su mismo índice son de tamaño $o(k)$ y, para una cadena ordinaria extrema, $b_J$ es de orden $k$. Por (1) la suma de alturas es a lo sumo $k+B-2(s-1)\le k-s$.

**Límite uno.** En los centros $a_s(v)\le k-s+F$ por las listas. Si $\lim d/k>0$ basta esta cota y $a_s(0)\le k-s+1$. Si $d=o(k)$ y hay por lo menos dos índices grandes, cada centro tiene una cantidad de grupos de orden $k$ por la separación de una recta grande ajena. Lo mismo ocurre si el único índice grande es el ordinario. En esos casos las alturas de todos los centros son cero cerca del final, aun con los aplazamientos. La cadena ordinaria cumple $a_s(0)\le k-s$ por (2).

Resta $d=o(k)$ sin índice ordinario grande y con menos de dos centros grandes. Usamos la tercera rama de (2) sin aplazamiento y $\theta<1$. Para cada centro con máximo $g_{\max}=h_v+1$,
$$
 z_i(v)\le k(1-i/g_{\max})\quad(1\le i<g_{\max}),\qquad
 a_s(v)\le (h_v+1)(k-s)/k.
$$
Así la suma de los centros es a lo sumo $(1-1/A)(k-s)$ para índices grandes de la sucesión. Por (2) la cadena mide a lo sumo $(k-s)/A$.

**Límite estrictamente entre cero y uno.** Tomamos además límites de cada $a_s(v)/k$. Si todos son cero, basta (4). Para cada límite positivo escribimos $g=a_s(v)$. En un centro hay una lista de rayos con tamaño mayor que $g$ y suma de tamaños al menos $s-F+g$, porque $z_g(v)\ge s-F$. En el índice ordinario hay una lista de restantes con $|M|>g$ que tiene al menos $s-F+g-1$ incidencias fuera de $L$, pues $D_{g-1}\ge s-F$ y cada una aporta $|M|-g$ a esa demanda y tiene al menos $|M|-1$ puntos exteriores.

Cada lista tiene cantidad acotada de rectas por el conteo de pares sobre $k$ puntos, y son disjuntas como listas. Entre todas se pierden solo $O(1)$ incidencias repetidas. Si hay al menos dos límites positivos, la suma de las alturas correspondientes es a lo sumo $k-2s+O(1)$. Esto deja margen de orden $k$ para los términos de límite cero. Si hay un solo límite positivo y ese índice usa dos o más rectas, las incidencias son al menos $s-F+2(g-1)$ y entonces $g\le(k-s)/2+O(1)$. También hay margen de orden $k$. Con una sola recta, $g\le k-s+O(1)$, suficiente si $\lim d/k>0$. Cuando $d=o(k)$ esa recta tiene como máximo $(1-\epsilon)k$ puntos fuera de $L$, de donde $g\le k-s-\epsilon k+O(1)$. Esto completa (4).

## 5. Franjas de unidades que persisten

Construimos los pisos con las partes de los centros y la cadena ordinaria, completándolos con unidades. Después del comienzo de §3 se usa la regla de MT. Ante una disminución de una parte en una unidad, la unidad liberada se deja a su derecha. Se borra la unidad liberada por la última parte que disminuye. Si la cadena desaparece al bajar de dos, se consideran liberadas sus dos unidades en ese lugar. Si ninguna parte disminuye se quita una unidad de las que ya estaban libres, posible por (4). Elegimos una de un extremo de su tramo de unidades. Cada corte nuevo tiene uno anterior en $[l,l+w]$, pues antes del borrado los cortes nuevos están una unidad a la izquierda de un extremo anterior y después del lugar del borrado no hubo disminuciones. En el lugar del borrado sirve también el extremo anterior. La regla es válida con cualquier peso de los centros.

Conservamos las unidades consecutivas de cada hueco entre estas partes, incluidos los dos tramos exteriores. Mantenemos un separador formal de ancho cero cuando desaparece la cadena ordinaria. Hay a lo sumo $r+2$ tramos por piso. En cada paso las unidades de un tramo que persisten al piso siguiente se trasladan juntas cero o $-w$. Las unidades entran y salen por los extremos, en cantidad total $O(1)$ por paso, porque $r$ es fijo.

La suma de las cantidades de unidades disponibles, antes de formar las partes faltantes, es
$$
 e+\sum_{j=2}^m j N_j . \tag{5}
$$
En efecto, la masa total de los pisos descontando los pesos propios de los centros es $dk+\binom k2$ en unidades. Cuenta los pares ordinarios salvo los internos de $L$. Los rayos aportan a las torres tantos incrementos unitarios como pares en sus grupos. Cada restante de tamaño $\ell$ cuenta $\binom\ell2$ pares y pide partes de tamaños $2,\ldots,\ell-1$, de suma $\binom\ell2-1$. La cadena ordinaria ya formada descuenta parte de esos pedidos. Así resulta (5).

Tomamos $T=\lfloor k^{3/4}\rfloor$ y partimos los pisos desde $F+1$ en franjas de $T$ pisos sucesivos. Descartamos para el relleno los primeros $F$ y la última franja si queda incompleta. En cada franja y en cada tramo conservamos solo las unidades presentes al comienzo que permanecen durante toda la franja. Forman un intervalo de posiciones consecutivas en cada uno de sus pisos, porque no se inserta ni se quita nada en su interior. Ese intervalo se traslada en cada paso cero o $-w$. En cada piso perdemos a lo sumo $O(T)$ unidades por las entradas y salidas de la franja. Contando los pisos descartados, el coste total de esta selección es $O(kT)=o(k^2)$.

## 6. Formar las partes faltantes

En uno de esos intervalos persistentes tomamos $j$ unidades consecutivas, con $2\le j\le m$. Podemos usarlas para colocar una parte de tamaño $j$ en los primeros $u$ pisos de la franja, con
$$
 1\le u\le T-j+1 ,
$$
y después una parte de cada tamaño $j-1,j-2,\ldots,2$ en pisos sucesivos. Las demás unidades quedan sueltas y en el último piso todas quedan sueltas.

En efecto, la fusión inicial solo borra cortes. Al mantener el tamaño, la traslación del intervalo da los testigos de sus extremos. Para acortar en uno una parte, si la traslación es cero soltamos la unidad de la derecha. El corte nuevo tiene como testigo el antiguo extremo derecho, a distancia $w$. Si la traslación es $-w$ soltamos la unidad de la izquierda. El corte nuevo coincide con el antiguo extremo izquierdo. Si el antiguo extremo que se usa fuera un borde global, el nuevo corte sería también un borde global y no se exigiría testigo propio. El último paso, de dos a unidades, sigue la misma regla. Todos los demás cortes del intervalo conservan sus testigos por traslación. Fuera del intervalo no se pierde ningún testigo necesario. En efecto, un corte borrado en el piso anterior era interior al intervalo. Los cortes del piso siguiente fuera de él se apoyan fuera o en un extremo porque el intervalo se trasladó cero o $-w$. Podemos operar en tramos disjuntos, incluso adyacentes, conservando sus extremos comunes. Antes de la franja siguiente se vuelve a la composición de unidades en todos esos tramos.

Usamos esta operación por tamaños decrecientes desde $m$ hasta dos. Para cada $j$ descontamos de $N_j$ las partes ya producidas por los tamaños mayores. Llenamos las repeticiones de $j$ con intervalos de $j$ unidades, usando $u=T-j+1$ salvo, si hace falta, en el último intervalo de ese tamaño. La cantidad pendiente nunca es negativa. Antes de tratar $j$, cada intervalo de tamaño mayor había gastado una parte de cada tamaño hasta $j$. Entre $j$ y $j-1$ se agregan a lo sumo tantas operaciones como partes de tamaño $j$ quedaban. Basta $N_{j-1}\ge N_j$ para $j\ge3$.

Comprobamos que hay espacio. Cada intervalo de ancho $j$ ocupa $jT$ unidades sumadas en la franja. En los intervalos llenos la parte de ese tamaño por sí sola ya usa $j(T-j+1)$ unidades. Por tanto la suma de las áreas necesarias para los intervalos llenos es a lo sumo
$$
 \frac{T}{T-m}\sum_{j=2}^m jN_j=\sum_{j=2}^m jN_j+o(k^2)
$$
porque $m=o(T)$ y la suma es $O(k^2)$. Los intervalos parciales, a lo sumo uno por tamaño, cuestan juntos $O(Tm^2)=o(k^2)$. Vamos asignando anchos consecutivos en cada tramo persistente. Si el siguiente no cabe, pasamos al tramo siguiente. En cada tramo se pierde menos de $m$ de ancho, o sea menos de $mT$ de área. Como hay $O(k/T)$ tramos en total, esto cuesta $O(km)=o(k^2)$. Por (5), incluso después de todas las pérdidas queda margen $e-o(k^2)>0$. Así se pueden colocar todas las partes.

Se han realizado las listas completas de §1 y la ventana de ancho $w$. El ideal de las escaleras es puro y tiene la serie pedida. Esto contradice la sucesión de fallos. $\square$

## 7. Límites

Si se exigiera que todas las torres empezaran en su máximo, la unión de las rectas mayores solo daría (1). El término constante que proviene de sus intersecciones puede superar el espacio libre del primer piso. El comienzo de §3 usa dos partes que bajan a la vez y distribuye las unidades antes de las fusiones.

En las franjas hace falta que el coste $O(kT+Tm^2+km)$ sea despreciable frente a $e$. Con el valor de $m$ de §2 esto se cumple en el régimen cuadrático. La prueba no se extiende directamente al régimen $e$ de orden $k$. Tampoco se controlaron cantidades crecientes de centros ni centros fuera de una misma recta.

[Revisión independiente](REVISION_MT_COMPARABLE.md).
