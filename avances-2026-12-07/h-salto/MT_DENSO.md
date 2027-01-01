# Varios pesos colineales en restricciones de planos

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Sea una sucesión de planos proyectivos finitos de orden $q\to\infty$, con una recta distinguida L y $r\ge2$ puntos marcados en L. Se permiten eliminar puntos no marcados. Sean D las eliminaciones fuera de L y N la restricción resultante. Si
$$r^2(q+D)=o(q^2),\tag{1}$$
a partir de cierto índice se cumple Stanley para cualquier peso entero positivo en cada marcado y cualquier peso común entero $w\ge1$ en todos los demás puntos. En L se permite borrar incluso todos los puntos no marcados.

En particular, para cualesquiera dos puntos marcados basta $D=o(q^2)$ tomando L por esos puntos. Lo mismo vale para un número fijo de marcados colineales. La afirmación permite planos no desarguesianos. No exige que los pesos superen a w.

Usamos [MT](../../avances-2026-11-29/algoritmo-t/TEOREMA_MT.md), [OD](../../avances-2026-11-29/algoritmo-t/TEOREMA_OD.md) y el [balance de pilas con espesores](../../avances-2026-11-28/estrategia/PROPUESTA.md). El caso de planos completos con fondo unitario ya está tratado en MT, con cotas explícitas más fuertes. Aquí interesa tolerar eliminaciones arbitrarias bajo (1).

## 1. El fondo común en el criterio MT

Esta parte vale para cualquier geometría donde se satisfacen (M1)–(M3) de MT. Empezamos por la pila de MT con pesos unitarios y fijamos las posiciones de sus ítems, la arena y las decisiones de cada transición. Al multiplicar todos los espesores y anchos por w, se dilata el ideal por bloques de lado w. La serie pasa a ser $[w]_y^3H_N(y^w)$, precisamente la de la expansión uniforme, como en [ASINTOTICO](ASINTOTICO.md).

Ahora mantenemos el espesor w y cambiamos el ancho de cada torre v en cada piso s de $w+w j_s(v)$ a $a_v+w j_s(v)$, con $a_v\ge1$ arbitrario. Las demás partes no cambian. Si la masa total pasa a ser n, el piso s suma $n-sw$. Cada torre permanece positiva en todos los pisos. Si pierde w, antes medía al menos $a_v+w$. En la regla de MT cada ítem afectado de ancho b se sustituye por $(b-w,w)$ y después se borra la última pieza de ancho w del último afectado. Si muere una cadena, las dos piezas de ancho w pasan a ser arena antes del borrado. Si no hay afectados, se borra una pieza de arena de ancho w. Las piezas de torre están identificadas aun si coinciden en ancho con la arena. Quedan ventanas de ancho w, pues antes del borrado sólo se introducen cortes a distancia w por la izquierda de extremos anteriores, y a su derecha todos los cortes se desplazan w. Se mantienen al menos dos partes por piso.

En el balance (N) del Lema 1 de pilas con espesores, el aporte de una torre a la diferencia de conteos de partes es
$$\begin{aligned}
&\sum_s\big([\mu=a_v+w(j_s(v)+1)]-[\mu=a_v+w j_s(v)]\big)\\
&\qquad=\sum_i[\mu=a_v+w g_i(v)]-(d_v-1)[\mu=a_v].
\end{aligned}$$
Aquí $d_v-1$ cuenta los rayos con puntos fuera de L y la suma se toma sobre esos rayos. En efecto, el multiconjunto de valores $j_s(v)$ reúne un descenso $g_i(v)-1,\ldots,0$ por rayo fuera de L. El lado derecho es exactamente el aporte de esas rectas y ese punto a la lista firmada de masas. Las rectas distintas de L no contienen dos marcados. El término de masa final cambia en ambos lados por la nueva masa de L. Los conteos de partes por piso y todos los demás términos son invariantes. El balance sigue cumpliéndose y demuestra la extensión de MT a w independiente.

## 2. Filas disponibles y separación de los huecos

Volvemos al plano. Trabajamos con fondo unitario hasta aplicar el apartado 1. Escribimos $k=q^2-D\sim q^2$ y $u_0$ para la cantidad de puntos no marcados que quedan sobre L. Para cada marcado v contamos los q tamaños $g_i(v)$ de sus rayos fuera de L, permitiendo ceros en las fórmulas de suma. Se tiene
$$\sum_i(q-g_i(v))=D,\qquad z_c(v)=\sum_i(g_i(v)-c)^+.$$
Los ceros no producen descensos en la torre. Sea $\mathcal M$ el multiconjunto de todos los $z_c(v)>0$ para $c\ge1$. Tiene a lo sumo $rq$ elementos. El mayor es a lo sumo $k-q+D/q$, pues a lo sumo $D/q$ rayos por centro quedaron vacíos.

