# Varias excepciones colineales. Un criterio por la longitud de los rayos

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

Consideramos una sucesión de matroides simples de rango tres. En una recta L distinguimos un número **fijo** $r\ge2$ de puntos. Los marcados admiten pesos independientes y todos los demás tienen un mismo peso w. Todos los pesos son enteros positivos. Si $r=2$, los dos puntos se pueden elegir en cualquier lugar.

Usamos las [torres MT](../../avances-2026-11-29/algoritmo-t/TEOREMA_MT.md), con la [extensión a fondo w](MT_DENSO.md). Sean k el número de puntos fuera de L, $u_0$ el número de puntos no marcados en L y e el número de rectas distintas de L que evitan todos los marcados. Las llamamos remanentes. Ponemos $u=\sqrt e$. Para cada marcado v, un rayo es una recta por v distinta de L, y su tamaño g cuenta sólo sus puntos fuera de L.

**Teorema.** Supongamos $u\to\infty$, $k/u^2\to\gamma>0$, y que toda recta tiene $O(u)$ puntos. Usamos los parámetros siguientes.

* $j$ es el límite superior del mayor tamaño remanente dividido por u. Ponemos $t=\min(j,\sqrt\gamma)$.
* Para cada marcado v suponemos que su mayor rayo mide a lo sumo $(a_v+o(1))u$. Elegimos $0\le d_v\le a_v$ de modo que para cada $\varepsilon>0$ la cantidad de rayos de tamaño al menos $(d_v-\varepsilon)u$ tiende a infinito. Siempre sirve $d_v=0$.
* Ponemos $l_v=a_v-d_v$, $l=\sum_v l_v$ y $B=\sum_{v<v'}l_vl_{v'}$ en cualquier orden de los marcados.

Si
$$B+jl+jt-t^2/2<1,\tag{1}$$
a partir de cierto índice vale Stanley para todos los pesos indicados. En particular, si cada marcado tiene una cantidad divergente de rayos arbitrariamente próximos a su máximo en escala u, basta tomar $l_v=0$ tras pasar a subsucesiones. En tal caso vale Stanley sin otra condición en los tamaños relativos.

## 1. Geometría

Sea Q la restricción a los $W=k+u_0\sim\gamma u^2$ puntos ordinarios. Las rectas de Q que no son remanentes suman como máximo $rk+u_0$ incidencias, pues por cada marcado los rayos particionan el exterior. Si M es una recta máxima de Q, de K puntos, las demás rectas que la cortan contienen en total $K(W-K)$ incidencias fuera de ella. Entre las remanentes que la cortan tenemos al menos $I=K(W-K)-O(u^2)$ incidencias externas. Si estas cantidades por recta son $m_i$, se cumple $\sum m_i(m_i-1)\le (W-K)(W-K-1)$ contando pares fuera de M. Por Cauchy,
$$\left(\sum m_i\right)^2\le e\left((W-K)(W-K-1)+\sum m_i\right).$$
Como $\sum m_i\le K(W-K)=O(u^3)$, sale $K\le(1+o(1))u$. En particular $j\le1$. Las rectas no remanentes aportan $O(u^3)$ pares ordenados, así que
$$\sum_{\rm rem}|F|^2=(\gamma^2+o(1))u^4.$$
En particular $0<\gamma\le1$. Hay $\Omega(u^2)$ remanentes de longitud al menos $\gamma u/2$. Para los niveles $i\le\gamma u/4$ la demanda $E_i=\sum_{\rm rem}(|F|-1-i)^+$ es de orden $u^3$. Escribimos $J=\max_{\rm rem}|F|-2$ y $\beta_i=E_i-E_{i+1}$.

## 2. Costo de separar los huecos

En la torre de v los huecos son los enteros positivos $z_c(v)=\sum(g-c)^+$, $c\ge1$. Sucesivamente, en orden creciente de valor, mandamos cada hueco a la primera longitud libre mayor o igual. Sean Z el conjunto resultante y S el desplazamiento total. Mostraremos
$$S\le (B+o(1))u^2,\qquad
|Z\cap I|\le(l+o(1))u\quad\text{para todo intervalo I de longitud }O(u).\tag{2}$$

Fijemos $\varepsilon>0$. En la lista de cada marcado separamos como primer segmento los índices $c\ge (d_v-\varepsilon)u$, en orden de longitud creciente. Son a lo sumo $(l_v+\varepsilon+o(1))u$. El resto tiene distancias que tienden uniformemente a infinito, pues $z_c-z_{c+1}$ cuenta los rayos con más de c puntos. Estos últimos huecos suman $o(u)$ en cualquier intervalo de longitud $O(u)$, con r fijo. El traslado de cualquier hueco es de a lo sumo el número total de huecos, $O(u)$. Esto prueba la segunda cota al hacer $\varepsilon\downarrow0$.

