# Revisión independiente de TORRES_DISPERSAS

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable** a [TORRES_DISPERSAS](TORRES_DISPERSAS.md). Revisé la prueba matemática. No se necesita una comprobación por enumeración. El resultado es asintótico para una cantidad fija de centros colineales y $e=o(k^2)$. Se admiten centros de cualquier peso entero positivo, incluso cuando no son múltiplos del peso común. No se obtiene un umbral efectivo.

## 1. Reducción de tamaños

El conteo hacia una recta máxima funciona aunque sea la de los centros. Cada exterior a la máxima pierde a lo sumo un enlace con un ordinario de ella por cada centro. Una recta restante que la toca tiene un único punto de ella, salvo la máxima misma, que se excluye. Al sumar $y(y-1)$ se cuentan pares ordenados disjuntos fuera de la máxima. Esto da la desigualdad de Cauchy de §2.

Para $K/\sqrt e\to\infty$ y $t>0$, al pasar el término $et$ al lado izquierdo queda $(K^2(1-o(1)))t\le eK$. Así $t=o(K)$ y $Kt=O(e)$. Si la máxima es la recta de los centros se tendría $k=t=o(K)$ y $Kk=O(e)=o(k^2)$, imposible. En cualquier otra máxima alcanza [RECTA_TRANSVERSAL](RECTA_TRANSVERSAL.md), también para $t=0$. Si $e=0$ y $K>r$, el conteo ya obliga a $t=0$.

Quedan $K=O(x)$ y $x=o(k)$, con $x=\sqrt e$. De $\binom k2\le e\binom K2+rkK$ se deduce $k=O(x^2)$. Como $d\le K$, vale $t\sim k$. La cota inferior $K\ge\alpha x$ solo se requiere en la rama con desplazamiento comparable a $e$. Allí las restantes pequeñas cubren a lo sumo $\alpha xk/4$ de la suma de los $y$. Las demás cubren $\Omega(xk)$ con suma de cuadrados $O(k^2)$. Hay $\Omega(e)$ de ellas y su tamaño mínimo tiende a infinito. Esto justifica la misma constante positiva para todos los conjuntos fijos de niveles iniciales.

## 2. Primera ronda y vida

Los pedidos de cada torre en la zona $k-O(x)$ están separados por una cantidad que tiende a infinito. También el pedido más alto está a distancia divergente de $k$. Un bloque ocupado que toque esa zona tiene ambos extremos en ella, pues en total hay $O(x)$ pedidos. Si su largo es $l$, los pedidos asignados al bloque se originan dentro de él. Con separación mínima $H$ resulta $l\le r(1+l/H)$. La cota $2r$ excluye que se llegue a $k$. Esto vale con $d=0$ y deja $k-f_i=O(i+1)$ y saltos acotados entre las primeras $J+1$ filas libres.

Si $b>0$, la desigualdad $\beta_b\ge f_b/K$ y los saltos acotados garantizan los pagos del prefijo inicial. Las salidas admiten las filas de sus propios índices. Si $b=0$ las dos filas más largas, $f_0,f_1$, alcanzan para la primera salida duplicada. Los pedidos positivos de salida pueden asignarse de menor a mayor. Usar las menores filas suficientes conserva la factibilidad por intercambio. Los retiros regulares iniciales no cambian la suma de desplazamientos.

Rehice las estimaciones de §4. En una frontera $i\ge2$ sin rebajas, si el nivel sigue vivo se tiene $v=\beta_i\to\infty$ uniformemente. Con $l$ pagos posteriores menores que $k$ resulta
$$
 l+(i+1)\binom l2 < D_i-f_i\le v^2/2-iv+C(i+1)
$$
para una misma constante $C$. La cota inferior usa que una oferta $u_i<k$ deja a lo sumo $i+u_i$ filas al comienzo de la ronda. Si la oferta se redujo por la recurrencia de crédito, esto se deduce desde el primer índice posterior donde la oferta iguala la fila, sumando al menos uno por frontera. La desigualdad superior da $i(v-C)<v^2/2+C$, luego $i\le v/2+O(1)$. También da $l\le v/\sqrt{i+1}+O(1)$.

El primer pago resta $O(1)$ a la diferencia de demandas. Los demás restan como máximo $l+i-1-d_i$. Para $i$ acotado queda una diferencia que supera $d_i+1$. Si $i\to\infty$ queda $d_i+v/2-o(v)$ o más. Esto alcanza $d_i+i/2$ y da separación de orden $x$ para $i\ge\epsilon x$. En una frontera con rebaja la diferencia inicial de orden $e$ supera $O(x^{3/2})$ pagos con pérdida y un crédito acotado. Los pagos hacia atrás y las salidas quedan justificados en ambos casos.

