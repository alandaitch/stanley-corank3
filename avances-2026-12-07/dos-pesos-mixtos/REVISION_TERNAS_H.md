# Revisión independiente de la segunda pared con ternas

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [TERNAS_H](TERNAS_H.md), en particular §§3.1 y 4. La prueba hereda las partes asistidas por cómputo de H y de [DOS_BORDES](DOS_BORDES.md). No volví a ejecutar esos programas.

## 1. Las dos caras

Si $H\ge4$ hay al menos cuatro rayos por $p$. Un final primero o cuarto mide al menos $d$ por hipótesis. El final por $q$ mide exactamente $d$ cuando $d>0$ y tres si $d=0$. Así las proyecciones en el eje común entran en $[0,n-d)$ y la de $q$ llega al extremo cuando hace falta. En los procedimientos de §3, el tamaño que se resta de $n$ para obtener $k$ es al menos tres y al menos los dos finales. En §4 esto se cumple por maximalidad de $K$.

La transición en los pisos conserva simultáneamente ambos extremos mientras viven las cadenas. La primera parte afectada se acorta al comienzo de su bloque. Cuando la última parte pierde una unidad, no se inserta otra detrás. Por tanto cabe usar el último extremo para $p$ y el primero para $q$.

En la torre de §2, tras los $i$ descensos iniciales quedan $m-i$ valores dos. Si $i<m$, ocupan las posiciones $3i+1$ a $m+2i$. Para $L=0$ empiezan en uno y terminan en $m$. Para $L>0$ empiezan después de $L$ y terminan a más tardar en $P$, pues $2\lceil L/3\rceil\le L+1$. Los descensos iniciales empiezan a más tardar en $L$ si hay alguno. La torre mantiene el multiconjunto de las ternas. Solo un dos seguido de otro dos puede dar una esquina deficiente. Allí la parte extrema mide exactamente dos y la masa del piso es al menos tres. Esto da la coincidencia de alturas necesaria. Con $P=k$ se usan descensos completos y no hay deficiencias.

## 2. Tableros y cambio de final

Revisé el uso de [EXTERIOR_H](EXTERIOR_H.md) cuando $4\le H\le B+1$ y $g_4\le2$. La desigualdad $H\ge B+2$ de la introducción de esa nota no interviene en los siguientes pasos.

