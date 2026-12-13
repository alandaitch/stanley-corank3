# Una pared de H frente a cualquier cantidad de ternas

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Enunciado

Sea $N$ simple de rango tres. Los centros $p,q$ tienen pesos propios arbitrarios. Los $n$ puntos de $Q=N-\{p,q\}$ tienen un peso común $w$. Los pesos son enteros positivos. Ponemos $d=|Q\cap pq|$. Cada recta por $p$ parte de un grupo de puntos de $Q$, su rayo, omitiendo los vacíos. Sean $A=g_1\ge B=g_2\ge C=g_3\ge g_4\ge\cdots$ los tamaños, incluido $d$ si es positivo. Usamos $g_4=1$ si hay menos de cuatro rayos.

**Teorema.** Si $d\le g_4$ y toda recta por $q$ distinta de $pq$ contiene a lo sumo tres puntos de $Q$, vale Stanley para el dual de la expansión. En particular basta la condición sobre los rayos de $q$ si $d\le1$. Las rectas que evitan ambos centros pueden tener cualquier tamaño.

Usamos [PARED_H](PARED_H.md). Para $Q$ de rango menor que tres basta [CUBO](../h-salto/CUBO.md). Podemos suponer que hay ternas en los rayos de $q$ fuera de $pq$. Sea $H$ el tamaño máximo de las rectas de $Q$ que no son rayos por $p$. Si $H\le3$ sirve [DOS_BORDES](DOS_BORDES.md). Suponemos $H\ge4$. Hay al menos cuatro rayos por $p$. En las construcciones trabajamos con peso uno en $Q$. Al final usamos la dilatación de PARED_H.

Los procedimientos de H usan el primer o el cuarto rayo final en la pared de $p$. Ambos tienen tamaño al menos $d$. En la pared de $q$ elegimos el rayo final de tamaño $d$ si $d>0$. Si $d=0$ elegimos una terna como final. Sea $m$ el número de ternas no finales de $q$. En todos los casos construiremos una pila de $Q$ en $k$ pisos, con $k\le n-3$ y $k\le n-d$. Usamos en extremos opuestos las dos paredes, como en DOS_BORDES, §§2 y 3. La pared de $q$ alcanza la arista de longitud $n-d$ si $d>0$. Por eso basta justificar para cada pared la inclusión de la cara y la cobertura de los maximales de grado menor que $n-2$.

## 2. La torre de las ternas

En el extremo de $q$ reservamos una cadena. Si sus dos primeras etiquetas son $P,L$ ponemos cero por las ausentes. Puede tener etiquetas posteriores. Su parte extrema mide al menos tres en los pisos $s\le L$, exactamente dos para $L<s\le P$ y al menos uno en los demás pisos no vacíos. La regla de transición de D′ conserva ese extremo mientras la cadena vive. El otro extremo está reservado para $p$.

**Lema.** Basta $P=k$, o bien
$$
 P\ge m,\qquad P\ge m+L+1\quad\text{si }L>0. \tag{1}
$$

*Prueba.* Para $P=k$ ponemos todos los descensos $2,1,0$ de las ternas, luego los $1,0$ de los pares y finalmente los ceros. Es una torre pura con valores a lo sumo dos. Si $P<k$ y se cumple (1), empezamos por $i=\min(m,\lceil L/3\rceil)$ descensos $2,1,0$. Si $i=m>0$, el último dos empieza a más tardar en $L$, pues $3m-2\le L$. Si $i<m$, ponemos a continuación $m-i$ doses seguidos. Están entre los pisos $3i+1>L$ y $m+2i\le P$. En efecto, $2\lceil L/3\rceil\le L+1$ y para $L=0$ basta $P\ge m$. Cerramos con $m-i$ descensos $1,0$ y añadimos los de los pares y los ceros. Para $m=0$ solo hacen falta estos últimos tramos.

Cada dos cabe bajo el extremo. Los únicos maximales deficientes provienen de doses seguidos, donde la parte extrema mide exactamente dos. Como $k\le n-3$, esa parte no llena el piso y la altura de la cara coincide con la de la pared. Se aplican los Lemas 14 y 15 de [RY](../../avances-2026-11-29/rayos/RESULTADO.md) en la forma de dos paredes de CUBO. $\square$

## 3. Los tableros con una cadena forzada

