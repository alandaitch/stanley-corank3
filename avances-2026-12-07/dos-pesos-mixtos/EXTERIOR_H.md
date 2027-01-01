# Sacar la mayor exterior del tablero de H

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

Usamos [SALIDAS_H](SALIDAS_H.md), [FINAL_RAYOS](FINAL_RAYOS.md) y [RY, §§6 a 11](../../avances-2026-11-29/rayos/RESULTADO.md). Sea $Q=N-p$ de rango tres. Sus $W$ puntos se reparten en $t$ rayos por $p$, con tamaños sin $p$ denotados por $A=g_1\ge B=g_2\ge C=g_3\ge\cdots$. Las $e$ rectas que evitan $p$ se llaman exteriores. Su tamaño máximo es $H$ y el segundo es $H_2$, contando repeticiones. Basta estudiar $H\ge B+2$ y $H\ge4$. Entonces $t\ge H\ge4$.

## 1. Cambio de tablero

Elegimos como final de la torre cualquier rayo $f$ de tamaño $g_f\le H$. Sea $M$ una exterior de tamaño $H$. Ponemos
$$
 k=W-H,\qquad h=\max_{j\ne f}g_j-1,\qquad
 z_i=\sum_{j\ne f}(g_j-i)^+ .
$$
Las longitudes $z_1,\ldots,z_h$ decrecen estrictamente. La mayor, de existir, cumple $z_1=W-g_f-t+1\le k$.

**Lema.** En el tablero de $H$ filas de longitud $k$ y una de cada largo de $1$ a $k-1$, quitamos una fila de cada largo $z_1,\ldots,z_h$. Las demandas del tablero restante son las de las exteriores distintas de $M$ junto con el rayo $f$ si $g_f\ge2$. Si $g_f=1$ lo omitimos porque no aporta. Es decir,
$$
 D_i=\sum_{L\ne M\ \mathrm{exterior}}(|L|-1-i)^++(g_f-1-i)^+,\qquad
 J'=\max(H_2,g_f)-2 .
$$
El margen es $e-1+[g_f\ge2]$. Si se pagan esas demandas con las cadenas del tablero restante, vale H para todo peso excepcional sobre todo fondo común.

*Prueba.* En el tablero completo de $Q$ con recta final $M$, las demandas son $R_i=D_i+z_{i+1}$. Esto cuenta cada secundaria de tamaño al menos tres. Forzamos una cadena inicial con las etiquetas positivas $z_2,z_3,\ldots,z_h$. Para su primer nivel usamos **dos filas** de largos $z_2$ y $z_1$, ambas con pago $z_2$. Cada nivel posterior usa la fila de largo igual a la etiqueta. Si $z_2=0$, la cadena es vacía y simplemente descartamos la fila de largo $z_1$ si existe. El desperdicio es $z_1-z_2$, exactamente la cantidad de rayos de tamaño al menos dos distintos de $f$.

El margen del tablero completo es el número de rectas de $Q$ menos uno por RY, Lema 21. Es $e-1$ más el número de rayos de tamaño al menos dos. Al quitar las filas indicadas y restar los pagos correspondientes queda el margen del enunciado.

Sea una solución del tablero restante. Al añadir la cadena inicial, las cadenas pagan $R_i$ y usan filas distintas y suficientes, con dos por cada etiqueta inicial. Ponemos el ladrillo de la cadena forzada al final en la construcción de RY, Lema 4, aplicada a las capacidades $W-s$ del tablero completo. En el piso $1\le s\le k$ definimos
$$
 \lambda_s=1+\#\{i\ge2:z_i\ge s\}.
$$
La última parte mide $\lambda_s$ mientras $\lambda_s\ge2$ y al menos uno después. Se usa la misma regla del Lema 16 de RY. El afectado final se acorta en una unidad sin dejar otra detrás.

Hay al menos dos partes por piso. Cada ladrillo ordinario mide a lo sumo $J'+1<H\le W-s$. El forzado podría superar $H$ si $A>H$. Pero si $\lambda_s\ge2$, entonces $s\le z_{\lambda_s}\le W-g_f-\lambda_s$, pues algún rayo distinto de $f$ tiene más de $\lambda_s$ puntos. Por eso también $\lambda_s<W-s$. Esta verificación permite usar $M$ incluso si no es máxima de $Q$.

Los cortes dan el ideal puro de serie $h(Q^*)$ por el balance de RY, Lema 0. Para el pegado elegimos la torre mixta de RY con $\theta=2$. En la parte alta $s\le z_2$ se tiene $j_s=\lambda_s$. En la baja $j_s\le1$. Todas las esquinas defectuosas están en la parte alta, con valor al menos dos. Además $k\le W-g_f$. Así la prueba del Teorema 17 de RY da las inclusiones del Lema 14. Solo se usaron la posición del ladrillo, su tamaño y las dos partes por piso ya verificadas. La [dilatación](../h-salto/ASINTOTICO.md) da los dos pesos arbitrarios. $\square$

