# Dos pesos excepcionales con muchas rectas

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

Consideremos una sucesión de espacios lineales simples de rango tres con dos puntos marcados $p_1,p_2$. Denotamos por W la cantidad de puntos, por b la cantidad de rectas, por K el tamaño máximo de una recta y por $u=\sqrt b$. Suponemos
$$W\to\infty,\qquad W/b\to0,\qquad K=O(u).$$
Sea $L=p_1p_2$, con $u_0$ puntos no marcados sobre L y k puntos fuera de L. Para $v=1,2$ los rayos de $p_v$ distintos de L tienen tamaños $g_i(v)$ contando sólo los puntos fuera de L. Sea $h_v=\max_i g_i(v)-1$. Llamamos remanentes a las rectas distintas de L que evitan ambos marcados. Sea $H=J+2$ su longitud máxima. Hay $e=b-O(W)\sim b$ remanentes.

**Proposición.** Si
$$\limsup\frac{h_1h_2+J(h_1+h_2)}b<1,\tag{1}$$
a partir de cierto índice se cumple Stanley con pesos enteros positivos arbitrarios en los dos marcados y cualquier peso común entero positivo en el resto.

En particular basta $\limsup K/\sqrt b<1/\sqrt3$. Esto cubre toda sucesión con $K=o(\sqrt b)$ y $W\to\infty$ aun sin pedir $W/b\to0$ por separado, pues $W(W-1)\le bK^2$. La condición (1) también permite que uno de los tres parámetros sea de orden u si los otros dos son $o(u)$.

