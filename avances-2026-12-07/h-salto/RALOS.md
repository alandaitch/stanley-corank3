# Restricciones de planos con al menos un múltiplo fijo del orden

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Existe una constante absoluta $A$ tal que, en cualquier plano proyectivo finito de orden $u$, para toda restricción de rango tres $N$ con $W=|N|-1\ge Au$ y todo $p\in N$, se cumple H. Es decir, $h(N(a)^*)$ es una O-sucesión pura para cualquier peso entero $a\ge1$ en $p$ con los demás pesos iguales a uno.

Usamos [RY](../../avances-2026-11-29/rayos/RESULTADO.md) y el [resultado de esta carpeta](RESULTADO.md), en particular su presupuesto (1). Basta descartar una sucesión de contraejemplos con $W/u\to\infty$. En esa sucesión $u\to\infty$.
Por el teorema para densidad positiva, $\gamma=W/(u^2+u+1)$ tiende a cero. De lo contrario una subsucesión tendría $\gamma$ acotada inferiormente por una constante positiva.

## 1. Elección del rayo

Usamos directamente el tablero de RY, §6. Ordenamos los $t$ tamaños de rayos sin $p$ como $g_1\ge\dots\ge g_t$.
Si $g_2\le 9u/10$, elegimos como rayo final $f$ el primero. Si $g_2>9u/10$, elegimos el último. Se tiene $t\ge W/u\to\infty$, de modo que en el segundo caso conservamos los dos mayores.
El tablero de T tiene $g_f$ filas de tamaño $k=W-g_f$ y huecos $z_i=\sum_{j\ne f}(g_j-i)^+$ para $1\le i\le h=\max_{j\ne f}g_j-1$.
Las demandas son $E_i$ sobre las rectas exteriores y la holgura es su cantidad $e$. Sean $H$ el máximo tamaño exterior, $J=H-2$ y $\beta_i=E_i-E_{i+1}$.
Si $J=0$ alcanza la pared de unidades.

Se cumplen (N1)–(N3) del Lema 23 de RY. En efecto, $k/u\to\infty$ y $h,J\le u$. El mayor hueco satisface $z_1=k-t+1\le k-J-1$ por $t\ge H$. Las $J+1$ filas superiores no tienen huecos entre ellas, de modo que $f_j\ge k-j$.
Para (N3) sirve $v_i=\beta_i$, pues toda exterior tiene a lo sumo un punto en el rayo final. La cota de incidencias del apartado 1 de RESULTADO se aplica fuera de ese rayo. Si el rayo sólo tiene un punto, el mismo conteo vale literalmente.

Por la varianza de $Y=|(N-p)\cap\ell|$ en una recta uniforme $\ell$ del plano,
$$\mathbb E Y=\gamma(u+1)\to\infty,\qquad \operatorname{Var}Y=\gamma(1-\gamma)u\le \mathbb E Y.$$
Luego una fracción $1-o(1)$ de las rectas tiene al menos dos puntos de $N-p$. Al excluir las $u+1$ que pasan por $p$ queda $e=(1-o(1))u^2$.

## 2. Desperdicio de la primera ronda

Las ofertas coinciden con las longitudes de las filas superiores. La parte regular desperdicia a lo sumo $u_0-u_1\le1$. Si ningún nivel es regular, la ronda termina el proceso. En caso contrario hay a lo sumo $J\le u$ pedidos de salida positivos distintos. Como en el apartado 3 de RESULTADO, podemos estimar el costo total asignando la menor fila suficiente en orden creciente de los pedidos.

Si $g_2\le 9u/10$, tenemos $h\le9u/10$. Cada pedido cuesta a lo sumo $h$ de desperdicio por la cuenta de índices del mismo apartado. En total $V_1\le 1+0.9u^2$.