Para la primera cota, el orden de inserción no altera el conjunto ocupado. Al insertar dos valores $x\le y$, si sus primeras posiciones libres difieren se ocupan esas dos, y si coinciden se ocupan esa posición y la siguiente libre. Insertamos primero los segmentos iniciales, un marcado entero por vez. El costo de cada hueco de un nuevo marcado es a lo sumo el número de huecos de los anteriores. En efecto, sus longitudes originales son estrictamente crecientes. Cerca de la posición asignada, la racha ocupada que se salta puede contener huecos propios anteriores, pero cada uno de éstos empezó en una posición distinta estrictamente menor que la longitud pedida. Contando desde el comienzo de la racha contigua, su número se descuenta de esa distancia. Equivalentemente, en la lista libre creciente, la posición de índice x tiene valor a lo sumo x más el número de huecos anteriores y admite el pedido x. Los pedidos crecientes del mismo marcado pueden asignarse a esos índices. La regla voraz no gasta más. Esto da el producto cruzado de los tamaños de los segmentos.

Insertamos al final los huecos restantes. Cada uno se desplaza $O(u)$. Para los que empiezan en $[1,Cu]$ la cantidad es $o(u)$ para toda C fija. Para justificar la cota también si hay segmentos iniciales lejos de cero, consideremos las rachas contiguas del conjunto ocupado **final**. Cada hueco cuyo pedido pertenece a una racha se asigna en ella. Una racha de longitud L cuesta a lo sumo L por cada uno de estos últimos pedidos. En cada racha, de longitud $O(u)$, hay uniformemente $o(u)$ pedidos de los segmentos restantes. La suma de L sobre las rachas es $O(u)$. El costo añadido es $o(u^2)$. Al bajar $\varepsilon$ a cero se obtiene (2).

Todos los huecos quedan debajo de $k-1$. En efecto, el mayor original de cada marcado está a distancia al menos $k/K=\Omega(u)$ de k. En cualquier franja $k-O(u)$ hasta k hay sólo $O(1)$ pedidos, pues para $z_c\ge k/2$ se tiene $z_c-z_{c+1}\ge k/(2K)$. Una racha que alcanzara $k-1$ tendría longitud $O(u)$ y sólo $O(1)$ pedidos. Es imposible. En esa franja hay también sólo $O(1)$ posiciones ocupadas.

MT-Tablero da holgura $e-S$ para las filas de longitud k con multiplicidad $u_0$ y las longitudes $1,\ldots,k-1$ salvo Z. Si $u_0=0$ se empieza con una sola fila máxima de longitud $k-1$. Todas las etiquetas de una cadena que quedan debajo de k deben ser distintas.

## 3. Inicio comprimido y continuación sin comprimir

Aplicamos las primeras C rondas de [T](../../avances-2026-11-29/rayos/RESULTADO.md) con las ofertas comprimidas. C se elige fijo, suficientemente grande. En esas rondas se eliminan $O_C(u)$ filas. Las ofertas están entre $k-O_C(u)$ y k. Hay filas de sobra. Los niveles hasta $\gamma u/4$ sobreviven y todos los que cobraron regularmente tienen $\beta_i\ge (k-O_C(u))/K=\Omega(u)$. Las diferencias de ofertas contiguas valen cero o uno. Por tanto las diferencias entre demandas que sobreviven son positivas, incluso tras recortar ceros. Para las salidas de cada ronda, el resto que sigue al último nivel regular es menor que su oferta. Los siguientes son estrictamente decrecientes y las ofertas bajan a lo sumo uno. Cada resto cabe en la fila de su índice y la asignación voraz preserva la factibilidad. Esta prueba evita pedir (N2) en la punta del tablero.

Sea P el número de niveles al cabo de C rondas. Para cada $\eta>0$ fijo se puede elegir C de modo que
$$P\le(t+\eta+o(1))u.$$
En efecto, para f remanentes con I incidencias, $I^2\le W(f^2+I)$ contando intersecciones. En las de longitud al menos $(\sqrt\gamma+\eta)u$, $f\le I/((\sqrt\gamma+\eta)u)$ implica $I=O_\eta(u^2)$. La demanda en ese rango queda agotada tras C rondas si C es suficientemente grande.

