# Dos centros en todo tamaño suficientemente grande

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

**Teorema asintótico.** Existe $n_0$ tal que vale lo siguiente. En un matroide simple $N$ de rango tres hay dos puntos $p,q$ de pesos enteros positivos propios y otros $n\ge n_0$ puntos de peso entero positivo común. Entonces el vector $h$ del dual de la expansión es una O-sucesión pura.

No se impone una cota a las rectas ni un orden a los tres pesos. La prueba es a mano. No da un valor de $n_0$. No se obtiene el enunciado para dos centros en todo tamaño.

Usamos [DOS_RALO](DOS_RALO.md), [PAREJAS_TARDIAS](PAREJAS_TARDIAS.md), abreviada PT, y [RY](../../avances-2026-11-29/rayos/RESULTADO.md). El punto nuevo es que los pedidos de salida de las rondas posteriores a la primera no se pueden concentrar en intervalos cortos. La prueba de §4 compara dos diferencias de demandas a distancia fija.

Supongamos una sucesión de fallos con $n\to\infty$. Trabajamos por subsucesiones. Sean $Q=N-\{p,q\}$ y $e$ el número de restantes, las rectas de $N$ que evitan ambos centros. El caso de $Q$ colineal se resuelve por [CUBO](../h-salto/CUBO.md). Sean $K\ge M_*$ los dos mayores tamaños de recta de $Q$.

Se tiene $e\to\infty$. En otro caso tendríamos una subsucesión con $e$ acotado. Por DOS_RALO, §2, $e\ge(K-1)(M_*-1)-2M_*$, lo que acota $K$ porque $M_*\ge2$. Pero $\binom n2\le(e+2n+1)\binom K2$. Es imposible.

Ponemos $x=\sqrt e$. Por DOS_RALO podemos suponer $n\ge c_0 e$ para alguna constante $c_0>0$. Por PT la mayor restante mide más de $x/100$. Usamos exactamente $L_0,F,G,h,j,J,k=n-K,D_i,\beta_i,e'$ de DOS_RALO, §§2 y 3. En particular $M_*\le x+O(1)$.

Si $K/x\to\infty$ entonces $M_*=o(x)$ y $h+j+J=o(x)$. Los pedidos de las dos paredes se pueden truncar en $k$ con a lo sumo dos copias como en DOS_RALO, §2. El coste es a lo sumo $hj=o(e)$. Quedan más de $J+1$ copias de $k$. El lema de PT, §3, se aplica directamente al tablero ordinario. Los testigos de (N3) son $\beta_i$ por (1) de DOS_RALO. La demanda inicial es a lo sumo $e'M_*$ y quedan a lo sumo $h+j$ huecos. El coste suficiente del lema es $o(e)$, menor que el margen $e'-o(e)$. Si no hay demanda basta con las paredes. Así podemos suponer $K=O(x)$.

Las rectas por los centros contienen en total $O(nK)$ pares de $Q$ pues cada familia lo reparte en grupos. Por tanto
$$
 \binom n2\le e\binom{M_*}2+O(nK+K^2).
$$
Tenemos $n=\Theta(e)$ y $k=\Theta(e)$. Las ordinarias cubren $\Theta(e^2)$ pares, pues solo descartamos $O(nK+K^2)$. Para alguna constante $\epsilon>0$ hay $\Omega(e)$ ordinarias de tamaño al menos $\epsilon x$. De lo contrario las menores cubrirían a lo sumo $e'\epsilon^2 x^2/2$ pares y las otras $o(e^2)$, eligiendo $\epsilon$ suficientemente pequeño. En particular
$$
 D_1,D_2=\Theta(x^3).
$$

## 2. Primeras reservas

Conservamos los límites $a,b,c,\sigma$ de DOS_RALO, §2. En las dos listas de paredes pedimos las etiquetas reales de cada cadena, con la primera duplicada. Es la variante de PT, §5. Se usan $z_2,z_2,z_3,\ldots$ en vez de $z_1,z_2,\ldots$, omitiendo los valores nulos. La cadena queda vacía si $z_2=0$. La suma de pedidos solo disminuye. Llamamos $S\ge0$ a la disminución conjunta.

Las longitudes reservadas por estas dos listas son todas menores que $k$. En efecto, como $K=O(x)$ y $k=\Theta(x^2)$, el argumento de PT, §5, se aplica con $K$ en vez de $H$. Se piden a lo sumo $2K$ filas. Una familia con $z_i\ge k-2K$ tiene $z_i-z_{i+1}\ge z_i/K>20$ para índices suficientemente grandes de la sucesión. Ningún bloque de pedidos asignados a filas consecutivas puede tocar $k$.