Si $g_2>9u/10$, al suprimir los $g_1-g_2$ huecos con $i\ge g_2$, los restantes están separados por al menos dos. En efecto, para $i<g_2$ al menos dos rayos contribuyen a $z_i-z_{i+1}$.
Sea $\rho$ el pedido número $j$ en orden creciente y $w$ la fila usada. Sea $x$ el menor entero positivo tal que $[x,w)$ sólo contiene huecos y reservas anteriores. Se cumple $x\le\rho$ por la elección de $w$, pues la parte regular sólo retiró filas superiores.
Si $x>1$, la fila de longitud $x-1$ está libre y lo estuvo durante todas las salidas anteriores. Luego cada reserva en $[x,w)$ proviene de un pedido al menos $x$, ya que se eligió siempre la menor fila suficiente. Si $x=1$ esto también vale.
Los $s$ pedidos correspondientes son distintos y menores que $\rho$, por lo que $s\le\rho-x$ y $s\le j-1$. Por el espaciado de los huecos,
$$w-x\le s+(w-x+1)/2+u/10.$$
Se deduce $w-\rho\le 2s+1+u/5-(\rho-x)\le j+u/5$.
Sumando, $V_1\le0.7u^2+O(u)$.

## 3. Cien rondas

Tomamos $C=100$. Si el proceso termina antes, ya tenemos las cadenas. En caso contrario las primeras $C$ rondas cuentan con filas suficientes, pues se retiran $O_C(u)$ y $k/u\to\infty$. Las ofertas son de al menos $k-O_C(u)$, que es mayor que $W/2$ para $u$ grande.
La validez de las cadenas sigue de (N2)–(N3) por RY, Lema 23.

Estimamos los costos de las rondas segunda a centésima. Si el proceso termina en una de ellas tampoco hace falta una cota. Suponemos entonces que el prefijo regular siempre es positivo.

- Cada pedido de salida en estas rondas proviene de un nivel que ya cobró al menos $W/2$. Como $E_i\le u\beta_i$, se tiene $\beta_i\ge W/(2u)\to\infty$. Los pedidos consecutivos de la misma ronda están separados por al menos $W/(2u)-C$, ya que los pagos regulares contiguos difieren a lo sumo en uno. Por RY, Lema 6, cada salida salta a lo sumo $h+J=O(u)$ huecos o reservas. Cada uno de ellos sólo puede ser saltado por pedidos en una franja de longitud $O(u)$, que contiene $o(u)$ pedidos por ronda. En total las salidas posteriores a la primera ronda desperdician $o(u^2)$.
- En la franja $[k-O_C(u),k]$ hay $o(u)$ reservas. En efecto, sus pedidos están en la franja ampliada por $h+J$ y también los de la primera ronda cumplen allí la separación anterior por $E_i\ge W/2$. Hay además $o(u)$ huecos en la franja. Si $z_i\ge W/2$, entonces $z_i-z_{i+1}=\#\{j\ne f:g_j>i\}\ge W/(2u)$. Por el mismo Lema 6, cada fila regular desperdicia $o(u)$, pues sólo cuentan los obstáculos de esa franja. Las diferencias $u_0-u_1$ aportan a lo sumo $C$.

En consecuencia $V_C\le0.9u^2+o(u^2)$. Si $i\ge u/25$, para $u$ grande resulta $i+1-\mathbb E Y\ge u/50$. La varianza da
$$E_i\le (u^2+u+1)\,\frac{\operatorname{Var}Y}{u/50}\le50W.$$
Si tal nivel siguiera activo habría pagado más de $100W/2$, imposible. Quedan $P\le u/25$ niveles.
Como $\sqrt{E_1}=O(u^{3/2})$, el presupuesto (1) de RESULTADO pide a lo sumo
$$0.9u^2+P(h+J+1)+o(u^2)\le 0.98u^2+o(u^2)<e.$$
T termina. El Lema 4 y el Teorema 1 de RY dan H. Esto contradice la sucesión supuesta y prueba la existencia de $A$. $\square$

El argumento no fija un valor numérico de $A$. Quedan fuera de esta prueba las restricciones con $W/u$ acotado por debajo del umbral.
