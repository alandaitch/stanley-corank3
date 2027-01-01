# Un centro con rayos de hasta cuatro frente a otro arbitrario

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Usamos las hipótesis de [TERNAS_H](TERNAS_H.md). Los puntos $p,q$ tienen pesos enteros positivos propios en un matroide simple de rango tres. Los demás, que forman $Q$, tienen peso entero positivo común. Sean $n=|Q|$ y $d=|Q\cap pq|$. Los rayos de $p$ son los grupos no vacíos en que sus rectas parten a $Q$, incluido el común si $d>0$. Sus tamaños son $A\ge B\ge C\ge g_4\ge\cdots$. Si hay menos de cuatro tomamos $g_4=1$.

**Teorema.** Si $d\le g_4$ y cada rayo de $q$ fuera de $pq$ tiene a lo sumo cuatro puntos de $Q$, vale Stanley para el dual de la expansión. En particular alcanza la segunda hipótesis cuando $d\le1$. Las rectas que evitan ambos centros tienen tamaño libre.

Por [CUBO](../h-salto/CUBO.md), TERNAS_H y [CUATRO_BORDES](CUATRO_BORDES.md) podemos suponer que $Q$ tiene rango tres, hay algún rayo de cuatro en $q$ fuera de $pq$ y alguna recta que evita ambos centros tiene al menos cinco puntos. Llamamos exteriores a las rectas de $Q$ que evitan $p$. Sean $e$ su cantidad y $H,H_2$ sus dos mayores tamaños. Tenemos $H\ge5$. Sean $l\ge1$ y $m$ las cantidades de rayos de $q$ fuera de $pq$ con cuatro y tres puntos, respectivamente.

Trabajamos con peso unitario en $Q$. En la pared de $q$ elegimos final común de tamaño $d$, incluso con $d=0$ como en [DOS_BORDES, §3](DOS_BORDES.md). En la de $p$ usamos el primer o el cuarto rayo como final. La longitud de esa pared no supera $n-d$. Construimos la pila de $Q$ con $k$ pisos y dos extremos según TERNAS_H. El valor de $k$ depende del tablero. Cada recta final de la pila tendrá al menos tres puntos y cortará cada uno de los $l+m$ rayos en a lo sumo uno. En particular $k\ge3l+2m$.

## 2. La torre de cuatros y treses

Al extremo opuesto a $p$ ponemos una cadena de primeras etiquetas $P,L,T$. Se completan con ceros si faltan. La parte extrema mide al menos cuatro hasta $T$, tres en $T<s\le L$, dos en $L<s\le P$ y al menos uno en lo que sigue. Solo importa el tamaño exacto en las esquinas defectuosas de la torre.

**Lema.** Si $L=k$ basta esa cadena. Si $L<k$ ponemos $a=L-l$ y $b=P-m-2l$. Basta que
$$
 a\ge0,\qquad a\ge T+1\text{ si }T>0,
 \qquad b\ge0,\quad b\ge a+1\text{ si }a>0.
 \tag{1}
$$
Las condiciones sobre $b$ se omiten si $P=k$.

*Prueba.* Hay $l$ treses y $m+l$ doses. Hay al menos tantos unos como doses y tantos ceros como unos. Si $L=k$, usamos descensos completos desde cada tope. No habrá esquinas defectuosas.

Supongamos $L<k$. Salvo el caso $T=1$, $a=2$, ponemos
$$
 t=\min(l,\lceil T/4\rceil).
$$
Se cumple $3t\le a$. En efecto, para $T\ge2$ se tiene $3\lceil T/4\rceil\le T+1$. Comenzamos con $t$ descensos $3,2,1,0$ y luego $l-t$ treses consecutivos. El tramo termina en $l+3t\le L$. Si hay meseta de treses, empieza después de $T$.

Si $P=k$, después del tramo anterior ponemos todos los doses restantes en descensos completos. Si $P<k$, ponemos primero
$$
 r=\min(m+l-t,\lceil(a-3t)/3\rceil)
$$
descensos $2,1,0$ y después todos los demás doses juntos. El tramo de doses termina a más tardar en
$$
 m+2l+2(t+r)\le m+2l+2\lceil a/3\rceil\le P.
$$
Si queda una meseta de doses, empieza después de $l+3t+3r=L+(3t+3r-a)\ge L$. Inmediatamente después de una meseta de treses hay un dos porque $t<l$. Cerramos con los pares $1,0$ y ceros sueltos restantes. Si la meseta de doses es no vacía, queda al menos un par para bajarla.

