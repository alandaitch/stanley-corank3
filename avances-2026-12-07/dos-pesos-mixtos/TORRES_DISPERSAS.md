# Varios centros fijos y un número subcuadrático de rectas restantes

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Enunciado

Fijemos $r\ge2$. Sean $r$ puntos de una recta $L$ de un matroide simple de rango tres, llamados centros. Sus pesos enteros positivos son arbitrarios. Los demás puntos son ordinarios y tienen peso entero positivo común $w$. Sean $d$ los ordinarios de $L$ y $k$ los puntos fuera de $L$. Llamamos restantes a las rectas que evitan a todos los centros. Sea $e$ su cantidad.

**Teorema asintótico.** En toda sucesión con $k\to\infty$ y $e=o(k^2)$ vale Stanley para el dual de la expansión desde cierto índice, independientemente de los pesos. No se pide una densidad mínima de puntos ni proporciones determinadas de tamaños de rayos.

La prueba es a mano. Usamos el balance de [MT](../../avances-2026-11-29/algoritmo-t/TEOREMA_MT.md) con [fondo común](../h-salto/MT_DENSO.md), la dispersión de [DOS_ASINTOTICO](DOS_ASINTOTICO.md) y las [corridas de DOS_RALO](DOS_RALO.md). Aquí se requieren partes de tamaño fijo que puede ser mayor que tres.

Supondremos una sucesión de fallos. Todos los pasos a subsucesiones conservan los fallos. Las constantes implícitas pueden depender de $r$.

## 2. Tamaños y pares

Sea $K$ el máximo número de ordinarios en una recta, incluida $L$. Vale $K\to\infty$. De lo contrario, en una subsucesión los pares entre los $k$ exteriores se cubrirían con $O(e+rk)=o(k^2)$ pares. Sea $t=k+d-K$. Tomamos una recta $M$ que logra $K$. Desde cada ordinario fuera de $M$ salen al menos $K-r$ pares hacia ella en rectas restantes. Si la recta por ese punto y un centro es distinta de $M$, corta a $M$ en a lo sumo un punto.

Sobre las restantes que tocan a un ordinario de $M$ y son distintas de $M$, sumamos las cantidades $y$ de puntos fuera de $M$. Se tiene
$$
 (K-r)t\le\sum y\le Kt,\qquad
 \sum y^2\le t(t-1)+Kt .
$$
Si $t=0$, $M\ne L$ y sirve [RECTA_TRANSVERSAL](RECTA_TRANSVERSAL.md) desde cierto índice. De otro modo Cauchy da
$$
 (K-r)^2t\le e(t+K).
$$
Si $K/\sqrt e$ no está acotado, pasamos al caso $K/\sqrt e\to\infty$, con la lectura directa de la desigualdad cuando $e=0$. Se obtiene $t=o(K)$ y $Kt=O(e)$. No puede ser $M=L$, pues entonces $t=k$, $K\gg k$ y $e=o(k^2)$. Por RECTA_TRANSVERSAL tampoco puede ser $M\ne L$. Por tanto
$$
 x=\sqrt e\to\infty,\qquad K=O(x),\qquad x=o(k),\qquad k=O(x^2).
$$
La última cota sale de $\binom k2\le e\binom K2+rkK$.

En la rama que necesitará recuperar desplazamientos podemos suponer que $K\ge\alpha x$ desde cierto índice, con $\alpha>0$. En efecto, si $K=o(x)$ todas las listas de §3 tienen juntas $o(x)$ pedidos y el coste que allí llamamos $C$ es $o(e)$. Trabajamos por subsucesiones con $K/x$ convergente.

Cuando $K\ge\alpha x$, hay al menos $\alpha' e$ restantes de tamaño al menos $\alpha' k/x$ para alguna constante fija $\alpha'>0$. En efecto, $\sum y\ge (\alpha-o(1))xk$ y $\sum y^2=O(k^2)$ porque $t\sim k$. Los términos menores que $\alpha k/(4x)$ no cubren ni la mitad de la primera cota. Aplicamos Cauchy a los demás. En particular, para cualquier número fijo de niveles iniciales hay al menos $\alpha'e$ rectas que contribuyen a cada diferencia de demandas. La misma $\alpha'$ sirve para todos los límites fijos, aunque cambie el índice desde el que vale la afirmación.