## 2. Algoritmo con créditos en el tablero reducido

Si $J'=0$ no hay pagos. Si $J'\ge1$, al inicio quedan al menos $H-1\ge J'+1$ filas de longitud $k$, incluso si se quitó una con $z_1=k$. El prefijo regular termina en el mayor $b'$ con $D_{b'}\ge k$, o en cero. Si $b'=0$, la primera ronda termina el algoritmo. En lo que sigue $b'\ge1$.

Las pruebas de [vida](REVISION_CREDITO_VIDA.md) y [flujo](REVISION_CREDITO_FLUJO.md) se adaptan con las siguientes precisiones.

- Cada miembro de la lista de demandas es una recta de $Q$ distinta de $M$. Si $v=D_i-D_{i+1}$, las $v$ activas suman al menos $D_i+iv$ incidencias fuera de $M$. Las repeticiones cuestan a lo sumo $\binom v2$. Queda $D_i-k\le\binom v2-iv$, suficiente para las diferencias y todos los créditos de SALIDAS_H.
- Tenemos $k\ge h+J'$. En efecto, usemos el mayor rayo distinto de $f$, de tamaño $h+1$. La unión de éste, $M$ y la recta de tamaño $J'+2$ de la lista de demandas pierde a lo sumo tres puntos al sumar sus tamaños.
- En un supuesto primer fallo quedan $m\le p'$ filas y hubo $z\le J'-p'$ reservas. Si aún queda una fila de tamaño $k$, quedan al menos $k-1-h-z\ge p'-1$ filas de tamaños menores porque no pudieron retirarse regularmente. Así solo puede quedar una copia de $k$. La cuenta del área libre usa únicamente que todos los largos libres son distintos. Se conserva, incluso en el caso de igualdad. Si se retiró $z_1=k$, basta contar como huecos las longitudes estrictamente menores que $k$.
- El salto estricto de la frontera duplicada no ocurre en la primera ronda. Por tanto basta contar $\lfloor\sqrt{b'\beta_1-1}\rfloor=\lceil\sqrt{b'\beta_1}\rceil-1$ saltos, donde $\beta_1=D_1-D_2\le e$. Esa unidad de ahorro compensa la posible pérdida de uno en el margen.

En particular podemos usar (3) y (4) de SALIDAS_H con $e$ en el lado izquierdo, $J'$ en vez de $J$, $b'$ en vez de $b$ y el multiconjunto de demandas nuevo. Se usa $\kappa_*=\lceil\sqrt{b'\beta_1}\rceil$ como allí. Para la partida regular $P$ se puede tomar $Y=B-1$ si $f=4$ o si $f=1$. En el primer caso los $A-B$ huecos consecutivos inferiores no se cobran en fronteras regulares. En el segundo hay a lo sumo $B-1$ huecos en total. Las cotas para $Z(j)$ deben calcularse con los rayos que quedan en cada elección.

Aunque SALIDAS_H deduce allí $b\le J-2$, las pruebas de (3) y (4) también sirven cuando $n=J'-b'$ es cero o uno. Con cero no hay reservas iniciales y $V=0$. Con una sola, el intervalo entre el pedido y la fila no contiene reservas anteriores y el costo es a lo sumo $Z(0)$. En el caso $b'=J'$ tomamos $D_{b'+1}=0$ en la cuenta de la primera frontera. El argumento del crédito adicional solo necesita $B\ge4$ en el uso que sigue.

## 3. Una consecuencia

**Corolario.** Además del caso de SALIDAS_H, vale H si $H_2\le B+1$.

*Prueba.* Basta tratar $H\ge B+2$. Usamos el cambio de tablero con $f=4$. Así $J'\le B-1$. Si queda prefijo de tamaño $b'\ge1$, en el tablero ordinario de cuarto rayo se tiene $E_{b'}\ge W-H+(H-1-b')-(g_4-1-b')^+\ge W-\max(g_4,b'+1)$. De hecho la diferencia añadida es $H-\max(g_4,b'+1)$. Por SALIDAS_H, §2, o bien el pegado ya funciona o bien $C\ge b'+3$. Con $b'\le B-3$ por esa desigualdad, las §§3 a 5 de esa nota valen con los parámetros de §2. Al subir $J'$ a $B-1$ en la §5 solo se requiere $b'\le J'\le B-1$ y la cota $C\ge b'+3$. $\square$

**Límite.** El argumento de §3 usa $J'\le B-1$ para estimar la suma de $Z(j)$. Si dos exteriores superan $B+1$, ese paso ya no está justificado. No basta con suprimir la mayor exterior de la lista sin cambiar el tablero. Hay que retirar la fila extra de largo $z_1$ al pagar $z_2$ dos veces.

[Revisión independiente del cambio de tablero](REVISION_EXTERIOR_H.md).