Para $T=1$, $a=2$ y $l\ge2$, anteponemos el par $1,0$ y ponemos luego todos los treses seguidos. Terminan en $L=l+2$. Ponemos todos los doses consecutivos hasta $m+2l+2\le P$ y aún queda un par para bajarlos. Para esta cota, si $P<k$ usamos (1) y si $P=k$ usamos $k\ge3l+2m$ con $l\ge2$. Para $l=1$ usamos en cambio un descenso $3,2,1,0$ y después los $m$ doses. Los ponemos juntos cuando $P<k$, pues empiezan después de $L=3$ y terminan en $m+4\le P$. Cuando $P=k$ usamos descensos completos. En todos los casos añadimos los pares y ceros restantes.

La torre baja a lo sumo de uno en uno y termina en cero. Las únicas esquinas defectuosas son repeticiones de tres o de dos, con la parte extrema exactamente igual al valor. Toda repetición de tres tiene su primera posición antes de $k$ y por tanto deja espacio para otra parte en la masa $n-s$. El dos siempre deja espacio. La proyección cabe en la pared y cubre sus maximales deficientes por los Lemas 14 y 15 de [RY](../../avances-2026-11-29/rayos/RESULTADO.md) y la convención de DOS_BORDES. $\square$

## 3. Cuando ya hay un tablero con una cadena forzada

Podemos usar cualquiera de los tableros de TERNAS_H, §3, que resuelva las demandas exteriores, con el primer o el cuarto rayo como final. Para el tablero ordinario pedimos tamaño final de al menos tres. Si hiciera falta sustituir el cuarto final pequeño, se usa §3.1 de esa nota. El tablero transformado quita una exterior de tamaño $H\ge5$. Por tanto siempre permanecen en la lista de demandas los $l+m$ rayos de $q$ que estamos contando.

Escribamos las demandas de ese tablero como
$$
 D_1=m+2l+Y_1,\qquad D_2=l+Y_2,\qquad D_3=Y_3 .
$$
Los $Y_i$ restantes decrecen estrictamente mientras son positivos. La primera cadena ordinaria en el extremo opuesto a la forzada de $p$ da
$$
 P=\min(k,D_1),\quad L=\min(k,D_2),\quad T\le D_3.
$$
En efecto, las tres filas mayores miden $k$. En el caso ordinario las primeras longitudes bajan a lo sumo uno hasta el último nivel por FINAL_RAYOS, así que la recurrencia de las ofertas conserva los dos primeros pagos cuando son regulares. En el transformado todas las ofertas iniciales valen $k$. Si hay salida se paga el resto exacto. Esto verifica (1) cuando hace falta.

Queda la posibilidad de que la solución de H use directamente los Corolarios 18 o 19 de RY con el primer rayo, sin producir tal tablero. Tomamos como referencia el tablero del primer rayo de TERNAS_H, §3.2. Sean $K\ge M$ los dos mayores tamaños de $A,H,H_2$. Elegimos como recta final $L_0$ de la pila el rayo mayor si $A\ge H$ y una exterior máxima si $A<H$. Ponemos
$$
 k=n-K,\qquad J=M-2,\qquad
 z_i=\sum_{j\ne1}(g_j-i)^+,\qquad
 R_i=\sum_{F\ne L_0}(|F|-1-i)^+=D_i+z_{i+1}.
$$
Aquí $D_i$ son las demandas de referencia. En $R_i$ se cuentan todas las secundarias de $Q$. Su número de niveles puede superar $J$. Si $D_2<k$ usamos TERNAS_H, §3.2, y el presente §3. En lo sucesivo $D_2\ge k$, luego $J\ge2$.

## 4. Cuando $R_2-k<l$

Vamos a resolver el tablero de referencia sin apelar al pegado directo. En efecto,
$$
 D_2<k+l-z_3,\qquad D_3\le D_2-l<k .
$$
El prefijo inicial tiene longitud dos. Las tres primeras filas miden $k$. Para el coste usamos [CUATRO_BORDES, §3](CUATRO_BORDES.md) con los huecos $z_i$ y $h=B-1$. Los argumentos de [EXTERIOR_H, §2](EXTERIOR_H.md) valen siempre que aquí se use tablero transformado. Solo requieren $A\le H$, $H\ge5$ y $J\le H-2$.