## 3. Las torres y la primera cadena

Cada centro $v$ tiene rayos de tamaños $g$ fuera de $L$ con suma $k$. Usamos la torre no creciente de MT. Sus valores $j_s(v)$ recorren en $1\le s\le k$ el multiconjunto de los intervalos enteros $0,\ldots,g-1$. Baja una unidad exactamente en los pasos $s\to s+1$ indicados por los pedidos positivos
$$
 z_i(v)=\sum_g(g-i)^+,\qquad i\ge1 .
$$
Las demandas ordinarias son $D_i=\sum_{F\text{ restante}}(|F|-1-i)^+$ con $\beta_i=D_i-D_{i+1}$. El último nivel positivo es $J\le K-2$, o usamos $J=0$. Cada restante tiene a lo sumo un punto de $L$. Tenemos por intersecciones, para $1\le i\le J$,
$$
 D_i-k\le\binom{\beta_i}2-i\beta_i. \tag{1}
$$

El tablero tiene $d$ filas de largo $k$, posiblemente ninguna, y una de cada largo menor positivo. Su área es $dk+\binom k2$. Los pedidos de las torres suman los pares exteriores sobre sus rayos. Queda, antes de contar desplazamientos, el margen $e$ sobre la demanda ponderada $2D_1+D_2+\cdots+D_J$, por MT. Para $J=0$ esta demanda es cero. Asignamos las menores filas suficientes a los pedidos de las torres en orden creciente amplio.

**Filas de arriba.** En cualquier intervalo de longitud $O(x)$ inmediatamente debajo de $k$ los pedidos de cada centro tienen separaciones que tienden a infinito. En efecto $z_i-z_{i+1}\ge z_i/K$ para esa familia y $(k-O(x))/K\to\infty$. Además $k-z_1\ge k/K\to\infty$. Como hay $O(x)$ pedidos en total, cualquier bloque de filas consecutivas asignadas que toque esa zona empieza en $k-O(x)$. Si el bloque mide $l$, los pedidos en él están entre sus extremos, pues la fila anterior al bloque está libre. Por tanto $l\le r+o(l)$ con el segundo término acotado por $rl$ dividido por la separación mínima. En particular $l\le2r$. No se alcanza $k$ incluso haciendo la asignación primero en los enteros positivos.

Escribimos $f_0,f_1,\ldots$ para las filas restantes en sentido decreciente amplio. Hay al menos $J+1$ filas porque $k/x\to\infty$. Para $0\le i\le J$,
$$
 k-f_i=O(i+1),\qquad f_{i-1}-f_i=O(1)\quad (i\ge1).
$$
Primero todas esas filas están en $k-O(x)$ por el número total de huecos. Luego usamos los bloques acotados. En particular, si falta el largo $k$ se empieza en $k-1$.

Tomamos $b$ igual al mayor $i\ge1$ con $D_i\ge f_i$, o cero. La primera cadena paga $f_i$ en cada nivel $1\le i\le b$. Para $b>0$ usa las filas de cero a $b$. Cuando $i\le b$ tenemos $\beta_i\ge\beta_b\ge f_b/K\to\infty$, por lo que todos esos pagos caben en las demandas. En los niveles siguientes paga $D_i$ pidiendo las menores filas suficientes, con el primer pago duplicado si $b=0$. Para $J=0$ no se forma cadena. Las ofertas por índice prueban la factibilidad de estas salidas. Las etiquetas decrecen estrictamente salvo empates en $k$.

Sea $C$ el desplazamiento de los pedidos de las torres y de estas salidas iniciales juntos. Los retiros de $f_0,\ldots,f_b$ para $b>0$ son superiores a las filas que bastan para las salidas, o iguales en caso de copias de $k$. Por eso no cambian el coste de asignar los pedidos juntos. Aplicamos el argumento de intercambio de DOS_RALO, §3. Tenemos $C=O(x^2)$ porque hay $O(x)$ pedidos y cada uno se desplaza en $O(x)$ lugares como máximo. Si $K=o(x)$ la misma cuenta da $C=o(e)$.

