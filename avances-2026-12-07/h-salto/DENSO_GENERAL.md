# H para espacios lineales con una cantidad lineal de rectas

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

**Proposición.** Sea N simple de rango tres, con un punto distinguido $p$, y sea $Q=N-p$ de rango tres. Escribí $W=|Q|$, $b+1$ para la cantidad de rectas de Q y $u=\sqrt b$. Para toda sucesión con $W\to\infty$, $W/b\to\gamma>0$ y recta máxima de Q de tamaño $O(u)$, a partir de cierto índice vale Stanley con todo peso en $p$ y peso uno en los demás puntos.

La prueba usa la [cadena con salto y el presupuesto diferido](RESULTADO.md), apoyados en el [tablero de rayos](../../avances-2026-11-29/rayos/RESULTADO.md), que abreviamos RY. No se requiere una inmersión en un plano proyectivo.

## 1. Rectas grandes y pequeñas

Supongamos una sucesión de contraejemplos. Se tiene $0<\gamma\le1$, pues $b+1\ge W$ por el argumento de rango de [D′, lema 1](../../continuacion-2026-11-27/informe.md). Si $K_*$ es el tamaño de la mayor recta de Q, entonces
$$K_*^2(W-K_*)\le b(W-1)$$
por Cauchy sobre las incidencias fuera de esa recta, como en [LAPIZ](LAPIZ.md). Por hipótesis $K_*=o(W)$, de donde $K_*\le(1+o(1))u$.

Para f rectas de Q con I incidencias totales, las multiplicidades $d_x$ de los puntos satisfacen
$$I^2\le W\sum_x d_x^2\le W(f^2+I). \tag{1}$$
La segunda desigualdad cuenta intersecciones de pares de rectas. Si las f rectas tienen longitud al menos $(\sqrt\gamma+\varepsilon)u$ para $\varepsilon>0$ fijo, entonces $f=O_\varepsilon(u)$. En efecto, $I\ge f(\sqrt\gamma+\varepsilon)u$ y $I\le fK_*$ dan
$$f\big((\sqrt\gamma+\varepsilon)^2u^2-W\big)\le WK_*$$
cuando $f>0$. Estas rectas aportan $O_\varepsilon(u^2)$ incidencias.

Para las longitudes $\ell$ de todas las rectas de Q vale
$$\sum\ell^2=W(W-1)+\sum\ell=(\gamma^2+o(1))u^4.$$
Definí
$$x_0=\frac{\gamma}{\sqrt{2-\gamma}}.$$
Para todo $0<x<x_0$, una fracción estrictamente mayor que $\gamma/2$, con margen fijo, tiene longitud mayor que $xu+2$. De lo contrario, en una subsucesión, la suma de cuadrados dividida por $u^4$ tendría límite superior a lo sumo
$$
(1-\gamma/2)x^2+(\gamma/2)(\sqrt\gamma+\varepsilon)^2.
$$
Se usó (1) para despreciar la cola superior. Al hacer $\varepsilon\downarrow0$ queda un valor estrictamente menor que $\gamma^2$, contradicción. Quitar todos los rayos por $p$ mantiene la cota con margen, pues son disjuntos en Q y hay solo $O_x(u)$ de tamaño mayor que $xu$.

Escribí $g_1\ge g_2\ge\cdots$ para los tamaños de los rayos sin $p$, y H para la longitud máxima de una exterior, recta que evita $p$. Hay al menos H rayos. Pasando a subsucesiones fijamos los límites
$$g_1/u\to a,\qquad g_2/u\to c,\qquad g_3/u\to c',\qquad H/u\to j.$$
Todos están en $[0,1]$ y $j\ge x_0$. Ponemos $t=\min(j,\sqrt\gamma)$.

## 2. Dos elecciones de recta final

Usaremos las dos elecciones siguientes, cada una cuando se indique.

* **I.** El rayo $f$ es el mayor. La recta final $L_0$ de Q es ese rayo si $g_1\ge H$, y en otro caso una exterior de longitud H.
* **II.** Si $g_3\le H$, elegimos como $f$ el tercero y como $L_0$ una exterior de longitud H. Esta exterior puede ser más corta que un rayo.