Como en DOS_RALO, §2, pagamos $k$ en el prefijo de longitud $t$ dado por $D_i\ge k$ y reservamos las menores filas suficientes para $D_J,\ldots,D_{t+1}$. Hay $K\ge J+2$ copias de $k$ antes de esta primera ronda y $t\ge2$. Las tres listas, incluyendo las salidas pero excluyendo los pagos completos en $k$, tienen coste de desplazamiento $C$ con
$$
 C/e\to z\le\sigma=ab+ac+bc\le3 .
$$
En efecto, en la cuenta de (2) de DOS_RALO la duplicación superior en cada una de las dos primeras listas cuesta a lo sumo una unidad adicional por lista. Se pide el entero libre de índice igual al pedido, salvo la repetición del mayor, que usa el índice siguiente. La asignación creciente minimiza el coste.

Como en DOS_RALO, permitimos rebajar los niveles uno y dos en $\delta_1,\delta_2=O(e)$ sin cambiar esas reservas. Escribimos $\nu_i$ para las demandas iniciales resultantes. Supondremos que son estrictamente decrecientes mientras son positivas y cumplen (N3) de RY, Lema 23. La primera ronda no cambia porque $D_1,D_2$ son de orden $x^3$. El margen al acabarla es
$$
 M=e'+S-C+2\delta_1+\delta_2 .
$$

## 3. Continuación con crédito

**Criterio.** Si $M\ge\eta e$ para alguna constante $\eta>0$, el tablero se puede pagar desde cierto índice de la sucesión.

