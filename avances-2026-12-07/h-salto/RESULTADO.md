# H en restricciones de densidad positiva de planos proyectivos

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Para cada $d>0$ existe $u_0(d)$ con la siguiente propiedad.
Sea $N$ una restricción de un plano proyectivo finito de orden $u\ge u_0(d)$.
Sea $p$ cualquiera de sus puntos. Si $W=|N|-1\ge d(u^2+u+1)$,
entonces $h(N(a)^*)$ es una O-sucesión pura para todo peso entero $a\ge1$ en $p$ y peso uno en los demás puntos.

El plano puede ser no desarguesiano. La recta máxima de $N-p$ puede evitar $p$.
La prueba usa sólo los parámetros del plano, sin hipótesis sobre cómo se eligió la restricción.
En particular cubre las uniones de $\lfloor\alpha u\rfloor$ rectas completas por $p$ con cualquier conjunto de puntos adicionales, para $\alpha>0$ fijo y $u$ suficientemente grande.

Usamos [RY](../../avances-2026-11-29/rayos/RESULTADO.md) y [T](../../avances-2026-11-29/algoritmo-t/RESULTADO.md).
Primero damos dos criterios finitos para espacios lineales. El primero permite separar una cadena aunque la recta máxima sea exterior. El segundo difiere el conteo de cargos hasta después de varias rondas.

## 1. Salto de la cadena forzada

Sea $Q=N-p$ de rango tres. Elegimos una recta máxima $L_0$ de $Q$ de tamaño $K$, y $k=W-K$.
Los rayos son las rectas por $p$ sin ese punto, de tamaños $g_j$, incluidos los de tamaño uno.
Si $L_0$ es un rayo, tomamos $f=L_0$. Si es exterior, tomamos cualquier rayo $f$.
Escribimos $T_0$ para los demás rayos, $z_i=\sum_{j\in T_0}(g_j-i)^+$ y $h=\max_{j\in T_0}g_j-1$.
Vale $z_1\le k$. En el caso exterior, $k-z_1=g_f+t-1-K\ge0$ porque hay $t\ge K$ rayos.

Llamamos secundarias a las $b$ rectas de $Q$ distintas de $L_0$.
Quitamos de esa lista los rayos en $T_0$ de al menos dos puntos y llamamos $\mathcal D$ a la lista restante. Ponemos
$$D_i=\sum_{M\in\mathcal D}(|M|-1-i)^+,\qquad
\Delta_i=D_i-D_{i+1},\qquad R_i=D_i+z_{i+1}.$$
Sea $J$ el último índice con $D_J>0$. Entonces $J\le K-2$ y $h\le K-1$.

**Criterio.** Sean $2\le q<J$ y $0\le x\le k-z_{q+1}$ enteros con $z_{q+1}+x>0$.
En la cadena forzada tomamos las etiquetas positivas de
$$c_i=\begin{cases} k &i<q,\\ z_{q+1}+x&i=q,\\z_{i+1}&i>q.\end{cases}$$
El resto del tablero tiene
$$r=K-q-[c_q=k],\qquad H_0=(h-q-1)^++[c_q<k]$$
filas de longitud $k$ y huecos, respectivamente. Sus demandas son
$$\nu_i=R_i-k\quad(i<q),\qquad \nu_q=D_q-x,\qquad \nu_i=D_i\quad(q<i\le J).$$
Pedimos $k\ge H_0+J+1$. Para $i=q,q+1$ pedimos que exista $1\le v\le\delta_{i-1}$ entero con
$$\nu_i-k\le\binom v2-iv,\qquad
\delta_{q-1}=\Delta_{q-1}-(k-z_q)+x,\qquad \delta_q=\Delta_q-x.$$
Si $c_q=k$, la condición en $i=q$ es automática. Sólo hace falta probar los extremos $1,\delta_{i-1}$ si $\delta_{i-1}>0$, por convexidad.
Con estas condiciones basta cualquiera de los presupuestos de RY, Lema 23 o 25, de T, Lema 28, o del apartado 2, con holgura $b$ y $H_0$ huecos. Se concluye H para $(N,p)$.