Pasamos a $C/e\to z\ge0$. Las pérdidas regulares de esta primera ronda son a lo sumo $f_0-f_1=O(1)$ si hay prefijo, y cero en otro caso. Cuando $z\ge1$, podremos reducir las demandas de una cantidad fija de niveles iniciales en $O(e)$ cada una. En efecto $K\ge\alpha x$ en esta rama y §2 da $D_i=\Omega(kx)$ para $i$ fijo. Como $k/x\to\infty$, esos pagos iniciales no cambian. Denotamos por $\nu_i$ las demandas iniciales, con o sin reducción, y por $B$ el ahorro ponderado. El margen de la continuación es
$$
 e-C+B-O(1). \tag{2}
$$

## 4. Dispersión con pocas copias máximas

Supondremos que al reducir se mantiene $\nu_{i-1}-\nu_i\ge\alpha'e/2$ para los índices $i\ge2$ con alguna de las dos demandas modificadas. Las demás diferencias son las originales. Si (2) supera $\eta e$ para alguna constante $\eta>0$, la continuación se resuelve con el algoritmo de [DOS_ASINTOTICO, §§3 y 4](DOS_ASINTOTICO.md). Justificamos las diferencias respecto de aquella prueba.

**Vida.** Usamos los créditos $i-1$ para $i\ge2$ desde la segunda ronda. Para un nivel $i\ge2$ que sigue positivo y con las dos demandas originales, sea $v=\beta_i$. Tras el pago $f_i$ está todavía activo, por tanto $v\ge f_i/K\to\infty$ uniformemente. Sean $l$ sus pagos posteriores menores que $k$ antes de la ronda considerada. Por el conteo de filas de DOS_ASINTOTICO y (1),
$$
 l+(i+1)\binom l2 < D_i-f_i
 \le v^2/2-iv+O(i+1).
$$
Esto implica $i\le v/2+O(1)$ y $l\le v/\sqrt{i+1}+O(1)$. Antes del examen actual la diferencia de restos hacia el nivel anterior es al menos
$$
 v-O(1)-l-(i-1)+d_i ,
$$
con $d_i$ el crédito no gastado. El primer $O(1)$ corresponde a $f_{i-1}-f_i$. Para $i$ acotado se obtiene una diferencia que supera $d_i+1$ desde cierto índice. Si $i\to\infty$ se obtiene al menos $v/2-o(v)+d_i$, en particular $i/2+d_i$. Estas conclusiones son uniformes por subsucesiones. Si alguna demanda está modificada, $i$ es acotado. Partimos de diferencia al menos $\alpha'e/2$ y $l=O(\sqrt{D_i})=O(x^{3/2})$ por la primera desigualdad con el resto modificado. Así todos los pagos son válidos. Para índices $i\ge\epsilon x$ con $\epsilon>0$ fijo, las diferencias de restos son $\Omega_\epsilon(x)$.

**Costes.** Las filas de largo menor que $k$ no se repiten. Solo se requieren $O(x)$ huecos, reservas y copias máximas. Por tanto el coste regular es $O(x^{3/2})$ con la recurrencia convexa y los saltos estrictos de DOS_ASINTOTICO, §3. Para los saltos usamos $\sqrt{D_1}=O(x^{3/2})$. La cuenta de dispersión de su §4 usa que hay $O(x^2)$ filas, que sigue valiendo aquí. Para más detalle, si se concentrasen $\Omega(x)$ salidas posteriores en un intervalo de largo $O(x)$, conservamos $\Omega(x)$ con índices $i\ge\epsilon x$ y distintos números $m_i$ de rondas regulares. Hay solo $O(x)$ rondas hasta esos pagos. De nuevo tenemos
$$
 D_i=A_{m_i}-i m_i+w_i+O(x),
$$
donde $A_m$ suma las $m$ filas máximas al comienzo de cada ronda y $w_i$ es el pedido de salida. Los índices considerados no fueron modificados. En la primera ronda también se retiraron juntas las filas de cero a $i$ y la etiqueta fue $f_i$. Para los errores de empates se usan como máximo $d=O(x)$ copias. Los pares a distancia fija y caída fija de $m_i$ dan la contradicción de (4) de DOS_ASINTOTICO por las diferencias no crecientes de $D_i$. Esto deja coste $o(e)$ en las salidas posteriores.

En un primer fallo quedarían $O(x)$ filas de largo $O(x)$ por [PT, §3](PAREJAS_TARDIAS.md). Si siguiesen activos $\Omega(x)$ niveles, las diferencias de restos probadas arriba implicarían demanda $\Omega(x^3)$, imposible por la identidad de margen. Con $o(x)$ niveles el área libre es $o(e)$ y no cabe un fallo con margen de al menos $\eta e$.