Ponemos $B=r(1+D/q)$. Por (1), $B=o(q)$, $r=o(\sqrt q)$ y $rqB=o(q^2)$. En cualquier intervalo de $L'$ enteros hay a lo sumo
$$O(B+rL'/q)\tag{2}$$
elementos de $\mathcal M$, con multiplicidades. En efecto, $z_c(v)-z_{c+1}(v)$ es el número de tamaños mayores que c. Si $q-c>2D/q$, más de la mitad son mayores que c, pues cada uno de los restantes exige al menos $q-c$ eliminaciones. Las excepciones son a lo sumo $1+2D/q$ índices por centro. Esto prueba (2).

Ordenamos $\mathcal M$ de menor a mayor y trasladamos cada elemento a la primera posición libre mayor o igual. El desplazamiento máximo es $O(B)$. Para comprobarlo, escribimos los elementos ordenados como $m_1,\ldots,m_h$. La posición asignada al j-ésimo es $\max_{i\le j}(m_i+j-i)$ por la regla recursiva. Aplicando (2) al intervalo $[m_i,m_j]$ resulta $j-i\le O(B)+O(r/q)(m_j-m_i)$, con coeficiente de $m_j-m_i$ menor que uno para q grande. Por lo tanto los huecos resultantes Z están en $[1,k-2]$ y satisfacen también (2), ampliando el intervalo por $O(B)$. El gasto total de desplazamiento es $O(rqB)=o(q^2)$.

Sea $\mathcal L$ el conjunto de rectas remanentes de MT, que no pasan por marcados y son distintas de L. Las cantidades $e=|\mathcal L|$, $J=\max_{F\in\mathcal L}|F|-2$, $E_i=\sum_{F\in\mathcal L}(|F|-1-i)^+$ y $\beta_i=E_i-E_{i+1}$ satisfacen
$$e\sim q^2,\qquad J\sim q,\qquad J\le q-1.$$
En efecto, entre las $q^2+q$ rectas originales distintas de L, sólo $rq=o(q^2)$ pasan por marcados. Las pérdidas de puntos contadas sobre todas ellas suman a lo sumo $(q+1)D+q(q+1)$. Por tanto para cada $\eta>0$ fijo todas salvo $o(q^2)$ conservan al menos $(1-\eta)q$ puntos. Cada una de esas rectas induce una recta distinta de N.

El tablero tiene $u_0$ filas de tamaño k y una de cada tamaño menor que k salvo los huecos Z. Su holgura es $e-o(q^2)=(1-o(1))q^2$ por el conteo de pares de MT, Lema MT-Tablero. Si $u_0=0$ se usa el mismo conteo, que no requiere filas de tamaño k, y se aplica OD con tope $k'=k-1$ y una fila de ese tamaño. Si $u_0>0$ se toma $k'=k$. En ambos casos (N1) vale porque $h+J+1=o(q^2)$. Al final, para cada piso s el número de filas de largo al menos s es a lo sumo la capacidad real de MT por haber movido los huecos hacia arriba. Cuando $u_0=0$, ambas cantidades son cero en $s=k$. El posible empate en $k'<k$ no ocurre porque sólo hay una fila de ese largo. Así las cadenas de OD cumplen (M1)–(M2) también en esta variante, y (M3) vale por $r\ge2$.

## 3. Presupuesto OD

Aplicamos (OD-0), sin descontar la primera ronda. En cualquier intervalo con a lo sumo J enteros ajenos a Z hay $O(B)$ huecos. En efecto, si hay H huecos, (2) da $H\le O(B)+O(r/q)(H+J)$ y $rJ/q\le r\le B$. Esto acota tanto $h_{\rm low}$ como $c_{\max}(s)$ para $1\le s\le J$ en OD.
Además $\kappa_0\le\sqrt{E_1}=O(q^{3/2})$. Para todo $1\le p\le J$ el costo de (OD-0) es a lo sumo
$$\binom J2+O(q^{3/2}+rq+qB)=(1/2+o(1))q^2.$$
Es estrictamente menor que la holgura. Falta verificar la ronda inicial y el descenso.

## 4. La primera ronda y el descenso

Escribimos $f_0\ge f_1\ge\cdots$ para las filas del algoritmo D original de OD. Para $i\le J$ se tiene $f_i\ge k-O(rq)\sim q^2$. Usamos dos estimaciones.

1. Para $i\le q/2$, $\beta_i=(1-o(1))q^2$ por el conteo de pérdidas. Más generalmente, si $q-i\ge 8(1+D/q)$, hay $\Omega(q^2)$ rectas remanentes con al menos $i+2$ puntos. En efecto, cada recta que no alcanza ese tamaño perdió al menos $q-i$ puntos. Dividiendo el total de pérdidas por $q-i$ se excluye a lo sumo $(q+1)q/8$ de ellas, antes de descartar las $rq$ rectas de marcados.
2. Si $q-i<8(1+D/q)$ y $E_i\ge q^2/2$, entonces
$$\beta_i\ge E_i/(q-i)\ge q^2/\big(16(1+D/q)\big),$$
porque una recta aporta a lo sumo $q-i$. Esta última cota dividida por $rq$ tiende a infinito por (1).

Por tanto, para todo nivel con $E_i\ge q^2/2$, se cumple uniformemente $\beta_i/(rq)\to\infty$.

Sea $P_1$ el prefijo regular de la primera ronda. Para cada $\eta>0$ fijo, los niveles hasta $(1-\eta)q$ tienen demanda de orden $q^3$, considerando las rectas de tamaño al menos $(1-\eta/2)q$. Así $P_1\sim q$. Los pagos regulares son las longitudes $f_i$. Las diferencias entre pagos vecinos son $O(rq)$, mientras que para $2\le i\le P_1$ las diferencias de demandas son $\beta_{i-1}\ge\beta_i\gg rq$ en el sentido de cociente divergente. Tras pagar queda descenso estricto, con a lo sumo un cero al final, que se recorta.

Si hay salidas, la primera demanda de salida es menor que $f_{P_1+1}$. Para las siguientes también se tiene $E_i<f_i$. Mientras la demanda precedente alcance $q^2/2$, baja más que la diferencia entre las filas, por la estimación de $\beta_{i-1}$. Por debajo de ese umbral todas las filas hasta el índice J son suficientes. Cada salida puede entonces usar su propia fila y la regla de menor fila suficiente preserva la factibilidad por intercambio. La primera cadena es válida.

Sea $P$ el prefijo que queda después del recorte de ceros. Quedan $\Omega(q^2)$ filas. En la notación de OD-2 hay $h_2=O(rq)$ huecos y reservas y $P-i\le q$. Para $2\le i\le P$, las diferencias residuales son
$$d_i^{(1)}=\beta_{i-1}-(f_{i-1}-f_i).$$
La cantidad $c_2(i)$ de (D-gen) es a lo sumo $1+\sqrt{2E_i/(i+1)}$. Si $i\le q/2$, esta cota es $O(q^{3/2})$ frente a $\beta_{i-1}\sim q^2$. Si $i>q/2$, es $O(q)$ frente a $\beta_{i-1}/(rq)\to\infty$.
Cuando en la segunda ronda la fila $f_i^{(2)}$ aún mide $k'$, se tiene necesariamente $i=o(q)$ porque al principio había a lo sumo $q+1$ filas máximas y se usaron $P_1+1\sim q$ filas superiores. En ese rango $E_i$ es de orden $q^3$, así que el lado derecho que define $c_2(i)$ sigue siendo no negativo tras descontar $k'$. En todos los demás índices la positividad residual basta para que esté definido.

Esto verifica (D-gen) para todos los índices requeridos. El Teorema OD paga las demandas. El apartado 2 da los datos de MT y el apartado 1 admite cualquier peso común de fondo. $\square$

**Corolario uniforme.** Existe una constante absoluta $c>0$ tal que, para cualquier plano del enunciado, basta $r^2(q+D)\le c q^2$. Si no existiera, podríamos elegir para cada entero $m\ge1$ un contraejemplo con $r^2(q+D)\le q^2/m$. Esto fuerza $q\ge mr^2\ge4m$ y define una sucesión que satisface (1), contradicción.

Para dos puntos marcados se admite así una fracción fija positiva de eliminaciones fuera de su recta si q es suficientemente grande. La prueba no calcula c. Es analítica y no usa búsquedas computacionales. [Revisión independiente](REVISION_MT_DENSO.md).