Usamos [MT](../../avances-2026-11-29/algoritmo-t/TEOREMA_MT.md), su [extensión al fondo común](MT_DENSO.md#1-el-fondo-común-en-el-criterio-mt), [RY](../../avances-2026-11-29/rayos/RESULTADO.md) y el [presupuesto diferido](RESULTADO.md#2-presupuesto-después-de-varias-rondas). Todos los controles siguientes son para fondo unitario.

## 1. Desambiguación de los saltos

Escribimos $z_c(v)=\sum_i(g_i(v)-c)^+$ para $1\le c\le h_v$ y $j_s(v)=\#\{c:z_c(v)\ge s\}$. Si $J=0$, no hay demandas. En este caso (M2) vale incluso sin desambiguar los saltos. En efecto,
$$z_c(v)\le k(1-c/(h_v+1)),\qquad j_s(v)\le(h_v+1)(k-s)/k.$$
Los dos rayos mayores de los respectivos marcados se cruzan en a lo sumo un punto. Luego $h_1+h_2+2\le k+1$, lo que da $j_s(1)+j_s(2)<k-s+1$ para $1\le s\le k$. Por integridad, queda capacidad no negativa.

Supongamos $J\ge1$ y pongamos $h=h_1+h_2$. La unión de los dos rayos mayores y una remanente de tamaño H, contada fuera de L, da $k\ge h+J$. En efecto, antes de las intersecciones hay al menos $(h_1+1)+(h_2+1)+(H-1)$ puntos contados con multiplicidad y se pierde a lo sumo uno por cada par de rectas.
Cada centro tiene al menos $H-1$ rayos fuera de L, pues éstos separan los puntos de esa remanente fuera de L. En particular los saltos son a lo sumo $M=k-J-1$.

Tomamos los h saltos de las dos torres con multiplicidad y los colocamos, en orden creciente, en la primera posición libre mayor o igual a su valor. Por ahora permitimos cualquier entero positivo como posición. El desplazamiento total es a lo sumo $h_1h_2$. Para verlo, dejemos fijos los saltos de la primera torre y asignemos al salto de valor z de la segunda la posición número z entre los enteros positivos restantes, contando desde uno. Es una asignación admisible con desplazamiento individual a lo sumo $h_1$. El algoritmo creciente minimiza la suma por intercambio.

Veamos que la mayor posición tomada es a lo sumo $k-J$. Para cualquier entero $x\in[1,M]$, sea $n_x$ la cantidad de saltos originales en $[x,M]$. Si hay saltos, la mayor posición asignada es $\max_{1\le x\le M,\ n_x>0}(x+n_x-1)$, por la recurrencia de la regla creciente.
En una torre los saltos leídos desde abajo comienzan por un bloque $1,\ldots,d$, posiblemente vacío, y fuera de ese bloque están separados por al menos dos. Esto se sigue de $z_c-z_{c+1}=\#\{i:g_i>c\}$, tomando d igual a la diferencia entre el mayor y el segundo tamaño, con segundo tamaño cero si falta.

- Si una de las torres contiene $1,\ldots,x-1$, entonces $n_x\le h-x+1$ y $x+n_x-1\le h\le k-J$.
- Si no, en $[x,M]$ cada torre tiene separación al menos dos. Luego $n_x\le 2\lceil(M-x+1)/2\rceil\le M-x+2$ y $x+n_x-1\le M+1=k-J$.

Así las posiciones obtenidas forman un conjunto Z de huecos en $[1,k-1]$. El tablero tiene $u_0$ filas de longitud k y una de cada longitud menor salvo Z. Su holgura $e^*$ es al menos $e-h_1h_2$ por la identidad de área de MT. Como en [MT_DENSO](MT_DENSO.md), el conteo de pares y la comparación con la capacidad real son válidos incluso si $u_0=0$. En esa variante mantenemos k como parámetro de las ofertas de T, con cero filas de tamaño k.

## 2. Las primeras ofertas

Escribimos $f_i$ para las filas en orden decreciente, con índice desde cero. Si $u_0\ge2$, hay al menos $u_0+J-1\ge J+1$ filas de tamaño mayor que $k-J$. Por lo tanto $f_J\ge k-J$.

Si $u_0\le1$, afirmamos que
$$k-h-J=\Omega(u).\tag{2}$$
Si no, podríamos pasar a una subsucesión con $k=h+J+o(u)$. Entonces $W=O(u)$ y las tres rectas usadas al comienzo cubren todos salvo $o(u)$ puntos, por el mismo conteo de intersecciones. Partamos sus puntos en tres conjuntos disjuntos, asignando cada intersección a una de ellas. Los tamaños son $h_1+O(1),h_2+O(1),J+O(1)$. Cada recta distinta de esas tres se cuenta mediante un par entre grupos diferentes o un par con algún punto no cubierto. Esto da $b\le h_1h_2+J(h_1+h_2)+o(u^2)$, en contradicción con (1).

En este caso $f_J\ge k-J-6$. Justificamos el costo constante. En los seis enteros $[M-5,M]$, cada torre aporta a lo sumo tres saltos originales porque $M-5>\max(h_1,h_2)$ por (2), y allí hay separación por dos. No pueden aportar dos o más saltos ambas a la vez. En efecto, de hacerlo, en cada torre $z_2\ge M-5$ y $z_1-z_2\le5$. En cada centro la unión de sus rayos con al menos dos puntos fuera de L consta entonces de a lo sumo cinco rayos y contiene al menos $M-5$ puntos exteriores. Las dos uniones se cortan en a lo sumo 25 puntos y cada una corta a la remanente máxima en a lo sumo cinco. Se obtendría $k\ge 2M+J-O(1)$, imposible pues $k-J\to\infty$. Por lo tanto esos seis enteros reciben a lo sumo cuatro saltos originales.

De las posiciones originales menores que $M-5$, a lo sumo un salto se desplaza hasta $M-5$ o más. Para comprobarlo se repite la cuenta de $n_x$ en $[x,M-6]$. En el caso del bloque inicial se usa $h\le M-6$ por (2), y en el de separación se obtiene máximo asignado a lo sumo $M-5$. En total hay a lo sumo cinco huecos finales en $[k-J-6,k-1]$. Sus $J+6$ enteros dejan al menos $J+1$ filas. Esto prueba la cota.

En todos los casos la primera ronda existe y sus ofertas $U_i=\min(k,f_J+J-i)$ cumplen $U_i\ge k-i-6$. Su desperdicio regular es $O(u)$. En efecto, el desperdicio por fila es a lo sumo el número de huecos entre ella y $f_J$ por RY, Lema 6. Hay a lo sumo cinco en el caso $u_0\le1$ y ninguno en el otro.

## 3. Descenso y salidas de T

Sean $E_i=\sum_{F\ {\rm remanente}}(|F|-1-i)^+$ y $\beta_i=E_i-E_{i+1}$. Como cada remanente corta L en a lo sumo un punto,
$$E_i-k\le\binom{\beta_i}2-i\beta_i.$$
Para $u_0\ge2$ se aplica la demostración de RY, Lema 8, pues $U_i\ge k-i$. Mostramos cómo compensar las seis unidades posibles de defecto cuando $u_0\le1$.

Si el nivel $i\ge2$ sigue con demanda positiva en alguna ronda posterior, $E_i>U_i\ge k-i-6$. En este caso $\beta_i\ge3$ para u grande. En efecto, una sola remanente no basta por (2) y $E_i\le H-1-i$ si $\beta_i=1$. Si son dos, la suma de sus longitudes es a lo sumo $k+u_0+1$. Se sigue
$$k-i-6<E_i\le k+u_0-1-2i.$$
Por tanto $i$ está acotado y las dos rectas cubren todos salvo $O(1)$ puntos fuera de L. En cada centro, el exceso $\sum_j(g_j-2)^+$ es $O(1)$ porque cada rayo contiene a lo sumo dos de los puntos cubiertos por esas rectas. Así todos los saltos de índice $c\ge2$ son $O(1)$ y, tras asignarlos, siguen siendo $O(1)$ por ser distintos dentro de cada torre. Sólo quedan dos huecos posibles cerca del tope. Por (2), esto da $f_J\ge k-J-(3-u_0)$, contando las $u_0$ copias de k. Luego
$$U_i\ge k-i-3+u_0\ge k+u_0-1-2i\ge E_i,$$
contradicción.

Con $v=\beta_i\ge3$, sea c la cantidad de rondas previas, posteriores a la primera, en que la oferta de i fue menor que k. Como en RY, Lema 8, esas rondas pagaron en total al menos $c+(i+1)\binom c2$. La demanda todavía positiva implica
$$c+(i+1)\binom c2<\binom v2-i(v-1)+6.$$
En $c=v-1$ la diferencia entre el lado izquierdo y el derecho es $i\binom v2-6\ge0$. Por tanto $c\le v-2$. Incluyendo la primera ronda, la diferencia entre los niveles $i-1$ e i bajó a lo sumo $v-1<\beta_{i-1}$. Esto mantiene el descenso estricto donde se requiere. Las salidas encuentran filas suficientes por la prueba de RY, Proposición 9. Este argumento condiciona el descenso sólo a que haya filas al comenzar la ronda.

## 4. Presupuesto

Si la primera ronda no termina el algoritmo, su costo es a lo sumo
$$V_1\le Jh+O(u).$$
En efecto, la parte regular ya fue acotada y cada salida cuesta a lo sumo h en promedio por el argumento de pedidos en orden creciente de [RALO_GENERAL](RALO_GENERAL.md#1-tablero-y-dos-cotas-del-primer-desperdicio). Por (1), $e^*-V_1=\Omega(u^2)$.

Suponiendo una sucesión de fallas, extraigamos una subsucesión con $W/u$ acotado o con $W/u\to\infty$.

**Caso acotado.** El prefijo $P$ de la primera ronda es $o(u)$. En efecto, para $i\ge\eta u$ y $\eta>0$ fijo, se tiene $\beta_i=O_\eta(1)$ contando pares. Si $\beta_i\ge2$, la cota de incidencias da $E_i<k-i-6$ para u grande. Si $\beta_i=1$ y $u_0\le1$ sirve (2). Si $\beta_i=1$ y $u_0\ge2$, la única recta aporta a lo sumo $k-i$ mientras que $f_J\ge k-J+1$ y la oferta para $i\ge1$ supera $k-i$.

En una eventual primera falla quedan a lo sumo P filas libres y su área es $O(Pk)=o(u^2)$. Tras la primera ronda cada hueco o reserva inicial recibe a lo sumo P cargos posteriores, y cada reserva posterior a lo sumo P, como en el [presupuesto diferido](RESULTADO.md#2-presupuesto-después-de-varias-rondas). Hay $O(u)$ obstáculos entre todos. Los términos de diferencia de las dos primeras ofertas suman $O(k)=O(u)$ porque hay $O(u)$ filas y cada ronda regular consume al menos dos. Así el desperdicio acumulado más el área libre es menor que $e^*$, imposible por la identidad de área. Esta prueba admite incluso $k=h+J$ cuando $u_0\ge2$, pues no presupone que las filas de longitud k se hayan agotado.

**Caso $W/u\to\infty$.** Tenemos $k\sim W$ y (N1). Aplicamos cinco rondas como en [RALO_GENERAL, apartado 4](RALO_GENERAL.md). Hay filas suficientes porque las rondas retiran $O(u)$ filas y las ofertas superan $W/2$ para u grande. Salvo terminación previa, quedan $P=o(u)$ niveles. En efecto, la desigualdad $I^2\le W(F^2+I)$ para las incidencias I de $F=\beta_i$ rectas remanentes y la cota $F\le I/(\eta u)$ en $i\ge\eta u$ implican $E_i\le I\le2W$ para u grande. Cada nivel que sigue activo pagó más de $5W/2$.

Las rondas segunda a quinta cuestan $o(u^2)$. La separación de los pedidos es al menos $W/(2K)-5\to\infty$ en esas rondas y también en la franja superior de longitud $O(u)$ de la primera, por $E_i\le K\beta_i$. Cada obstáculo recibe $o(u)$ cargos de salida en esas cuatro rondas. En la misma franja superior hay $o(u)$ reservas y $o(u)$ huecos. Para estos últimos, cada desplazamiento es a lo sumo h por la regla creciente y cada torre tiene separación al menos $W/(2K)$ en la franja ampliada por h, pues $z_i\le K(z_i-z_{i+1})$. Por el Lema 6 de RY cada fila regular posterior a la primera cuesta $o(u)$.

Ahora vale el argumento del presupuesto diferido con $C=5$, $h$ huecos y la holgura $e^*$. Las estimaciones del apartado 3 reemplazan el uso de (N2) en el control del descenso. Que no haya ninguna fila k cuando $u_0=0$ sólo vuelve inmediata la ausencia de filas máximas en una hipotética falla, y no altera los cargos ni la cota de rondas. Como $\sqrt{E_1}=O(u^{3/2})$ y $P=o(u)$, el costo es a lo sumo $V_1+o(u^2)<e^*$, contradicción.

Esto prueba que T construye las cadenas de MT, y el apartado 1 de MT_DENSO incorpora el peso común independiente. $\square$