Sea $c$ el número de rondas regulares con salto estricto entre las dos primeras filas. El coste de huecos regulares más la suma de $Z(j)$ de las salidas y filas finales es a lo sumo $Jh+1$. Se usa el ahorro en $j=0,1$ de CUATRO_BORDES con $U=B$. Si $A=1$, el margen puede perder uno en el transformado, pero entonces no hay huecos y la misma unidad alcanza para compensarlo. Las reservas cuestan $2J-3$. Basta
$$
 e\ge c+JB+J-2 .
$$
Si $B\ge2$, ningún hueco llega a $k$. Las longitudes inmediatamente inferiores a $k$ están libres en cantidad al menos $\min(J,A-2)$. En el ordinario lo da FINAL_RAYOS. En el transformado se tiene $z_1\le k-A+1$. De las $J-2$ salidas iniciales al menos $\min(J-2,A-2)$ toman filas inferiores a $k$. En efecto, sus pedidos son distintos y menores que $k$. Ordenándolos de mayor a menor se pueden atender esa cantidad de los mayores con las longitudes indicadas. El algoritmo de menor fila suficiente no necesita más copias de $k$. Así, al primer salto estricto quedan a lo sumo
$$
 k-h-\min(J-2,A-2)\le k-B+3-\min(J,B)
$$
filas, contando a lo sumo una de largo $k$. Cada ronda contada retira dos o más. Para $B=1$ basta $2c\le k$. En consecuencia alcanza
$$
 k\le 2e-(2J-1)B-2J+1+\min(J,B). \tag{2}
$$

**Caso $A\ge M$.** De [CIERRE_H, §4.1](CIERRE_H.md) y del cruce de los dos rayos mayores se tiene
$$
 e\ge\max((J+1)^2+B,(J+2)B).
$$
En el tablero ordinario los $Kk$ pares entre la final y su complemento pertenecen a exteriores. Cada una cubre a lo sumo tres más su aporte a $D_3$. Por tanto $Kk\le3e+D_3<3e+k$. En el transformado se puede perder a lo sumo un par por punto exterior a $L_0$. Pero ahora $K\ge M+1=J+3$. En ambos casos $k(J+1)<3e$.

Para comparar (2) con $3e/(J+1)$ basta usar el menor $e$ permitido. Hasta $B=J+1$ la diferencia del lado derecho de (2) menos $3e/(J+1)$ no aumenta con $B$. Desde allí aumenta, pues la pendiente es $5-3(J+2)/(J+1)>0$. En $B=J+1$ se compara $4J+6$ con $3(J+2)$. Esto prueba (2).

**Caso $A<M$.** Ahora $B\le J+1$ y $e\ge J(J+1)+B$ por CIERRE_H, §4.1. Contamos los pares hacia la exterior máxima. Por cada punto fuera de ella se puede perder uno. Cada otra exterior cubre a lo sumo dos pares más su aporte a $D_2$. El rayo de tamaño $A$ está incluido en $D_2$, por lo que
$$
 k(K-1)\le2(e-1)+D_2-(A-3)^+.
$$
Como $l\le k/3$ y $z_3\ge(B-3)^+$, se deduce
$$
 k(J-1/3)\le 2e-3-2(B-3)^+ .
$$
Si $J=2$ la desigualdad es estricta por $K\ge5$. Al comparar la cota resultante de $k$ con (2), el peor $e$ es otra vez el mínimo. Entonces el lado derecho de (2) no aumenta con $B$, y la cota de $k$ no disminuye. Basta $B=J+1$. El lado derecho de (2) es $2J+4$. El numerador de la cota de $k$ es $2J^2+2J+3$. La diferencia
$$
 (2J+5)(J-1/3)-(2J^2+2J+3)=7(J-2)/3
$$
da $k<2J+5$, incluido $J=2$. Esto prueba (2) por integridad. Se obtiene la solución de §3.

## 5. Tres filas máximas para la segunda cadena

Resta $R_2-k\ge l$. Si H ya dio un tablero de §3 se usa ese tablero. En otro caso valen los Corolarios 18 o 19 de RY para $p$ con el primer rayo. Modificamos la primera cadena de D′ de manera que todavía sirva para ese pegado. Usamos el tablero completo de $Q$ con $K$ copias de $k$ y una fila de cada longitud inferior. Sean $I$ el máximo tamaño de una secundaria menos dos y $\beta_i=R_i-R_{i+1}$. Tenemos $2\le I\le K-2$.