## 3. Costes

El número de longitudes ausentes por pedidos iniciales y salidas es $O(x)$. Cada hueco en el interior de un prefijo retirado se cuenta a lo sumo una vez. Con créditos $i-1$ la recurrencia convexa de [DOS_ASINTOTICO](DOS_ASINTOTICO.md) da $O(x^{3/2})$ de pérdidas, incluidos los saltos estrictos de la primera pareja de filas. Para esos saltos basta $D_1\le eK=O(x^3)$.

La dispersión de salidas posteriores conserva los dos hechos que requiere la comparación de pares de niveles. Para $i\ge\epsilon x$ hay solo $O(x)$ rondas hasta su salida, pues cada pago regular consume al menos $\epsilon x$ filas entre $O(x^2)$. Las diferencias de restos en una ronda permiten conservar una proporción positiva de índices con distinto número de pagos si hay concentración en un intervalo de largo $O(x)$. La aproximación por $A_{m_i}-i m_i$ tiene error $O(x)$ también en el primer pago. Las copias máximas cuestan a lo sumo $d=O(x)$ empates y los huecos intermedios no se vuelven a usar.

Por tanto dos pares de la misma distancia y caída fija de rondas, con números de rondas separados en $\Omega(x)$, darían un aumento $\Omega(x^2)$ en las diferencias de demandas. Es imposible porque las $\beta_i$ no crecen y esos índices no fueron modificados. Cada hueco o reserva recibe $o(x)$ cargos. En un primer fallo hay a lo sumo $O(x)$ filas de largo $O(x)$. Si quedaran $\Omega(x)$ niveles, la separación de restos exigiría $\Omega(x^3)$ de demanda, frente a área y pérdidas $O(x^2)$. Quedan entonces $o(x)$ niveles y área $o(e)$. Contradice un margen de orden $e$.

## 4. Rectángulos y ventana

Cada pérdida de una parte especial deja una unidad marcada, salvo la unidad borrada en el paso. Al morir la cadena especial quedan dos antes del borrado. Esta cuenta respeta la posible duplicación del primer pedido de salida. Los pagos regulares de la primera cadena solo pueden aumentar la oferta. Así la recurrencia de la cola da una cota inferior piso a piso y su suma es $C$, incluidas las esperas hasta la longitud $k$. Las marcas consecutivas de una misma parte admiten inserciones y pérdidas solo en los bordes. Se mantienen como una corrida incluso cuando desaparece la cadena.

En un bloque de $T$ pisos se pierden $O_r(T)$ marcas por piso al exigir persistencia en todo el bloque. Dividir en paquetes de $a$ deja $O_r(a)$ marcas más fuera. Basta cargar la pérdida sobre los $O(x)$ pisos con cola positiva. El último bloque parcial cuesta $O(xT)$. La suma es $o(e)$ porque $a$ es fijo y $T=\lfloor\sqrt x\rfloor$.

Verifiqué la ventana con posiciones absolutas. En una fusión vieja de $u$ unidades con inicio $y$, un corte nuevo que pierde ambos candidatos $l,l+w$ en esa fusión tendría que estar en
$$
 y+w,\ldots,y+(u-2)w .
$$
Todas esas posiciones continúan dentro de la nueva parte fusionada. Al reducir, su inicio es $y$ tanto si la corrida se movió una unidad a la izquierda y se suelta esa unidad, como si quedó fija y se suelta la última. Si se conserva el tamaño también quedan cubiertas en ambos movimientos. Si $u=2$ no hay tal posición. Cuando solo se pierde un candidato interior, el otro es corte extremo de la fusión y sigue disponible. Dos fusiones vecinas conservan su corte común. El razonamiento usa diferencias de $w$ dentro de cada paquete. No exige que los inicios sean múltiplos de $w$.

Por rectángulo las cantidades de pisos con tamaño de al menos $i+1$ son $T-i+1$ para $1\le i<a$. Con el primer nivel duplicado dan $W=aT-(a-1)(a-2)/2$. Para el número elegido de rectángulos se tiene $mT/e\to(z-1/2)/a<\alpha'/2$. Se preservan las diferencias exigidas y el ahorro deja margen asintótico $e/2$. La capacidad supera el área solicitada también en $e/2+o(e)$. Al restituir los pagos se recuperan las demandas de MT y las dos partes de centro garantizan las dos partes por piso. Se concluye el resultado anunciado.