Usamos el algoritmo de [CREDITO_RAYOS, §2](CREDITO_RAYOS.md) dando a cada frontera $i\ge2$ que sobrevive un crédito inicial de $i-1$ en vez de $2i-2$. Al comenzar una ronda con $p'$ niveles activos se necesitan las $p'+1$ mayores filas $f_0,\ldots,f_{p'}$. Su falta es el único fallo que consideramos. Para el resto actual $\rho_i$ tomamos $q'$ igual al mayor índice con $\rho_i\ge f_i$, o cero. Si $q'>0$ usamos
$$
 u_{q'}=f_{q'},\qquad u_{i-1}=\min(f_{i-1},u_i+1+d_i)\quad(q'\ge i\ge2)
$$
con $d_i$ el saldo. Los niveles $1,\ldots,q'$ pagan $u_i$ y se retiran $f_0,\ldots,f_{q'}$. Se descuenta $(u_{i-1}-u_i-1)^+$ de cada saldo usado. Los niveles posteriores salen con sus restos positivos reservando las menores filas suficientes. Si sale el nivel uno paga en dos filas. Como siempre, se recortan los ceros terminales.

**Diferencias.** Recordamos la [prueba de vida](REVISION_CREDITO_VIDA.md). Si el nivel $i\ge2$ continúa positivo, sea $v$ su testigo de (N3). Cumple
$$
 \nu_{i-1}-\nu_i\ge v,\qquad \nu_i-k\le\binom v2-iv.
$$
Pagó $k$ en la primera ronda. Si hubo $l$ pagos posteriores menores que $k$ en ese nivel, entonces
$$
 l+(i+1)\binom l2<\nu_i-k\le\binom v2-iv.
$$
En efecto, en una ronda con $u_i<k$ hay a lo sumo $u_i+i$ filas. Si faltan $s$ de esos pagos, incluido el actual, se necesitan $(i+1)s$ filas. Sumando $u_i\ge(i+1)s-i$ se obtiene la cuenta. Resulta $v>2i$ y $l\le v-2i$ por la misma sustitución que en la prueba de vida. La primera ronda no alteró la diferencia entre esos dos niveles. Después se perdió a lo sumo $l+(i-1)-d_i$. Así
$$
 \rho_{i-1}-\rho_i\ge i+1+d_i . \tag{1}
$$
Esto rige incluso antes de comprobar la disponibilidad de filas. Justifica los pagos hacia atrás y la factibilidad de las salidas como en CREDITO_RAYOS. Las etiquetas de la ronda decrecen estrictamente salvo empates en $k$.

**Coste regular.** Hay a lo sumo $O(x)$ longitudes faltantes por huecos y reservas, incluyendo todas las salidas posteriores. Si una de ellas separa filas contiguas retiradas en un prefijo regular no vuelve a separarlas. Ponemos
$$
 G_i=\sum_{q'\ge i}(f_{i-1}-f_i-1)^+,\qquad G=\sum_i G_i=O(x)
$$
con las sumas sobre las rondas regulares de la continuación. Sea $V_i$ la suma de $f_i-u_i$ en las rondas con $q'\ge i$. La recurrencia de [flujo](REVISION_CREDITO_FLUJO.md) da
$$
 V_{i-1}\le (V_i+G_i-(i-1))^+,\qquad i\ge2 .
$$
Para verla, si hubo alguna pérdida en $i-1$ se gastó todo el crédito de esa frontera. Las rondas con $q'=i-1$ no pierden en ese pago. Los saltos estrictos entre $f_0,f_1$ se cuentan aparte. Hay a lo sumo $\sqrt{\nu_1}=O(x^{3/2})$ por la cuenta de PT, §3. Resta sumar $G_1+2V_1+\sum_{i\ge2}V_i$ como cota de desperdicio. Al iterar la recurrencia con igualdad se obtiene una función convexa de los $G_i$. Basta concentrar $G$ en una sola frontera. Tras bajar $r$ fronteras queda como máximo $(G-r(r+1)/2)^+$, pues cada crédito es al menos el correspondiente entre los $r$ menores. Resulta coste $O(G^{3/2}+G)=o(e)$ además de los saltos estrictos.

Cada salida posterior tiene desplazamiento individual $O(x)$ por el Lema 6 de RY. Hay $O(x)$ salidas. Por ahora esto da coste $O(e)$. En §4 se mejora a $o(e)$.

## 4. Dispersión de las salidas posteriores

La cuenta se hace hasta la terminación o un primer fallo. Llamamos pedido tardío al resto positivo con el que sale un nivel después de la primera ronda. La duplicación del primer nivel no afecta las estimaciones.

**Lema.** Para cada constante $B>0$, la cantidad máxima de pedidos tardíos en un intervalo de longitud $Bx$ es $o(x)$.

*Prueba.* Supongamos que un intervalo contiene al menos una fracción fija positiva de $x$ pedidos, a lo largo de una subsucesión. Podemos restringirnos a índices $i\ge\epsilon x$ con $\epsilon>0$ fijo y conservar $\Omega(x)$ pedidos. Para cada uno sea $m_i$ el número de rondas en que pagó regularmente antes de salir, incluida la primera. Hasta su salida todas fueron regulares para ese nivel. Sea $w_i$ el pedido tardío. Los números $m_i$ son no crecientes con $i$ y están entre uno y $O(x)$. En efecto, cada una de esas rondas retira al menos $\epsilon x$ filas y hay $O(x^2)$.

Por (1), en una misma ronda los restos de salida de esos índices están separados por al menos $\epsilon x$. Podemos mantener un pedido por cada valor de $m_i$ y todavía contar $\Omega(x)$ pedidos. Los ordenamos por $i$ creciente. Las diferencias sucesivas de índices suman $O(x)$ y las caídas sucesivas de $m_i$ también. Para alguna constante fija quedan $\Omega(x)$ pares consecutivos con ambas diferencias acotadas por esa constante. Por lo tanto para ciertos enteros positivos fijos $d,l$ hay $\Omega(x)$ pares
$$
 (i,i+d),\qquad m_i-m_{i+d}=l. \tag{2}
$$

Sea $P_r$ la mayor fila antes del pago regular de la ronda $r$, incluida la primera con $P_1=k$, y $A_m=\sum_{r=1}^m P_r$. Uniformemente para los índices elegidos,
$$
 D_i=A_{m_i}-i m_i+w_i+O(x). \tag{3}
$$
No se modificaron estos niveles porque $i\ge\epsilon x$. En cada ronda hasta $m_i$, la diferencia $f_0-f_i$ es $i$ más los huecos y reservas intermedios, menos los empates entre copias de $k$. Esas filas se retiran juntas. El total de longitudes faltantes contadas es $O(x)$ y el de empates es a lo sumo $K$. El descuento $f_i-u_i$ es a lo sumo la suma de los saltos en exceso de uno entre las filas de índice $i$ a $q'$ por la recurrencia hacia atrás. También esas filas se retiran juntas, de modo que para este índice la suma de descuentos es $O(x)$. Se obtiene (3).

Restando para cada par de (2), los términos que involucran $i m_i$ tienen diferencia $O(x)$ pues $d,l$ son fijos. Ambos pedidos están en el mismo intervalo. Así
$$
 D_i-D_{i+d}=A_{m_i}-A_{m_i-l}+O(x). \tag{4}
$$
El lado izquierdo es no creciente con $i$ porque es la suma de $d$ cantidades $\beta_j$ no crecientes. En el lado derecho se suman $l$ filas máximas de rondas sucesivas. Para el primer par y el último de (2), los respectivos $m_i$ difieren en $\Omega(x)$ por ser distintos. Las rondas intermedias son regulares hasta al menos el índice $\epsilon x$, pues el índice del primer par pagó en todas ellas. Cada una retira al menos $\epsilon x$ filas superiores. La única longitud repetida era $k$, con $K=O(x)$ copias. Por eso al pasar del primer par al último, con menor $m_i$, cada una de las $l$ filas máximas aumenta en $\Omega(x^2)$. Los errores $O(x)$ de (4) no lo permiten. Esta contradicción prueba el lema. $\square$

**Coste de las salidas.** Para un pedido tardío $w$ que usa una fila de largo $v$, cada posición de $[w,v)$ es un hueco o reserva. Se puede contar también como reserva la primera de las dos filas de un pedido duplicado al asignar la segunda. Hay solo $O(x)$ obstáculos en todo el proceso. Un obstáculo de posición $s$ solo cobra pedidos en $[s-Bx,s]$ para una constante $B$ por la cota individual de §3. Por el lema cobra $o(x)$ veces, uniformemente. El coste conjunto es $o(e)$.

**Fin del criterio.** En un primer fallo con $p'$ niveles y a lo sumo $p'$ filas, la mayor longitud libre es $O(x)$ por el argumento final de PT, §3. Se tiene $p'=O(x)$, así que el área libre es $O(e)$. La demanda ponderada pendiente también es $O(e)$ por la identidad de área y las cotas de desperdicio. Si $p'\ge\epsilon x$ por una subsucesión, (1) da demanda pendiente $\Omega(x^3)$ sumando las diferencias desde los niveles superiores, lo que es imposible. Por tanto $p'=o(x)$ y el área libre es $o(e)$. Sumada al desperdicio de la continuación no alcanza el margen $M\ge\eta e$. Se prueba el criterio de §3.

## 5. Restituir las partes sin perder un error por cada piso

Para $z<1$ ya hay margen suficiente sin rebajas. Para $z\ge1$ aplicamos las §§5 a 7 de DOS_RALO con los siguientes detalles. La cuenta de los cuatro grupos y sus secantes sigue siendo válida porque $K=O(x)$. Da $\beta_1/e\ge(2\sigma-1)/5-o(1)$ y, si $z=3$, también $\beta_2/e\to1$. Los testigos de (N3) son los mismos de esa nota. En los niveles uno y dos las rebajas no cambian las reservas por §2.

La comparación con las corridas de unidades mejora. Las tres listas usan las multiplicidades **reales** de las pérdidas antes del piso $k$. Para la primera cadena ordinaria las etiquetas pagadas en $k$ no afectan esas pérdidas. Por tanto en la recurrencia $b_1=0$, $b_{s+1}=(b_s+r_s-1)^+$ de DOS_RALO, §5, hay al menos $b_s$ unidades marcadas en el piso $s$. La suma de los $b_s$ es $C$. Utilizamos solo los pisos con $b_s>0$. Son $O(x)$, pues cada uno necesita una posición ocupada por las tres listas de pedidos. Al usar parejas perdemos a lo sumo tres unidades por cada uno de **estos** pisos, en total $O(x)=o(e)$. No se multiplica el error por $k$.

Para $1\le z<3$ elegimos $(z-1)/2<\lambda<\min(z/2,(2z-1)/5)$ y bajamos $D_1$ en $\lfloor\lambda e\rfloor$. El margen alcanza el de §3 y la capacidad de parejas es al menos $C/2-o(e)$. Para $z=3$ usamos $r=\lfloor x/100\rfloor$, $\delta_2=r^2$ y $\delta_1=e-\lfloor r^2/4\rfloor$. La corrida de al menos $x/4$ unidades existe en uno de los pisos de soporte positivo por la misma cuenta de DOS_RALO, §7. En los $r$ pisos anteriores se forman las partes de tres y en el último las parejas de transición, aunque algún piso anterior haya tenido $b_s=0$. Para las demás parejas basta el soporte positivo. Excluido el tramo persistente todavía hay al menos $C-3r(r+1)-o(e)>2e$ unidades aprovechables. Las divisiones de corridas cuestan a lo sumo $O(x)$ unidades por paridad en total.

El balance de RY, la conservación de los extremos, la dilatación por el peso común y el pegado de las dos paredes son los de DOS_RALO, §8. Se contradice la sucesión de fallos. Esto prueba el teorema. $\square$

## 6. Límites de la cuenta

Una cota de $O(x)$ posiciones perdidas por cada una de $O(x)$ salidas posteriores da solo $O(e)$. No basta para un margen arbitrariamente pequeño en proporción a $e$. El paso (4) usa simultáneamente el descenso de las diferencias de demanda y el de las capacidades de las filas. Sin distinguir los pedidos de cada ronda no se obtiene esa contradicción. La prueba por subsucesiones no estima los tamaños excepcionales posibles. Tampoco incorpora un tercer peso propio.

[Revisión de los pagos](REVISION_DOS_ASINTOTICO_PAGOS.md). [Revisión de las paredes](REVISION_DOS_ASINTOTICO_PAREDES.md).