- Al quitar una exterior máxima se conservan las ternas de $q$ ajenas a $pq$. Se tiene $z_1=n-g_4-\#\text{rayos}+1\le n-H$. El pago duplicado de la cadena forzada y el margen son los de EXTERIOR_H.
- Si $J'>0$, la recta de tamaño $J'+2$ de la lista es otra exterior, pues $g_4\le2$. Junto con la retirada y el mayor rayo por $p$ se tienen tres rectas distintas. Sus uniones dan $k=n-H\ge A-1+J'$. Si $J'=0$ no hay pagos. Al principio hay al menos $H-1\ge J'+1$ filas máximas aun si $z_1=k$.
- Las incidencias de las rectas restantes fuera de la retirada dan la misma desigualdad de vida. Los $A-B$ huecos menores no cuestan en fronteras regulares. La pérdida posible de una unidad de margen se compensa porque $f_0=f_1$ al comienzo. El control de los huecos por $Z(j)$ solo usa los tres rayos mayores no finales.
- Si $b'\ge1$, se tiene $E_{b'}\ge n-\max(g_4,b'+1)$. En cada nivel anterior la demanda sube al menos uno y la cota derecha sube a lo sumo uno. Esto justifica la comparación con el prefijo de [SALIDAS_H](SALIDAS_H.md). Si falla el pegado de RY, queda $C\ge b'+3$. El cierre de SALIDAS_H solo aumenta los costes hasta $J'=B-1$ y usa $B\ge C\ge b'+3$.

La primera cadena ordinaria de estos tableros paga $k$ en nivel uno si la demanda alcanza. En [FINAL_RAYOS](FINAL_RAYOS.md), con $g_f\ge3$, basta $f_j\ge k-(j+1-g_f)^+$ en la primera ronda. Si el prefijo es vacío, los dos primeros pagos son $D_1,D_2$ con cero por ausencia. La diferencia cuenta las ternas de $q$ no finales y además una recta de tamaño al menos cuatro si $D_2>0$.

Para el prefijo de hasta un nivel de §3.2 no se necesita el crédito de ningún nivel superior tras la primera ronda. En el tablero de cuarto rayo la cota de FINAL_RAYOS usa $J'\le B-1$. En el de referencia con dos exteriores grandes, el coste adicional por reservas es $J-1$, el regular por huecos es $B-1$ y el de las salidas y filas finales a lo sumo $J(B-1)$. En $e=J(J+1)+B$, se cumple $\lceil\sqrt e\rceil\le J+1$. Entonces $\lceil\sqrt e\rceil+JB+B-2\le e$ por $B\le J$. Aumentar $e$ conserva la desigualdad. También vale la cuenta con $B=1$.

## 3. La segunda cadena de D′

En §4.1 la prueba de [vida con crédito](REVISION_CREDITO_VIDA.md) se aplica sin huecos. Su desigualdad de incidencias está en el Lema 1 de [D′](../../continuacion-2026-11-27/informe.md). La cota de desperdicio con ofertas auxiliares de la revisión, §5, es la que requiere el Lema 2 de D′. No pide que se elija el mismo prefijo. La primera ronda consume $J+1$ filas, incluidas dos para el nivel uno. Las salidas menores que $k$ se pagan sin exceso porque son distintas y estaba libre cada longitud menor.

Si $t\le K-3$ quedan dos filas de longitud $k$ como mínimo. Había $K+t$ filas de longitud al menos $k-t$ y se retiraron a lo sumo $K-1$. Por ello $f_t\ge k-t$. Para $l\le t$ se deduce $f_l\ge k-l$ porque las filas bajo $k$ tienen longitudes distintas. Si $l\ge2$, la recurrencia asegura $u_2\ge k-2$ y el crédito dos del nivel dos alcanza para $u_1=k$. Si $l=1$, sirve $f_1=k$. Si $l=0$, el primer nivel paga todo su resto. En consecuencia, si no se obtiene $P=k$, vale $P-L\ge R_1-R_2\ge m+1$.

## 4. La última fila máxima

En §4.2 el conteo de pares fuera de $L_0$ da $k\ge J(J+1)+1$, con $J=K-2\ge2$. El pago modificado en el último nivel consume la fila $k-J$ sin desperdicio. Se conservan dos filas máximas. La última diferencia de demandas baja en $J$ y sigue positiva. Para el Lema 23 de [RY](../../avances-2026-11-29/rayos/RESULTADO.md) comprobé los cuatro requisitos.

- Se cumple $k\ge J+2$. Las primeras $J+1$ filas son las dos máximas y las de largos $k-1,\ldots,k-J+1$. Así $f_J=k-J+1$.
- Antes del último nivel basta la cota de incidencias original. En el último se usa $v=R_J-J\ge k-J\ge2J+1$. Si $v\le2J+2$, entonces $v-2(k-J)\le0$. Si $v\ge2J+3$, entonces $\binom v2-Jv\ge v$. En ambos casos la cota requerida alcanza.
- El margen no pierde unidades. El Lema 1 de D′ da al menos $n-1=k+J+1$. Restar $\lfloor k/2\rfloor+\binom J2+2J$ deja $\lceil k/2\rceil+1-\binom{J+1}2\ge0$.

La primera oferta del resto en nivel uno es $k$ porque $f_J+J-1=k$. La primera demanda restante alcanza ese valor por $R_1\ge J R_J\ge2k$. Para la cara de $p$ la pérdida de una unidad en el último nivel solo afecta los pisos posteriores a $k-J$. Ningún descenso puro con valor $K-1$ empieza allí. Requeriría un rayo de tamaño $K$ y su descenso debe empezar a más tardar en $k-K+1=k-J-1$. Esto cierra la comprobación de los extremos y del pegado.

El resultado mantiene las hipótesis $d\le g_4$ y el límite de tres sobre los rayos de $q$ fuera de $pq$.