## 5. Pila y unidades persistentes

El área y las filas suficientes dan la capacidad de [MT, §1](../../avances-2026-11-29/algoritmo-t/TEOREMA_MT.md) para las demandas modificadas. En cada piso $s$ usamos las $r$ partes de centro $a_v+w j_s(v)$ y las partes de las cadenas ordinarias activas. Una cadena ordinaria da una parte de tamaño $w$ por uno más el número de etiquetas al menos $s$. Las filas sostienen cada primera etiqueta dos veces. Se completa con unidades de tamaño $w$ hasta la masa requerida. La capacidad se verifica contando las filas de longitud al menos $s$, antes de las reservas, que son $d+k-s$. Cada pedido real de las torres o de las cadenas usa una de esas filas si alcanza $s$. Hay al menos dos partes por los centros, incluso con $d=0$.

Cada parte que pierde $w$ se acorta en $w$ y deja una unidad a la derecha, salvo la última afectada que solo se acorta. Cuando no hay pérdida se borra una unidad. Esto es posible por la capacidad del piso siguiente. Una cadena ordinaria que se reduce a una unidad deja de ser activa. Estas transiciones cumplen la ventana de MT. Cada corte de llegada $l$ tiene testigo en $l$ o $l+w$ del piso anterior. Esta precisión importa porque los pesos de los centros no tienen que ser múltiplos de $w$.

Consideramos especiales las torres y la primera cadena ordinaria, si la hay. Como en DOS_RALO, §5, marcamos las unidades que crean al acortarse, incluida la unidad residual cuando muere la cadena. Por cada parte especial forman una corrida, posiblemente vacía. En pasos sin pérdida, si solo quedan unidades marcadas, borramos una de un extremo de una corrida. Las unidades persistentes se mueven cero o $w$ hacia la izquierda y permanecen consecutivas dentro de su corrida. En un paso se agregan como máximo dos unidades por corrida. Se quita a lo sumo una.

Numeramos los pedidos que entran en el cálculo de $C$ por su valor. Sea $r_s$ el número de esos pedidos de valor $s$. Ponemos $b_1'=0$ y
$$
 b_{s+1}'=(b_s'+r_s-1)^+\quad(1\le s<k).
$$
Se tiene $\sum_{s=1}^k b_s'=C$ por la asignación creciente, pues antes de $k$ hay exactamente una fila original de cada longitud. Para una torre, cada uno de sus pedidos indica una pérdida real. Para la primera cadena ordinaria las salidas cuentan pérdidas reales con la multiplicidad de la primera si corresponde. Los pagos regulares menores que $k$ pueden crear unidades adicionales. Por tanto en cada piso hay al menos $b_s'$ unidades marcadas. Los pisos con $b_s'>0$ son $O(x)$ porque cada uno contiene una posición ocupada por los pedidos o la posición $k$. Además $b_s'=O(x)$.

## 6. Rectángulos de unidades

Fijamos un entero $a\ge2$ independiente de $x$ y usamos $T=\lfloor\sqrt x\rfloor$ pisos por bloque. Desde cierto índice $T>a$. Dividimos los $k$ pisos en bloques consecutivos de $T$ y omitimos el fragmento final si hay uno. En un bloque completo podemos usar rectángulos formados por las mismas $a$ unidades consecutivas durante todos los pisos del bloque. Los rectángulos serán disjuntos en unidades.

**Capacidad.** Se pueden tomar rectángulos de área total al menos $C-o(e)$. En el primer piso de un bloque contamos por corrida las unidades que duran todo el bloque. Son consecutivas porque solo se quitan unidades en los bordes. En cualquier piso $s$ del bloque hay a lo sumo $O_r(T)$ unidades marcadas que no son persistentes durante el bloque. Al agrupar las persistentes en paquetes de $a$ por corrida se pierden menos de $a$ unidades por corrida. Se dispone entonces, en cada piso $s$ del bloque, de al menos $b_s'-O_r(T+a)$ unidades dentro de los rectángulos escogidos. Sumamos esa desigualdad solo sobre los $O(x)$ pisos con $b_s'>0$. El fragmento final omitido cuesta a lo sumo $O(xT)$ por la cota individual de $b_s'$. El error total es $o(e)$.