*Prueba.* El tablero completo tiene $K$ filas de tamaño $k$ y una de cada tamaño $1,\ldots,k-1$.
La cadena usa dos filas para el primer nivel y una para cada nivel posterior, siempre de tamaño exacto. Las etiquetas menores que $k$ decrecen estrictamente.
Los huecos son $c_q$ si es menor que $k$, y los $z_{q+2},\ldots,z_h$ positivos.
La identidad de área de RY, Lema 21, deja holgura $b$. Como $K\ge\max(h+1,J+2)$, resulta $r\ge H_0+1$. Así las filas restantes en orden decreciente satisfacen $f_j\ge k-j$ para $0\le j\le J$.

Para cualquier sublista de secundarias con demanda $A_i$ y $v=A_i-A_{i+1}$ se cumple
$$A_i-k\le\binom v2-iv.$$
En efecto, las $v$ rectas de tamaño al menos $i+2$ tienen al menos $A_i+iv$ incidencias fuera de $L_0$. El exceso de incidencias sobre puntos distintos es a lo sumo $\binom v2$ por intersección de pares.
En $i<q$ aplicamos esta cota a $R_i$ y en $i>q+1$ a $D_i$. La cantidad $v$ es positiva y no supera la diferencia entre las demandas de los niveles $i-1$ e $i$ cuando $i\ge2$. Esto también vale en $i=q$ con $c_q=k$, usando $R_i$.
Las otras dos diferencias son exactamente $\delta_{q-1},\delta_q$. Quedan probados el descenso estricto, la positividad por $\nu_J>0$ y (N1)–(N3) de RY, Lema 23.

Una vez pagado el resto, se agrega la cadena forzada. La pila de $Q$ tiene al menos dos partes en cada piso, ya que cada ladrillo mide a lo sumo $\max(h,J+1)<K$. Ponemos último el ladrillo forzado, como en RY, Lema 16. Su altura es $\lambda_s=1+\#\{i:c_i\ge s\}$.
En la torre mixta de RY, §10, tomamos $\theta=q+1$. En $s\le z_{q+1}$ se tiene
$$j_s=q+1+\#\{u\ge q+2:z_u\ge s\}=\lambda_s.$$
En la parte baja $j_s\le q\le\lambda_s$ mientras $s\le k$. Todas las esquinas defectuosas están en la parte alta y allí $j_s\ge2$. Se aplica la prueba de RY, Teorema 17, pues $g_f\le K$. $\square$

Para los dos perfiles de T, §4, puede tomarse $L_0$ exterior de nueve puntos, $f$ de tres, $q=4$ y $c_q=k$. En ambos $J=h=7$, $H_0=2$, $b=72$.
La columna final es el presupuesto (N4) de RY. En ambos sirve $v=1$ en el salto.

| $\lvert N\rvert$ | $k$ | $D_4$ | $D_5$ | $z_5$ | $\delta_4$ | (N4) |
|---|---|---|---|---|---|---|
| 43 | 33 | 32 | 6 | 9 | 2 | 58 |
| 48 | 38 | 59 | 17 | 12 | 16 | 61 |

## 2. Presupuesto después de varias rondas

Bajo (N1)–(N3) de RY, Lema 23, supongamos que las primeras $C$ rondas de T se hicieron sin falla.
Sea $P$ la cantidad de niveles activos al terminar esas rondas. Sea $V_C$ el desperdicio acumulado, incluidas las diferencias $u_0-u_1$. Basta $P=0$ o
$$b\ge V_C+\sqrt{\nu_1}+\binom P2+P(H_0+J-P+1),\tag{1}$$
donde $\nu_1$ es la demanda inicial y $b$ la holgura.

*Prueba.* Si faltan filas por primera vez en una ronda posterior con $l$ niveles activos y demanda positiva, quedan $m\le l$ filas. El Lema 8 de RY y su versión numérica aseguran que el nivel uno sigue con demanda positiva. Ninguna fila libre mide $k$, por (N1) como en RY, Lema 7.
Sea $X$ la cantidad de pares formados por un hueco o reserva y una fila libre mayor al fallar.
El área libre es $\binom{m+1}2+X$.