En la primera ronda pagamos
$$
 c_i=\min\{R_i,\ k-(i-K+4)^+\},\qquad 1\le i\le I .
 \tag{3}
$$
Usamos filas de esas mismas longitudes, dos en el primer nivel. Hay al menos tres copias de $k$ que quedan libres, pues a lo sumo $K-4$ niveles pagan $k$. Las etiquetas inferiores a $k$ decrecen estrictamente. Los niveles activos después del pago forman un prefijo. En efecto, las demandas bajan al menos uno y el tope de (3) baja a lo sumo uno. Cuando un nivel sigue activo, su etiqueta y la del anterior difieren en a lo sumo uno.

Desde la segunda ronda usamos el algoritmo con crédito de [la prueba de vida](REVISION_CREDITO_VIDA.md), con créditos iniciales $2i-2$ en las fronteras $i\ge2$. En esa prueba solo se usa del primer pago, para niveles todavía activos, que fue de al menos $k-i$ y que cada diferencia adyacente bajó a lo sumo una unidad. Estas condiciones valen por (3). La cota $R_i-k\le\binom{\beta_i}2-i\beta_i$ es el Lema 1 de [D′](../../continuacion-2026-11-27/informe.md). Así todas las cadenas son válidas mientras haya filas.

Al comenzar la segunda ronda quedan $a$ niveles activos. Quedan al menos $a+1$ filas de largo al menos $k-a$. En efecto, había $K+a$ y retiramos $I+1\le K-1$. Aquí $a\le I\le k-1$. Escribimos $f_i$ para las filas libres desde índice cero. Entonces $f_a\ge k-a$ y $f_i\ge k-i$ si $i\le a$, por la distinción de largos inferiores a $k$. Si el prefijo de esta ronda llega a tres, las ofertas hacia atrás verifican $u_3\ge k-3$. El crédito cuatro en la tercera frontera da $u_2=\min(f_2,u_3+5)=k$ y $u_1=k$. Si el prefijo es de hasta dos niveles, sus pagos regulares también valen $k$. Por tanto las primeras etiquetas de la segunda cadena cumplen
$$
 P=\min(k,R_1-c_1),\qquad L=\min(k,R_2-c_2),\qquad
 T\le R_3-c_3 .
 \tag{4}
$$
Usamos ceros fuera de los niveles existentes.

### 5.1. Presupuesto de las rondas posteriores

Sea $E$ el número de secundarias de $Q$. El margen inicial es $E$. La primera ronda no desperdicia área. Contamos como reservas ordinarias las filas de los niveles que terminaron en esa ronda. Los niveles que siguen activos pudieron retirar además las longitudes $k-1$ y $k-2$. Llamemos especiales a estas últimas filas solo cuando se retiraron en niveles que siguen activos. De haberlas forman un tramo consecutivo a partir de $k-1$ hacia abajo y quedaron exactamente tres copias de $k$.