**Ventana.** En cada rectángulo seleccionado formamos una parte de $a$ unidades en los primeros $T-a+2$ pisos. Luego la acortamos en una unidad en cada paso hasta una parte de dos unidades en el último piso. Conservamos su posición relativa dentro del rectángulo mientras no se acorta. Para un acortamiento, si las unidades se mueven $w$ a la izquierda, soltamos una unidad por la izquierda. Si se quedan fijas, la soltamos por la derecha. El único corte que reaparece tiene como testigo el comienzo anterior en el primer caso y el fin anterior en el segundo.

Comprobamos también los demás cortes. Empezar una fusión solo elimina exigencias del piso nuevo. En el piso anterior, una parte fusionada de tamaño $u w$ con inicio $y$ eliminó las posiciones $y+w,\ldots,y+(u-1)w$. Si un corte nuevo $l$ pierde un testigo en esa lista, entonces $l$ o $l+w$ estaba en ella. Si el otro candidato es un extremo de la parte fusionada, sigue disponible. Los dos candidatos de un corte propio nuevo son interiores a la masa previa. Si ambos estaban dentro de la lista, $l$ está entre $y+w$ y $y+(u-2)w$, en pasos de $w$. Todos esos cortes siguen eliminados en el piso nuevo, por el movimiento y la elección del lado que se suelta. Al terminar un bloque las partes que cesan miden dos unidades y el caso de dos testigos interiores eliminados es imposible. Dos fusiones vecinas mantienen su extremo común. Esto demuestra la ventana simultánea aun con pesos de centro arbitrarios.

Cada rectángulo aporta al nivel $i$, para $1\le i<a$, exactamente $T-i+1$ pagos. Su coste ponderado es
$$
 W=2T+\sum_{i=2}^{a-1}(T-i+1)
   =aT-(a-1)(a-2)/2.
$$

## 7. Elección de las rebajas

Si $z<1$ sirve (2) sin rebajas. Si $z\ge1$, tenemos $K\ge\alpha x$ en esta subsucesión. Usamos $\alpha'$ de §2 y elegimos $a$ fijo con $a>4(z+1)/\alpha'$. Antes de construir las cadenas fijamos
$$
 m=\left\lfloor\frac{(z-1/2)e}{W}\right\rfloor,\qquad
 \delta_i=m(T-i+1)\quad(1\le i<a),\qquad
 \delta_i=0\quad(i\ge a).
$$
Ponemos $\nu_i=D_i-\delta_i$. Estos niveles existen por §2 y la mayor rebaja es menor que $\alpha'e/2$ desde cierto índice. El primer prefijo y $C$ quedan intactos. Cada diferencia afectada sigue siendo al menos $\alpha'e/2$. La ganancia ponderada es $B=mW=(z-1/2+o(1))e$. Por (2) queda un margen de al menos $e/3$ desde cierto índice. Aplicamos §4 y construimos las cadenas.

Ahora §6 garantiza suficientes rectángulos para restituir esas demandas. En efecto
$$
 maT=(z-1/2+o(1))e<C-o(e)
$$
en el sentido de que hay una diferencia de orden $e$ frente a la capacidad demostrada. Tomamos exactamente $m$ rectángulos. El número total de partes ordinarias de al menos $(i+1)w$ vuelve a ser $D_i$ en cada nivel. Las torres y los espesores no cambian. Por [el balance de MT con fondo común](../h-salto/MT_DENSO.md) se obtiene la serie requerida. Las ventanas y las dos partes por piso aseguran el ideal puro. Esto contradice la sucesión de fallos. $\square$

## 8. Límites

Con solo parejas el ahorro está limitado por dos veces la primera diferencia de demandas. El desplazamiento de muchas familias puede superar ese presupuesto. Los rectángulos permiten escoger un tamaño fijo mayor y dejar una diferencia positiva en los niveles iniciales. Si $k$ es comparable a $\sqrt e$, la cuenta de §2 no garantiza que las restantes que cruzan una recta grande tengan tamaños que tiendan a infinito. Tampoco se tiene la separación creciente de los pedidos cerca de $k$. No se resuelve ese régimen con esta estimación.

[Revisión independiente](REVISION_TORRES_DISPERSAS.md).