Al terminar la ronda $C$ hay a lo sumo $H_0+J-P$ huecos y reservas. Cada uno recibe a lo sumo $P$ cargos posteriores, contando los pares de $X$.
En efecto, antes de la primera ronda posterior con a lo sumo tantas filas mayores como niveles activos $l'$, sólo lo cargan salidas, a lo sumo $P-l'$. Desde esa ronda quedan a lo sumo $l'$ filas mayores y cada una paga a lo sumo una vez.
La reserva posterior número $j$ recibe por la misma cuenta a lo sumo $P-j$ cargos. Hay a lo sumo $P-l$ de ellas. Juntas aportan a lo sumo $\binom P2-\binom l2$.
Las diferencias $u_0-u_1$ posteriores suman a lo sumo $\sqrt{\nu_1}$ por T, Lema 27.
La identidad de área y (1) acotan la demanda pendiente por $\binom{l+1}2-\binom l2-P\le0$, contradicción.
Las demás partes de la prueba del Lema 23 de RY no cambian. $\square$

## 3. Restricciones de planos

Supongamos $0<d<1$. Escribimos $v_0=u^2+u+1$, $\gamma=W/v_0\ge d$ y $\varepsilon=d^2/24$.
Todas las estimaciones son uniformes en $\gamma$. Las constantes pueden depender de $d$ y de la cantidad fija de rondas $C$ elegida más abajo.

Para una recta del plano elegida uniformemente, sea $Y$ la cantidad de puntos de $Q$ que contiene.
Cada punto aparece en $u+1$ rectas y cada par en una. Por lo tanto
$$\mathbb E Y=\gamma(u+1),\qquad
\mathbb E[Y(Y-1)]=W(W-1)/v_0,\qquad
\operatorname{Var}Y=\gamma(1-\gamma)u.$$
En particular todas salvo $O(u)$ rectas tienen $Y\ge(\gamma-\varepsilon/2)u$.
Cada una de ellas induce una recta distinta de $Q$ para $u$ grande.
Al quitar $L_0$ y los rayos se pierden a lo sumo $u+2$ rectas. Luego $b=u^2+O(u)$.

**Elección del salto.** Tomamos $q=\lfloor(\gamma-\varepsilon)u\rfloor$, $c_q=k$.
Tenemos $k=\gamma u^2+O(u)$, $K\le u+1$, $h,J\le u$, $J>q$, $D_q=\Omega(u^3)$ y $\Delta_q=u^2+O(u)$.
Como $t\le u+1$,
$$k-z_{q+1}=g_f-K+\sum_{j\in T_0}\min(g_j,q+1)\le(q+1)u.$$
De aquí $\delta_q\ge\varepsilon u^2-O(u)$. En el salto sirve $v=\delta_q$, pues $D_{q+1}=O(u^3)$ y $\binom v2-(q+1)v=\Omega(u^4)$.
Se cumple (N1) y el apartado 1 deja $H_0\le (1-\gamma+\varepsilon)u+O(1)$ huecos.
Todos están lejos del tope. En efecto $g_j\le u$ implica
$$z_{q+2}\le \big(1-(q+2)/u\big)W\le k-\Omega(u^2).$$

**Primeras rondas.** Fijemos un entero $C$ independiente de $u$.
Las primeras $C$ rondas tienen filas porque retiran $O_C(u)$ de las $\Omega(u^2)$ disponibles. Los primeros $q$ niveles siguen regulares porque $\nu_q=\Omega(u^3)$ y se paga a lo sumo $k$ por ronda.
Cada oferta está entre $k-O_C(u)$ y $k$, ya que sólo faltan $O_C(u)$ longitudes de la escalera.
La validez de las salidas y de las cadenas sigue de (N2), (N3) y RY, Lema 23, como en el apartado 2.