Las rectas exteriores en lo que sigue son las rectas de $Q$ que evitan $p$, incluso si se prolongan hacia $q$. Sea $e$ su cantidad y $H_2$ su segundo tamaño. Si falta, usamos dos. Las ternas de $q$ fuera de $pq$ son exteriores distintas.

En un tablero ordinario de [FINAL_RAYOS](FINAL_RAYOS.md) con rayo final $f$ de tamaño $g_f\ge3$, la primera oferta de nivel uno es $k=n-g_f$. En el tablero de [EXTERIOR_H](EXTERIOR_H.md) con $g_f\le H$, tenemos $k=n-H$ y la misma oferta $k$. En este último se quita una exterior de tamaño $H\ge4$, por lo que no se quita ninguna terna de $q$. Los tableros solo se usan con $g_f\ge d$.

En ambos casos reponemos la cadena de $p$ de [PARED_H, §1](PARED_H.md). Al extremo opuesto ponemos la primera cadena del algoritmo del tablero reducido. Sean $D_i$ las demandas de ese tablero. Si $D_1\ge k$, entonces $P=k$. Si $D_1<k$, la primera ronda tiene prefijo vacío y $P=D_1$, $L=D_2$. Las $m$ ternas aportan a $D_1-D_2$, y si $L>0$ aporta al menos una recta más. Así se cumple (1).

En particular, toda solución de H por un tablero de esos tipos sirve simultáneamente para $q$. Explicamos cómo usar siempre uno de ellos cuando el pegado directo de RY no resulta aplicable, y también en ciertas ramas en que podría serlo.

### 3.1. El posible final pequeño

En [SALIDAS_H](SALIDAS_H.md), con $4\le H\le B+1$, se usa el tablero ordinario de cuarto rayo. Si $g_4\le2$ lo cambiamos por el de EXTERIOR_H con ese mismo final. El lema de cambio de tablero y su análisis de créditos en §§1 y 2 valen también aquí. Solo usan $H\ge4$, al menos $H$ rayos, $g_f\le H$ y $J'=\max(H_2,g_f)-2\le H-2$. La parte forzada puede superar $H$, pero es estrictamente menor que el piso mientras vive, como allí se demuestra. La cota de incidencia usa una recta de la lista restante, la exterior retirada y el mayor rayo no final.

El cierre de EXTERIOR_H, §3, usa $J'\le B-1$. Si el prefijo llega a $b'\ge1$, las demandas exteriores ordinarias satisfacen
$$
 E_{b'}\ge n-\max(g_4,b'+1).
$$
Entonces el pegado directo de RY con el primer rayo funciona o $C\ge b'+3$ por SALIDAS_H, §2. Así sigue valiendo el mismo cierre. Esto garantiza $k\le n-3$ en la rama ordinaria, sin necesitar un cuarto rayo grande.

### 3.2. Un prefijo de hasta un nivel

Tomemos como tablero de referencia el del primer rayo con $K=\max(A,H)$ y $k=n-K$. Si $A\ge H$ es ordinario y si $A<H$ es el de EXTERIOR_H. Llamamos $D_i$ a sus demandas y $b_*$ a su prefijo inicial. Como las primeras filas hasta el último nivel miden $k$, $b_*\le1$ equivale a $D_2<k$.

**Lema.** Si $b_*\le1$, se obtiene una de las soluciones de §3 sin apelar al pegado directo.

*Prueba.* Supongamos primero $H\le B+1$. Para $g_4\ge3$ el tablero ordinario de cuarto rayo tiene prefijo de longitud a lo sumo uno. En efecto, si $A\ge H$ tenemos $E_2=D_2<n-A\le n-g_4$. Si $A<H$, necesariamente $H=A+1$, y $E_2=D_2+1\le n-H<n-g_4$. Basta [FINAL_RAYOS, §2](FINAL_RAYOS.md).