Aplicamos la cuenta del Lema 2 de D′ con las ofertas auxiliares de [la prueba de vida, §5](REVISION_CREDITO_VIDA.md). Hasta un supuesto primer fallo con $p'$ niveles activos, el número de reservas ordinarias es a lo sumo $I-p'$. Sus cargos, incluidos los pendientes contra filas libres mayores, suman a lo sumo $\binom I2-\binom{p'}2$. La prueba se mantiene para las reservas iniciales. En su propia ronda no hubo cargos y desde entonces solo se producen cargos de salida hasta la primera ronda con tan pocas filas mayores como niveles activos o menos. El término de las diferencias de las dos primeras ofertas auxiliares cuesta a lo sumo $\lfloor k/2\rfloor$.

Las filas especiales cuestan **a lo sumo dos en total**. Solo pueden recibir cargos de las tres copias restantes de $k$. En la segunda ronda, si hay prefijo no vacío, las dos primeras copias se pagan exactamente en $k$, como acabamos de ver. No cargan nada. Si el tercer pago de fila es regular también se paga exactamente en $k$. En la estimación del desperdicio de esa ronda usamos cero para estas filas máximas pagadas exactamente y las ofertas auxiliares solo para las demás. Si queda una copia, puede cargar una vez a cada fila especial, incluyendo los cargos pendientes. Si el prefijo es vacío el algoritmo termina sin fallo.

Al fallar todas las filas libres tienen largos distintos. Si hubo filas especiales, después de la segunda ronda quedó a lo sumo una copia de $k$. Si no las hubo, una copia de $k$ implicaría al menos $k-(I-p')>p'$ filas, pues cualquier longitud inferior seguiría libre o reservada. Así el área libre es a lo sumo $\binom{p'+1}2$ más los cargos pendientes, como en D′. Basta para la contradicción
$$
 E\ge\lfloor k/2\rfloor+\binom I2+I+2 .
$$
Por el Lema 1 de D′ se tiene $E\ge(K-1)(I+1)+1\ge(I+1)^2+1$ y $E\ge n-1=k+K-1$. El promedio da lo pedido. Esto garantiza la terminación.

### 5.2. Pared de $p$

En el extremo de $p$ ponemos la primera cadena. La prueba del pegado directo con final de tamaño $A$ usa la torre mixta de umbral $H-1$ como en [SALIDAS_H, §2](SALIDAS_H.md). Para la opción del Corolario 19 con un umbral menor se puede conservar ese mismo umbral. Solo hay que comprobar las etiquetas que hayan disminuido frente a $\min(k,R_i)$.

En los pisos $s\le k-2$ el tamaño de la parte no cambia por (3). En el piso $k-1$ solo podría faltar el nivel $K-2$, necesario para un valor $K-1$. En el piso $k$ pueden faltar los niveles $K-3$ y $K-2$, necesarios para $K-2$ o $K-1$. Ninguno de esos valores aparece en esas posiciones.

En efecto, para que haya valores al menos $K-2$ se requiere $A\ge K-1$. Si están en la parte alta de la torre, sus posiciones son a lo sumo $z_{K-2}\le n-A-(K-2)\le k-2$ por $K\ge5$. Si están en la parte baja, un valor $j$ está seguido por $j$ pasos de descenso hasta cero. Por tanto su posición es a lo sumo $n-A-j\le k-2$. Así se mantienen las dos condiciones del Teorema 17 de RY. Cada cadena tiene partes de tamaño a lo sumo $K-1$, menor que la masa de cualquier piso.

### 5.3. Pared de $q$

En el extremo opuesto ponemos la segunda cadena. Por (4), $L\ge l$. Podemos suponer $L<k$. Si $T>0$ tenemos $R_3>c_3\ge k-2$. La cota de incidencias de D′ implica $\beta_3\ge7$. En efecto, $R_3-k\ge-1$ y $\binom v2-3v\le-3$ para $1\le v\le6$. De aquí $\beta_2\ge l+7$, contando aparte los rayos de cuatro. Además $c_2-c_3\le1$ porque el nivel tres sigue activo. Por tanto
$$
 L-T\ge\beta_2-1\ge l+6 .
$$

Siempre $\beta_1\ge m+l+2$. Si aparte de los rayos contados hubiera a lo sumo una secundaria $F$ con tres o más puntos, esa recta tendría al menos $|F|-1$ puntos fuera de $L_0$. Cada uno de los $l$ rayos de cuatro tiene al menos dos puntos fuera de ambas rectas. Luego $k\ge |F|-1+2l$, de donde $R_2\le l+|F|-3<k$. Sin tal secundaria bastaría $R_2=l<k$. Ambas conclusiones son imposibles.

Si $P<k$ resulta $P-L=\beta_1-(c_1-c_2)\ge m+l+1$ porque el nivel dos sigue activo. Tenemos todas las condiciones de (1). Esto concluye la construcción.

## 6. Pegado y límites

En todos los casos las dos paredes satisfacen la proyección y la cobertura de maximales deficientes. La pared de $q$ alcanza la arista cuando $d>0$. La dilatación por el peso común y el pegado de CUBO concluyen como en TERNAS_H. La prueba hereda las comprobaciones finitas de H. $\square$

El intento de poner siempre $3,2,1,0$ antes de la meseta cuando $T=1$ falla para $L=l+2$ y $l\ge2$. El último tres caería en $l+3$. El par inicial de §2 evita el problema. A su vez, dejar solo dos filas máximas para la segunda cadena no garantiza la oferta $k$ en el segundo nivel. La modificación de §5 reserva tres y controla expresamente el coste de las filas desplazadas.

Con un rayo de cinco hace falta controlar además la oferta del tercer nivel. Los desplazamientos de la torre ya afectan a dos mesetas inferiores. Esta prueba no resuelve los rayos arbitrarios de ambos centros.

[Revisión independiente](REVISION_CUARTETOS_H.md).