En la primera ronda la parte regular no desperdicia. Las filas superiores no tienen huecos, de modo que $u_i=f_i$. Si $P_1$ es el prefijo regular, hay $J-P_1$ pedidos de salida distintos y positivos, menores que $f_{P_1+1}$ cuando existen.
La asignación a la menor fila suficiente minimiza la suma de las longitudes usadas en cualquier orden de los pedidos, por intercambio. Podemos acotarla ordenando los pedidos de menor a mayor. Cada pedido $\rho$ recibe una longitud a lo sumo $\rho+H_0$. Para verlo, enumeremos las filas aún disponibles desde abajo. La fila número $j$ mide a lo sumo $j+H_0$, pues los retiros regulares fueron por arriba. Si $\rho$ tiene índice disponible, al llegar a este pedido se usa a lo sumo la fila número $\rho$ porque los pedidos anteriores eran distintos y menores, y la fila de ese índice mide al menos $\rho$ para $\rho<k$. Si el índice excede la cantidad de filas, todas miden menos de $\rho+H_0$ y la factibilidad ya está garantizada.
Así
$$V_1\le (J-P_1)H_0\le (1-\gamma+\varepsilon)^2u^2+O(u).$$

**Costo de las rondas 2 a $C$.** Para $i>q$ vale $D_i\le u\Delta_i$.
Todo nivel que sale en esas rondas ya cobró al menos $k-O_C(u)$, luego $\Delta_i=\Omega(u)$.
Entre dos niveles consecutivos con salida positiva en la misma ronda, los pedidos difieren en al menos $\Delta_i-C$, con $i$ el primero, ya que las ofertas contiguas difieren a lo sumo en uno. La misma separación vale en la primera ronda para los pedidos de tamaño al menos $k-O_C(u)$.

Por RY, Lema 6, cada salida salta a lo sumo $H_0+J=O(u)$ enteros, todos huecos o reservas.
En las rondas 2 a $C$ cada obstáculo es saltado $O_C(1)$ veces por ronda, por la separación de los pedidos. El desperdicio de esas salidas suma $O_C(u)$.
Además, sólo $O_C(1)$ reservas quedan a distancia $O_C(u)$ del tope, porque provienen de pedidos en esa misma franja ampliada en $H_0+J$.
Los huecos originales están fuera de la franja. Por el mismo Lema 6 cada fila regular desperdicia $O_C(1)$, ya que la última fila ofrecida está a distancia $O_C(u)$ del tope. Las diferencias $u_0-u_1$ suman a lo sumo $C$. Así
$$V_C\le(1-\gamma+\varepsilon)^2u^2+O_C(u).$$

**Cantidad de niveles restantes.** Si $i\ge(\gamma+\varepsilon)u$, entonces $i+1-\mathbb EY\ge\varepsilon u$. Por la varianza,
$$D_i\le v_0\,\mathbb E(Y-1-i)^+
\le\frac{v_0\operatorname{Var}Y}{\varepsilon u}\le\frac{v_0}{\varepsilon}.$$
Elegimos $C>4/(d\varepsilon)$. Un nivel de ese rango que siguiera activo habría pagado al menos $C(k-O_C(u))>v_0/\varepsilon$, imposible.
Por lo tanto $P\le(\gamma+\varepsilon)u$.

**Presupuesto.** En (1) tenemos $\sqrt{\nu_1}=O(u^{3/2})$.
La función $x(2-\gamma+\varepsilon)-x^2/2$ crece hasta $x=\gamma+\varepsilon$ o más.
Dividiendo el costo de (1) por $u^2$ queda a lo sumo
$$
(1-\gamma+\varepsilon)^2
+(\gamma+\varepsilon)(2-\gamma+\varepsilon)
-\tfrac12(\gamma+\varepsilon)^2+o(1)
\le 1-\tfrac12d^2+4\varepsilon+\tfrac32\varepsilon^2+o(1).
$$
Esto es estrictamente menor que $b/u^2=1+O(1/u)$ para $u$ suficientemente grande en función de $d$.
Los apartados 2 y 1 concluyen la prueba. $\square$

La demostración no da H para toda geometría. [RALOS](RALOS.md) reduce el umbral en planos a un múltiplo absoluto del orden. No se hicieron barridos numéricos para este argumento.