Para $H\le B+1$ con $g_4\le2$, o para $H\ge B+2$ con $H_2\le B+1$, usamos EXTERIOR_H con el cuarto rayo. Las demandas no superan a las de referencia y las ofertas iniciales valen $n-H\ge k$. Luego el prefijo llega a lo sumo a uno. El número de niveles $J'$ no supera $B-1$. La misma cuenta de FINAL_RAYOS, §2, sirve sin la condición sobre $C$. En efecto, para prefijo uno la cota es
$$
 \left\lceil\sqrt e\right\rceil+A-1+(J')^2+J'(A-B)\le e .
$$
Aquí los huecos son los mismos del cuarto rayo y se usa el ahorro del primer salto de EXTERIOR_H para compensar una posible unidad menos de margen. La desigualdad sale de $e\ge AB+A-B$ como en FINAL_RAYOS. Si $J'=0$ no hay demanda.

Finalmente sean $H\ge H_2\ge B+2$ y $J=\max(A,H_2)-2$ si $A<H$, o $J=H-2$ si $A\ge H$. Se tiene $B\le J$ y $e\ge J(J+1)+B$ por [CIERRE_H, §4.1](CIERRE_H.md). Esa cuenta usa solo las dos rectas mayores y el segundo rayo. Para prefijo uno en la referencia usamos todos los $B-1$ huecos por salida y fila final. La suma del coste regular y de las reservas de [SALIDAS_H, §3](SALIDAS_H.md) queda acotada, incluyendo esos huecos, por
$$
 \lceil\sqrt e\rceil+B-1+J-1+J(B-1)
 =\lceil\sqrt e\rceil+JB+B-2\le e .
$$
La última desigualdad se verifica en $e=J(J+1)+B\le(J+1)^2$ y luego se conserva por monotonía de $e-\lceil\sqrt e\rceil$. Esto concluye el lema. $\square$

## 4. Pegado directo con dos extremos

Por §3.2 podemos suponer $D_2\ge k$ en el tablero de referencia. Sea $L_0$ la recta de tamaño $K=\max(A,H)$ ya elegida. Si $A\ge H$ es el primer rayo. Si $A<H$ es una exterior. Usamos
$$
 R_i=\sum_{F\ne L_0}(|F|-1-i)^+=D_i+z_{i+1},\qquad
 z_i=\sum_{j\ne1}(g_j-i)^+ .
$$
La suma en $R_i$ es sobre las rectas de $Q$ salvo $L_0$. Sea $J$ el máximo de sus tamaños menos dos. Tenemos $R_2\ge k$, $2\le J\le K-2$ y
$$
 R_1-R_2\ge m+1.
$$
En efecto, se cuentan las ternas y al menos una recta de tamaño cuatro o más.

Usamos este apartado si vale el pegado directo de los Corolarios 18 o 19 de RY con el primer rayo. Para ese pegado basta que en el extremo de $p$ la primera cadena pague $\min(k,R_i)$ en cada nivel. Produciremos simultáneamente una segunda cadena para $q$. Habrá una modificación en §4.2, donde justificamos de nuevo la cara de $p$.

### 4.1. Quedan dos filas máximas

Sea $t=\max\{i:R_i\ge k\}$. Supongamos $t\le K-3$. En el tablero completo de [D′](../../continuacion-2026-11-27/informe.md) usamos la variante con créditos de [la prueba de vida](REVISION_CREDITO_VIDA.md). Las diferencias de demandas tienen la cota de incidencias del Lema 1 de D′. Las primeras filas hasta el último nivel miden $k$. La prueba de vida rige sin huecos, igual que su §5 para el presupuesto ordinario. En efecto el Lema 1 de D′ da $k\ge J+1$ y margen al menos $\lfloor k/2\rfloor+\binom J2+J$. El argumento de cargos del Lema 2 de D′ se aplica con las ofertas auxiliares de esa §5. Así se garantizan todas las filas.

En la primera ronda se pagan $\min(k,R_i)$ y se retiran $t+1$ filas máximas. Las salidas piden longitudes distintas menores que $k$ y reciben exactamente esas filas. Quedan $K-t-1\ge2$ filas máximas.

Sea $\nu_i$ el resto al comenzar la segunda ronda, con ceros en niveles ya salidos. Se tiene $\nu_1=R_1-k>0$, $\nu_2=R_2-k\ge0$. La segunda cadena paga
$$
 P=\min(k,\nu_1),\qquad L\le\nu_2. \tag{2}
$$
Para comprobarlo, llamemos $l$ al prefijo regular de la segunda ronda. Si $l=0$ el nivel uno sale pagando $\nu_1$. Si $l=1$ paga la segunda fila de longitud $k$. Si $l\ge2$, entre las filas restantes hay al menos $t+1$ de largo al menos $k-t$. Había $K+t$ y se retiraron $J+1\le K-1$. Aquí $t\le k-1$. Por tanto $f_t\ge k-t$ en el orden desde cero. Además $l\le t$ y las longitudes menores que $k$ no se repiten. Se sigue que $f_l\ge k-l$. Las ofertas hacia atrás dan $u_2\ge k-2$ y el crédito inicial del nivel dos es dos. Así $u_1=\min(f_1,u_2+1+2)=k$. Esto prueba (2).

Si $P<k$, entonces $P-L\ge\nu_1-\nu_2=R_1-R_2\ge m+1$. Basta el lema de §2. La primera cadena sigue disponible para la torre original de $p$.

### 4.2. Cuando la primera ronda dejaría una sola fila máxima

Resta $t=J=K-2$. Hay al menos $k$ secundarias de tamaño $K$, puesto que $R_J\ge k$. Cada una contiene al menos $K-1$ puntos fuera de $L_0$. Sus pares son disjuntos. Así
$$
 \binom k2\ge k\binom{K-1}2,\qquad k\ge J(J+1)+1. \tag{3}
$$
En la primera cadena pagamos $k$ en los niveles $1,\ldots,J-1$ y $k-J$ en el último. Se usan exactamente $J$ filas de longitud $k$ y una de longitud $k-J$. Quedan dos de longitud máxima, un solo hueco y las demandas
$$
 \nu_i=R_i-k\quad(i<J),\qquad \nu_J=R_J-k+J .
$$
Son positivas y estrictamente decrecientes. En efecto todas las diferencias originales valen al menos $R_J\ge k$ y solo disminuye en $J$ la última.

Verificamos el Lema 23 de RY para el resto.

- (N1) vale por (3). Para (N2) se usan las dos copias de $k$ y las filas entre $k-J+1$ y $k-1$. Hay $J+1$ filas de longitud al menos $k-J+1$.
- (N3) para $2\le i<J$ se hereda de D′ con el número de secundarias de tamaño al menos $i+2$. Para $i=J$ tomamos $v=R_J-J\le\nu_{J-1}-\nu_J$. Por (3), $v\ge k-J\ge 2J+1$. Se cumple
$$
 \nu_J-k=v-2(k-J)\le \binom v2-Jv.
$$
Para $v=2J+1,2J+2$ el lado izquierdo es no positivo. Desde $2J+3$ el derecho alcanza $v$.
- El margen no cambió. Es el número de secundarias, al menos $n-1=k+J+1$ por D′. Para (N4) alcanza porque
$$
 \lfloor k/2\rfloor+\binom J2+2J\le k+J+1
$$
por (3).

En el tablero restante se tiene $f_J=k-J+1$. Como $R_1\ge J R_J\ge2k$, la primera oferta de nivel uno de RY se paga entera en $k$. Tenemos la cadena para $q$ por §2.

Para $p$ usamos la escalera pura de sus rayos con el mayor al final. La cadena forzada deja una parte de tamaño $K-1$ hasta el piso $k-J$ inclusive. Después mide $K-2$. Solo podría faltar altura para el valor $K-1$ de la torre. Tal valor exige un rayo de tamaño $K$, luego $A=K$ y el rayo final mide $K$. Todo descenso puro que comienza en $K-1$ usa $K$ posiciones y termina a más tardar en $k$. Empieza a más tardar en $k-K+1=k-J-1$. Así la cara entra también en esos pisos y no hay esquinas defectuosas. Los dos ladrillos están en extremos opuestos. Como ninguno mide más de $K-1$, los pisos de masa al menos $K$ tienen al menos dos partes.

## 5. Conclusión y límites

Si se usa el pegado directo de RY, §§3.2 y 4 dan simultáneamente las dos paredes. Si ese pegado falla, las pruebas de SALIDAS_H, EXTERIOR_H, UMBRAL_H y [CIERRE_H](CIERRE_H.md) producen una solución de tablero de §3, con el ajuste de §3.1 si hace falta. Se aplica el pegado de §1. La conclusión hereda las comprobaciones finitas de H y DOS_BORDES.

Dos obstáculos delimitan la prueba. Con $d>g_4$ el cuarto rayo podría dejar una pared de largo mayor que la arista permitida. Con rayos de cuatro en $q$ se necesitan además tramos de valor tres. La cuenta de $R_1-R_2$ solo controla el tramo de doses. No se deduce el caso general de dos excepciones.

[Revisión independiente](REVISION_TERNAS_H.md).
