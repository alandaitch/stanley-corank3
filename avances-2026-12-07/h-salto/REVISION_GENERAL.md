# Revisión de los casos generales

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## Recta dominante

[LAPIZ](LAPIZ.md) pasa por lectura. Verifiqué los dos tipos de recta máxima.

La incidencia con la recta M da $K^2d\le b(W-1)$ por Cauchy, por lo que $K/\sqrt b\to\infty$ obliga a $d/W\to0$. Las rectas secantes de M cuestan al menos $Kd-\binom d2$ porque cada repetición al contar incidencias consume un par fuera de M. Las disjuntas usan también pares de ese complemento. La pérdida de a lo sumo $d+1$ rayos no unitarios es despreciable frente a $Kd$, incluso para $d$ fijo. Si M es un rayo, basta el presupuesto de orden $d^2$.

Si M es exterior, $t\ge K$ deja el mayor hueco por debajo de los índices usados en la primera oferta. En un nivel regular no puede haber una sola recta aportante. Con $g_1\ge2$ la oferta supera $k-i$, y con $g_1=1$ la única demanda sería $K-1-i<k-i$. Al dividir la desigualdad de incidencias por $\beta_i-1$ queda $\beta_i\ge2i$. Descontando M, cada una de al menos $2i-1$ rectas consume $\binom{i+1}2$ pares distintos del complemento. La comparación de pares da $P<d/2$ si $d>2$ y $P=O(d^{2/3})$.

En el borde $d=2$, para que $h=1$ se necesitan dos rayos con un punto afuera de M y uno en M cada uno. Así $k=K=f_1$ y $E_1\le K-2+1<k$. Para $d=1$ la comparación de pares ya excluye $P>0$. Queda margen uniforme en $h+P$ frente a $d$. En los cargos, cada exterior de tamaño $\ell$ distinta de M aporta $\ell-2\le\binom{\ell-1}2$ a $E_1$, pagable con pares ajenos a M. Con el costo inicial $1+Jh$, el término principal del presupuesto es a lo sumo $K(h+P)$, estrictamente menor que la holgura por una fracción fija para $K$ grande.

## Cantidad lineal de rectas

[DENSO_GENERAL](DENSO_GENERAL.md) pasa por lectura. Revisé la estimación de incidencias, las dos elecciones de recta final, las diferencias del salto, la primera ronda y el orden de los límites.

### Densidad de rectas largas

Por la hipótesis $K_*=O(u)$ y $W\sim\gamma u^2$ se tiene $K_*=o(W)$. La cota de Cauchy del caso anterior implica $K_*\le(1+o(1))u$. El argumento con los grados de los puntos da $O_\varepsilon(u)$ rectas que superan $(\sqrt\gamma+\varepsilon)u$. Entre todas ellas aportan $O_\varepsilon(u^3)$ a la suma de cuadrados, despreciable frente a $u^4$.

Para $x<x_0$ fijo, el límite inferior de la fracción de rectas de longitud mayor que $xu+2$ es al menos
$$\frac{\gamma^2-x^2}{\gamma-x^2}>\gamma/2.$$
La primera desigualdad sale de acotar las demás por $xu+2$ y despreciar la cola superior tras dejar $\varepsilon$ fijo y pasar al límite. La segunda equivale a $(2-\gamma)x^2<\gamma^2$. Se descartan a lo sumo $W/(xu)=O_x(u)$ rayos de ese rango. Usar un número estrictamente entre $x$ y $x_0$ garantiza a la vez el margen en $\Delta_q$, los $\Omega_x(u^3)$ de $D_q$ y $J>q$, sin depender de redondeos.

### Recta final y salto intermedio

En I, si la recta final es el rayo mayor, $\mathcal D$ contiene sólo exteriores. Si se elige una exterior máxima, se quita esa exterior y se agrega el rayo final cuando tiene al menos dos puntos. En este último caso $g_f\le H$. En II se hace lo mismo con el tercer rayo y también $g_f\le H$. Así en todos los casos $J\le H-2$, sin necesidad de igualdad. En I queda $h=g_2-1$ y en II queda $h=g_1-1$.

Por $z_q\ge z_{q+1}$ y $X\ge(k-z_{q+1})/2-1$,
$$
\delta_{q-1}\ge\Delta_q-k/2+z_q-z_{q+1}/2-1\ge\Delta_q-k/2-1.
$$
Por la cota superior de X, $\delta_q\ge\Delta_q-k/2$. Ambos enteros son de orden $u^2$, de modo que usarlos como testigos de (N3) es válido. El término cuadrático domina tanto al producto con el índice como a la demanda, de orden a lo sumo $u^3$.

En II la posible desigualdad $h>K-1$ no interfiere. Las etiquetas retiradas son estrictamente decrecientes por debajo de $k$. Todas las de tamaño menor que $k$ dejan huecos a distancia de orden $u^2$ del tope. Quedan $K-q\ge2$ copias del tope y la escalera superior está intacta, lo que basta para (N2). Los ladrillos del resto miden a lo sumo $J+1<K$. El forzado mide $q<K$ cerca del final y, donde puede superar K, el piso entero mide $\Omega_x(u^2)$ y el ladrillo sólo $O(u)$. Así cada piso tiene al menos dos partes. El alcance de la torre usa $g_f\le K$ y la coincidencia en la franja alta usa $c_q\ge z_{q+1}$, sin otra comparación entre K y los demás rayos.