Sean $K=|L_0|$ y $k=W-K$. Usamos la notación $z_i,h,D_i,\Delta_i,R_i,J$ del [criterio finito](RESULTADO.md#1-salto-de-la-cadena-forzada). En particular, se excluyen de las secundarias los rayos distintos de f y quedan las rectas de la lista $\mathcal D$. En ambos casos $g_f\le K$, $J\le H-2$, $K\ge J+2$ y $k=(\gamma+o(1))u^2$. En la elección I, $h=g_2-1$. En la II, $h=g_1-1$.

Fijá $0<x<x_0$ y $q=\lfloor xu\rfloor$. Elegí
$$X=\left\lfloor\frac{k-z_{q+1}}2\right\rfloor,\qquad c_q=z_{q+1}+X.$$
La cadena usa k antes del nivel q y $z_{i+1}$ después, omitiendo los ceros. Los huecos son $c_q$ y los $z_i>0$ con $i\ge q+2$. Todos quedan por debajo de $k-\Omega_x(u^2)$. En efecto,
$$z_{q+1}\le W\max(0,1-(q+1)/K_*)\le k-\Omega_x(u^2).$$
Por la sección 1 con un valor intermedio entre x y $x_0$, para cierto $\eta>0$ se tiene
$$\Delta_q\ge(\gamma/2+\eta)u^2,\qquad D_q=\Omega_x(u^3),\qquad J>q.$$
La lista $\mathcal D$ conserva todas las exteriores salvo a lo sumo una. Las dos diferencias en el salto cumplen
$$
\delta_{q-1}=\Delta_{q-1}-(k-z_q)+X\ge\Delta_q-k/2-1,\qquad
\delta_q=\Delta_q-X\ge\Delta_q-k/2.
$$
Aquí $z_q\ge z_{q+1}$. Ambas son de orden $u^2$. Para cada una se puede tomar la diferencia misma como v en (N3) de RY. El costo cuadrático es de orden $u^4$ y las demandas son $O(u^3)$. También se cumple (N1), pues el número de huecos $H_0$ y J son $O(u)$.

Detallamos por qué la opción II funciona aun cuando $L_0$ no sea máxima de Q. La prueba del criterio finito utiliza la maximalidad en dos comparaciones.

1. Para (N2) alcanza que las primeras $J+1$ filas estén libres de huecos, lo que ya se probó. Quedan $K-q\ge2$ filas de largo k. El conteo de incidencias de (N3) vale para cualquier recta final.
2. Los ladrillos ordinarios tienen tamaño a lo sumo $J+1<K$. El forzado puede superar K, pero solo en pisos con $s\le c_q\le k-\Omega_x(u^2)$. Allí su tamaño $O(u)$ es estrictamente menor que $W-s$. En los demás pisos mide q, menor que K. Por eso nunca se ocupa un piso con una única parte. Para la torre mixta se tiene $z_{q+1}<k$ y $g_f\le K$, que son las condiciones de alcance de la prueba de pegado.

Esto justifica las dos elecciones bajo el presupuesto diferido. La holgura que se usa es b, pues el tablero de Q pierde exactamente las filas que paga la cadena forzada.

## 3. Costo tras un número fijo de rondas

Sea $\varepsilon>0$ fijo. Por (1), para $i\ge(\sqrt\gamma+\varepsilon)u$ la demanda $D_i$ es $O_\varepsilon(u^2)$. Elegimos una cantidad fija C de rondas suficientemente grande para que $Ck$ supere esa cota con margen de orden $u^2$. Cada oferta de esas rondas mide al menos $k-O_C(u)$, pues solo hay $O_C(u)$ retiros y huecos. Los $q$ primeros niveles siguen activos por la cota de $D_q$. Hay filas de sobra y las salidas son válidas por (N2) y (N3). Si P es el número de niveles que quedan, tenemos
$$q\le P\le(t+\varepsilon+o(1))u.$$

El desperdicio posterior a la primera ronda, hasta C inclusive, es $O_{C,x}(u)$. Damos los detalles para esta aplicación del [presupuesto](RESULTADO.md#2-presupuesto-después-de-varias-rondas). Todo nivel que sale en una de esas rondas superó q y cobró alguna vez al menos $k-O_C(u)$. Como $D_i\le K_*\Delta_i$, su $\Delta_i$ es $\Omega(u)$. Entre pedidos de salida de una ronda hay separación $\Omega(u)$, pues la diferencia de ofertas de niveles vecinos es cero o uno. Lo mismo vale para pedidos de la primera ronda situados a distancia $O_C(u)$ del tope. Cada salida salta a lo sumo $H_0+J=O(u)$ obstáculos. En las rondas de la segunda a C, cada obstáculo se salta $O_C(1)$ veces por la separación. En la franja superior de longitud $O_C(u)$ hay $O_C(1)$ reservas y ningún hueco original. Cada fila regular de esas rondas acumula solo $O_C(1)$ cargos por RY, lema 6. Esto prueba la cota.

En la primera ronda, sea n el número de salidas. Se tiene $n\le J-P$. Las ofertas iniciales coinciden con las longitudes de las filas superiores y no hay costo regular. Como en [las cotas (2) y (3)](RALO_GENERAL.md), valen
$$V_1\le nH_0,\qquad V_1\le n(n+1)/2+n(D+2),$$
donde D es la diferencia de longitudes entre los dos mayores rayos que quedan al excluir f. En efecto, los huecos $z_i$ están separados por al menos dos excepto por un tramo inicial de a lo sumo D longitudes contiguas. La supresión de índices pequeños i mantiene esa propiedad y el hueco adicional $c_q$ agrega a lo sumo una unidad al conteo en cada intervalo. Ese sumando cuesta a lo sumo dos por salida.

## 4. Comparación de presupuestos

Escribí $y=P/u$, y sea $H_0/u=l+o(1)$, $D/u=d+o(1)$. Dividido por $u^2$, el costo del presupuesto diferido es a lo sumo cualquiera de las dos expresiones siguientes, más $o(1)$:
$$
j l+jy-y^2/2,\qquad
j^2/2+y l+(j-y)d. \tag{2}
$$
En efecto, el costo después de las primeras C rondas es $y(l+j)-y^2/2+o(1)$ o menor, ya que $J/u\le j+o(1)$ y $\sqrt{\nu_1}=O(u^{3/2})$. Se suma a esto una de las dos cotas de $V_1$ con $n/u\le j-y+o(1)$.

Si cualquiera de estas cotas es estrictamente menor que uno con margen fijo, no puede haber contraejemplos en esa subsucesión. Podemos hacer primero $\varepsilon\downarrow0$ y luego $x\uparrow x_0$ en las cotas superiores continuas. Esto equivale a elegir las dos constantes con margen antes de tomar u grande.

En I tenemos $l=(c-x)^+$. Si $c\le x_0$, la primera cota de (2) tiene límite superior a lo sumo $1/2$, pues $0\le y\le j+o(1)$. Si $c>x_0$, la misma cota, creciente en y hasta j, obliga a
$$1\le c-x_0+t-t^2/2.$$
Por tanto
$$s:=1-c\le t-t^2/2-x_0. \tag{3}$$

Pasamos a una subsucesión según si $g_3\le H$ o $g_3>H$.

* Si $g_3\le H$, usamos II en la segunda cota de (2). Se tiene $l\le 1-x$ y $d=a-c\le s$. Como $y\le j+o(1)$ y $1-x-s=c-x>0$, el límite superior del costo es a lo sumo $1/2+t(1-x_0)+s(1-t)$.
* Si $g_3>H$, mantenemos I. Se tiene $l\le1-x$ y $d=c-c'\le1-j$. La segunda cota de (2) es a lo sumo $j-j^2/2+y(j-x)$ en el límite con x fijo. Al llevar x a $x_0$ resulta a lo sumo $1/2+t(1-x_0)$, que también sirve en la cota anterior.

En ambos casos, por (3) y $t\le\sqrt\gamma$, haría falta
$$
0\le 2t-\tfrac32t^2+\tfrac12t^3-\tfrac12-x_0
\le F(t):=2t-\tfrac32t^2+\tfrac12t^3-\tfrac12-\frac{t^2}{\sqrt{2-t^2}}.
$$

Para $0\le t\le1$ se cumple
$$F''(t)=-3+3t-\frac{8+2t^2}{(2-t^2)^{5/2}}\le-1.$$
En $t_0=13/25$, las cotas racionales $1.315<\sqrt{2-t_0^2}<1.316$ dan $F(t_0)<-0.0007$ y $|F'(t_0)|<0.02$. Así
$$F(t)\le F(t_0)+F'(t_0)^2/2<-0.0005.$$
La contradicción concluye la prueba. $\square$
