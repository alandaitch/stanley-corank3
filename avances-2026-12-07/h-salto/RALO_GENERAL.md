# H cuando la cantidad de rectas crece más rápido que la de puntos

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Proposición.** Consideremos una sucesión de espacios lineales simples de rango tres $N$ con punto distinguido $p$. Sea $Q=N-p$ de rango tres, $W=|Q|$, $K$ el tamaño de una recta máxima de $Q$, $b$ la cantidad de rectas de $Q$ menos uno y $u=\sqrt b$. Supongamos
$$W\longrightarrow\infty,\qquad W/b\longrightarrow0,\qquad K=O(u).$$
A partir de cierto índice se cumple H. Esto significa que $h(N(a)^*)$ es una O-sucesión pura para todo peso entero $a\ge1$ en $p$, con los demás puntos de peso uno.

Usamos [RY](../../avances-2026-11-29/rayos/RESULTADO.md) y el [presupuesto diferido](RESULTADO.md#2-presupuesto-después-de-varias-rondas) de esta carpeta. La demostración no supone que el espacio esté contenido en un plano proyectivo.

## 1. Tablero y dos cotas del primer desperdicio

Escribimos $g_1\ge\dots\ge g_t$ para los tamaños de los rayos sin $p$. Sea $e$ el número de rectas exteriores, es decir, las que evitan $p$. Tenemos $e=b+1-\#\{i:g_i\ge2\}=(1+o(1))u^2$.
Sean $H$ el máximo tamaño exterior, $J=H-2$, $E_i=\sum_{\rm ext}(\ell-1-i)^+$ y $\beta_i=E_i-E_{i+1}$. Si $J=0$ sirve la pared de unidades de RY. Supondremos $J>0$.

Para cualquier rayo final $f$, usamos el tablero de RY, §6. Hay $g_f$ filas de tamaño $k=W-g_f$ y una de cada tamaño $1,\dots,k-1$ salvo los huecos
$$z_i=\sum_{j\ne f}(g_j-i)^+,\quad 1\le i\le h=\max_{j\ne f} g_j-1.$$
La holgura es $e$ y las demandas son $E_i$. Verificamos (N1)–(N3) de RY, Lema 23.

- El rayo final, el mayor de los demás y una exterior máxima suman a lo sumo $W+2$, pues la exterior corta cada rayo a lo sumo una vez. Así $k\ge h+J+1$.
- Como $t\ge H$, el mayor hueco, si existe, es $z_1=k-t+1\le k-J-1$. Las $J+1$ filas superiores no tienen huecos entre ellas, por lo que $f_i\ge k-i$ en ese tramo. Además sus ofertas coinciden con sus longitudes.
- Para $i\le J$, las $\beta_i$ exteriores de tamaño al menos $i+2$ tienen al menos $E_i+i\beta_i$ incidencias fuera del rayo final. Los puntos repetidos aportan un exceso a lo sumo $\binom{\beta_i}2$ por intersección de pares. Así $E_i-k\le \binom{\beta_i}2-i\beta_i$, y para $i\ge2$ sirve $v_i=\beta_i\le\beta_{i-1}$.

Si la primera ronda no tiene prefijo regular, el algoritmo termina. De otro modo, sea $P_1\ge1$ el tamaño de ese prefijo y $n=J-P_1$. La parte regular sólo puede desperdiciar $u_0-u_1\le1$ si $g_f=1$. Los $n$ pedidos de salida son positivos y distintos. Para estimar el desperdicio total $V_1$ podemos ordenarlos de menor a mayor y asignar a cada uno la menor fila suficiente. En cualquier orden esta regla da costo mínimo por intercambio y hay asignación por RY, Proposición 9 y Lema 23.

Sea $\rho$ el pedido número $j$ en ese orden y $w$ la fila asignada. Sea $x$ el menor entero positivo tal que $[x,w)$ sólo contiene huecos y reservas anteriores. Vale $x\le\rho$, pues la parte regular sólo retiró filas superiores. Si $x>1$ la fila de tamaño $x-1$ sigue libre. Luego las $s$ reservas de ese intervalo provienen de pedidos al menos $x$, pues en otro caso habrían tenido una fila suficiente menor. Para $x=1$ esto también es cierto.
Como esos pedidos son distintos y menores que $\rho$, se cumple $s\le\min(j-1,\rho-x)$.
Entonces $w-x\le s+h$ implica $w-\rho\le h$. En particular
$$V_1\le 1+nh.\tag{2}$$

Si $f$ deja los dos rayos mayores en el tablero, los primeros $g_1-g_2$ huecos contando desde abajo son consecutivos y los restantes están separados por al menos dos, ya que $z_i-z_{i+1}\ge2$ para $i<g_2$. En un intervalo de $L$ enteros hay a lo sumo $(L+g_1-g_2+1)/2$ huecos. En efecto, por debajo o a la altura del final del bloque inicial hay a lo sumo $g_1-g_2$ lugares, y en el resto se toma a lo sumo uno de cada dos, redondeando hacia arriba.
Entonces $w-x\le s+(w-x+g_1-g_2+1)/2$, que da $w-\rho\le j+g_1-g_2$ y
$$V_1\le 1+\binom{n+1}2+n(g_1-g_2).\tag{3}$$

## 2. Cuándo cambiar el rayo final

Supongamos que la proposición falla y pasemos a una sucesión de contraejemplos.
Tras extraer una subsucesión, o bien $W/u$ está acotado, o bien $W/u\to\infty$.

La hipótesis $K=O(u)$ incluye el caso $K\le W/2$. En efecto, para una recta de tamaño $K$ contamos los puntos fuera de ella en las demás rectas que la cortan. Si $m_i$ son esas cantidades y $k_0=W-K$, entonces $\sum m_i=Kk_0$ y $\sum m_i(m_i-1)\le k_0(k_0-1)$. Por Cauchy, $K^2 k_0\le b(W-1)$, de modo que $k_0\ge W/2$ implica $K\le\sqrt{2}u$.

Podemos pasar a una subsucesión donde $g_1/u,g_2/u,H/u$ convergen a $A,B,D$ respectivamente.
Siempre se cumple $AB\le1$, pues cada par entre los dos rayos mayores determina una exterior distinta.
También $AD\le1$ y $BD\le1$. En efecto, entre el rayo $i$ y una exterior máxima, descartando el posible punto común de ambos, hay al menos $(g_i-1)(H-1)$ pares que determinan exteriores distintas. Las familias de los rayos primero y segundo se solapan en a lo sumo $g_1g_2$ exteriores porque cada recta del solapamiento corta ambos rayos. Por lo tanto
$$1\ge (A+B)D-AB.$$

Si $BD<1$, elegimos $f$ primero y (2) da $\limsup V_1/u^2\le BD<1$.
Si $BD=1$, las cotas $AD\le1$ y $A\ge B$ implican $A=B>0$. La última desigualdad da $A^2\ge1$, de modo que $A=B=D=1$.
Aquí hay un tercer rayo, ya que $t\ge H$. Elegimos $f$ tercero. Por (3), $\limsup V_1/u^2\le 1/2$.

En ambos casos hay un margen fijo respecto de $e/u^2\to1$. Para el presupuesto diferido también tenemos $\sqrt{E_1}=o(u^2)$, pues $E_1\le eK=O(u^3)$.

## 3. Cuando $W/u$ está acotado

Afirmamos que $P_1=o(u)$. Para cada $\eta>0$ y cada $i\ge\eta u$, hay a lo sumo $O_\eta(1)$ exteriores de tamaño al menos $i+2$, contando los pares de puntos. Si no hay ninguna, $E_i=0$. Si hay una, su tamaño es a lo sumo $k+1$ porque corta al rayo final en a lo sumo un punto. Por tanto $E_i\le k-i$. Si $g_f\ge2$, la oferta es al menos $k-i+1$ por las dos filas superiores de longitud $k$ y la ausencia de huecos en ese tramo. Si $g_f=1$, la exterior tiene a lo sumo $W-1=k$ puntos por el rango de $Q$, de modo que $E_i<k-i$.
Si hay al menos dos, el conteo de incidencias del apartado 1 da
$$E_i\le k-i\beta_i+\binom{\beta_i}2<k-i$$
para $u$ grande. En todo caso el nivel $i\le J$ no puede pagar la primera oferta, que es al menos $k-i>0$.

Con $C=1$ y $P=P_1$, el presupuesto (1) de RESULTADO pide $V_1+o(u^2)$, pues $h,J=O(u)$. Esto es menor que $e$ por el apartado 2.
El algoritmo termina y el Lema 4 y el Teorema 1 de RY dan H, contradicción.

## 4. Cuando $W/u\to\infty$

Tomamos $C=5$. El tablero tiene $\Omega(W)$ filas y en estas rondas se retiran $O(u)$, por lo que no pueden faltar filas. Si el proceso termina en ellas ya se obtiene H. De lo contrario, por (N2)–(N3) y RY, Lema 23, las cadenas son válidas y todas esas rondas tienen prefijo regular positivo. Las ofertas son de al menos $k-O(u)>W/2$ para $u$ grande.

Sea $P$ la cantidad de niveles activos al terminar las cinco rondas. Afirmamos que $P=o(u)$. Para $i\ge\eta u$, con $\eta>0$ fijo, sean $F=\beta_i$ y $I$ la cantidad de incidencias de esas $F$ rectas con los puntos de $Q$. Cada par de rectas se corta a lo sumo una vez. Por Cauchy aplicado a los grados de los puntos,
$$I^2\le W(F^2+I),\qquad F\le I/(\eta u).$$
Como $W/u^2\to0$, resulta $E_i\le I\le2W$ para $u$ suficientemente grande. Un nivel de ese rango que siguiera activo habría pagado más de $5W/2$, imposible.

Resta probar $V_5=V_1+o(u^2)$. Para ese fin usamos RY, Lema 6.

1. Un nivel que sale después de la primera ronda ya cobró al menos $W/2$. La desigualdad $E_i\le K\beta_i$ implica $\beta_i\ge W/(2K)\to\infty$. Los pedidos de salida positivos contiguos de la misma ronda difieren en al menos $W/(2K)-5$, pues los pagos regulares contiguos difieren a lo sumo en uno. Cada salida salta a lo sumo $h+J=O(u)$ huecos y reservas. Cada uno de ellos sólo puede ser saltado por pedidos en una franja de longitud $O(u)$, que contiene $o(u)$ pedidos por ronda. En total las salidas posteriores a la primera ronda desperdician $o(u^2)$.
2. Sólo $o(u)$ reservas quedan en la franja de longitudes $k-O(u)$ hasta $k$. Sus pedidos caen en la misma franja ampliada en $h+J$. Allí la separación del punto 1 vale también en la primera ronda porque los pedidos superan $W/2$. Además hay $o(u)$ huecos en esa franja. En efecto, para $z_i\ge W/2$ se tiene $z_i-z_{i+1}\ge W/(2K)$ contando los rayos que aportan a $z_i$. Por el Lema 6 de RY, cada fila regular desperdicia $o(u)$ porque sólo importan los obstáculos de esa franja. Las cinco diferencias $u_0-u_1$ suman a lo sumo cinco.

Así el presupuesto (1) con cinco rondas pide $V_1+o(u^2)<e$. Volvemos a obtener H, contradicción. Esto prueba la proposición. $\square$

La prueba es asintótica. No da un umbral efectivo para el tamaño de las geometrías y no usa enumeración de casos.