El desperdicio de las C rondas es a lo sumo
$$V_C\le (J-P)(l+o(1))u+o(u^2).\tag{3}$$
En la primera ronda los pedidos de salida son estrictamente crecientes si se procesan al revés. Cada uno salta a lo sumo $(l+o(1))u$ lugares. Para verlo, como en [el caso ralo](RALO_GENERAL.md), desde el comienzo x de la racha ocupada hasta la posición asignada w solo hay huecos y reservas de pedidos anteriores. La parte regular retiró las filas superiores. Si el pedido es $\rho$, las reservas de la racha son a lo sumo $\rho-x$. Luego $w-\rho$ se acota por los huecos del intervalo, que mide $O(u)$. Se aplica (2).

En las rondas segunda a C, los pedidos contiguos de salida están separados por $\Omega(u)$ porque los niveles ya pagaron una oferta grande. Cada obstáculo puede ser saltado sólo $O_C(1)$ veces, pues el salto máximo es $O(u)$. Así todas estas salidas cuestan $O_C(u)$. También las reservas en la franja superior de longitud $O_C(u)$ son $O_C(1)$, aplicando la misma separación a los pedidos grandes incluso en la primera ronda. En esa franja había $O_C(1)$ huecos. Por el Lema 6 de T la compresión cuesta $O_C(1)$ por fila y las diferencias $u_0-u_1$ de las ofertas cuestan a lo sumo C en total. Esto demuestra (3).

Pasamos al [algoritmo D original](../../avances-2026-11-29/algoritmo-t/TEOREMA_OD.md) con los P niveles restantes. Aplicamos el [lema de cambio](CAMBIO_OD.md). La razón para el cambio es que D paga las longitudes reales de las filas. Así, los huecos dispersos cuestan poco. Aquí $\beta_i\ge C\gamma u/2$ para cada superviviente, $E_i\le K\beta_i$ y las diferencias residuales son al menos $\beta_i-C$ para $i\ge2$. La demanda máxima es $O(u^3)$. El total de huecos y reservas es $O(u)$ con constante independiente de C. Al subir C si hace falta, valen las condiciones de descenso.

Para aplicar (OD-0) al tablero que queda, cada intervalo con a lo sumo P posiciones disponibles mide $O(u)$ y contiene a lo sumo
$$A=(l+o(1))u+J-P$$
huecos y reservas. Esto incluye el intervalo inferior hasta la posición libre de índice P. La cota (2) trata los huecos originales y hubo a lo sumo $J-P$ reservas. El costo de OD es entonces a lo sumo $\binom P2+PA+o(u^2)$, ya que $\kappa=O(u^{3/2})$. Sumando S y (3), y poniendo $y=P/u$, el costo total dividido por $u^2$ es a lo sumo
$$B+jl+jy-y^2/2+o(1).$$
Como $y\le j+o(1)$, al hacer $\eta\downarrow0$ basta (1). Se eligen primero las constantes con margen y luego se toma u grande. Las cadenas dan MT, y con ello la conclusión para cualquier peso común y cualesquiera pesos marcados. $\square$

## 4. Restricciones de planos proyectivos

Sea q el orden del plano, y supongamos $k/q^2\to\gamma>0$. Las remanentes son $q^2+O_\gamma(q)$, porque una recta aleatoria contiene en promedio $(\gamma+o(1))q$ ordinarios y la varianza es $O(q)$, como en [la cuenta para planos](RESULTADO.md). Se descartan $O_r(q)$ rectas por marcados. Por tanto $u\sim q$ y $j\le1$. Para cada marcado sirven $a_v=1$ y $d_v=\gamma$, pues los q rayos originales suman k y cada uno tiene como máximo q puntos.

Aquí se puede usar **$t=\gamma$** en la cota de P. Para cada $\eta>0$ la suma de los excesos de longitud sobre $(\gamma+\eta)q$ es $O_\eta(q^2)$ por la misma varianza. Basta aumentar C. Así resulta suficiente
$$\binom r2(1-\gamma)^2+r(1-\gamma)+\gamma-\gamma^2/2<1.$$
Para **dos puntos de pesos arbitrarios** basta $\gamma>3-\sqrt5$, aproximadamente $0,764$. En concreto, cualquier cota inferior fija de densidad estrictamente mayor que ese número sirve a partir de cierto orden, pasando a subsucesiones para fijar el límite. Se pueden eliminar libremente los demás puntos de la recta por los dos elegidos.

Si todos los rayos de los marcados tienen a lo sumo $(\gamma+o(1))q$ puntos fuera de L, vale la conclusión para **cualquier densidad positiva fija**. Más generalmente, basta que alrededor de cada marcado una cantidad divergente de rayos se aproxime a su máximo en escala q. En esos casos $l=0$ y el costo normalizado es a lo sumo $1/2$.