### Costos y límites

Las primeras C rondas dejan los niveles hasta q regulares con cualquier C fijo. La cota de incidencias permite elegir C en función de $\varepsilon$ para que todo nivel sobre $(\sqrt\gamma+\varepsilon)u$ haya salido. El costo de las rondas segunda a C es lineal en u porque las ofertas altas pagadas fuerzan diferencias de orden al menos u entre pedidos vecinos, y en el tramo superior de longitud $O_C(u)$ sólo se crean $O_C(1)$ reservas. Es la misma cuenta del presupuesto para planos.

Al suprimir $z_i$ con índice pequeño se conserva el espaciado por dos salvo el bloque inicial de longitud a lo sumo D. El hueco adicional $c_q$ aumenta el conteo de huecos en un intervalo de L enteros a lo sumo hasta $(L+D+1)/2+1$. El argumento del menor x disponible de [RALO_GENERAL](RALO_GENERAL.md) da exceso a lo sumo $j+D+2$ para el pedido de índice j en orden creciente. No hay costo regular en esa ronda porque quedan al menos dos filas máximas. Con $n\le J-P$, la suma de cada una de las cotas de la primera ronda y los cargos diferidos da respectivamente
$$jl+jy-y^2/2,\qquad j^2/2+yl+(j-y)d$$
tras normalizar y tomar límites superiores. Sólo se usa $J/u\le j+o(1)$.

Se puede variar x después de tomar los límites en u porque la subsucesión que fija los tamaños relativos no depende de x ni de $\varepsilon$. Para cada par fijo de parámetros la ausencia de una solución obliga al costo normalizado a tener límite inferior al menos uno. Las cotas superiores continuas permiten entonces $\varepsilon\downarrow0$ y $x\uparrow x_0$. No se exige uniformidad en C, que puede crecer cuando $\varepsilon$ baja. En II, sustituir $d\le s$ da coeficiente $1-x-s=c-x>0$ para y. En la otra rama, $d\le1-j$ da el coeficiente $j-x>0$. Es legítimo usar la cota superior t en las dos expresiones límite.

Por último, $x_0\ge t^2/\sqrt{2-t^2}$ porque $t^2\le\gamma$. Recalculé la derivada segunda de F y la cota $F''\le-1$. Con $t_0=13/25$ basta encerrar la raíz entre $1315/1000$ y $1316/1000$. Esos extremos dan $F(t_0)<-0.00076$ y $|F'(t_0)|<0.008$. El margen más conservador del texto también descarta todo $t\in[0,1]$.

El control es analítico. No incluye corridas de casos ni produce una cota numérica para el tamaño mínimo.

## Simultaneidad y dilatación

[ASINTOTICO](ASINTOTICO.md) pasa por lectura. Para $W\to\infty$, siempre se puede extraer una subsucesión con $K/\sqrt b\to\infty$ o una con $K=O(\sqrt b)$ y $W/b$ convergente. Como las exclusiones en cada rama se obtienen exhibiendo datos combinatorios sin usar el peso, el argumento también excluye una sucesión sin esos datos. Así, para cada geometría suficientemente grande se fija una construcción común a todos los valores de $a$. No se extrae una subsucesión que dependa de un valor fijo del peso.

En una pared de un lado, el rectángulo del corte $l$ en el piso $s$ tiene primer lado $W+a-s-l$ y segundo lado $l$. El mayor corte es $W-s-j_s$, de modo que el menor primer lado es $a+j_s\ge a$. La franja $0\le x<a$ tiene en ese piso altura exactamente $W-s-j_s$. Tras quitarla, el primer lado restante es $W-s-l$, independiente de $a$ y posiblemente cero. Los maximales de la zona trasladada siguen siendo maximales en la unión porque una celda de la franja no los domina. La cara $C$ queda dentro de B por cierre. Una esquina baja de B fuera de C dejaría el maximal de grado insuficiente en $x=a-1$. Esto verifica ambas condiciones del pegado con la orientación de [RY](../../avances-2026-11-29/rayos/RESULTADO.md).

En rango $r$, el complemento de un independiente del dual es un generador. Agrupando por su soporte, la suma de los factores de las selecciones no vacías de w copias es $(1+(1/y-1))^w-1=y^{-w}-1$. El cociente de denominadores aporta exactamente $[w]_y^r$. En una dilatación, los maximales son los vértices superiores de los bloques de maximales anteriores, de grado $w\deg(e)+r(w-1)$. Por ello un maximal de $B_w$ tiene grado menor que $wW-2$ exactamente si proviene de uno de grado menor que $W-2$ en B. La cara de primera coordenada cero de $G_w$ es la dilatación en dos variables de C. El pegado admite todo $a\ge1$, incluso cuando $a<w$, pues este ancho se incorpora después de dilatar los datos.

Cuando Q es colineal corresponde usar sólo la franja. El punto p era coloop antes de la expansión y ningún conjunto generador puede omitir toda su clase. En esa rama $G$ es vacío, sin atribuirle la serie de Q, y el triángulo de la contracción dilatado por w aporta la serie completa del fondo.
