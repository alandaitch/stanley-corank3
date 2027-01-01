# Umbral de pesos en tres clases con ternas arcoíris

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sean tres clases de un matroide simple de rango tres, de pesos enteros positivos $u\le v\le w$. Todas son no vacías. Toda recta de al menos tres puntos que toca más de una clase es una terna con un punto de cada clase. Las clases de pesos $v,w$ tienen respectivamente $m,n$ puntos. Ponemos $r=\lceil w/v\rceil$.

**Teorema.** Si la clase de peso $w$ tiene rango tres, la serie del dual de la expansión se realiza mediante un ideal puro en tres variables salvo, a lo sumo, en el intervalo
$$
 3\le r<1024,\qquad m<15r^2,\qquad n<810r^2.
$$
No se acota el tamaño de la clase de peso $u$. La cota tampoco convierte el problema de pesos en una lista finita de razones.

El caso $r\le2$ ya está en [ARCOIRIS_DOBLE](ARCOIRIS_DOBLE.md), aun sin la hipótesis de rango. Trabajamos con $r\ge3$. Suponemos en el resto del argumento que el sistema no se ha resuelto por las construcciones utilizadas. Deducimos esas tres cotas.

## 2. Datos de una clase y primer piso libre

Vamos a usar [TABLERO_DOS](TABLERO_DOS.md) tomando como $V$ la clase de peso $v$ o la clase de peso $w$. Se puede hacer lo primero con $U$ de peso $u$ y lo segundo con $U$ de peso $v$. En cada caso el peso restante es libre en el papel de $A$.

La clase intermedia tiene rango tres. De lo contrario, [GIRO_EXTERIORES](GIRO_EXTERIORES.md) con $U,V$ de pesos $v,w$ ya resuelve el sistema. Para una cualquiera de esas dos clases escribimos $x$ para su tamaño. Los restantes parámetros se refieren solo a su restricción interna. Sea $K$ el tamaño de una recta máxima y $k=x-K$. Omitimos una recta máxima y llamamos secundarias a las restantes. Ponemos
$$
 B=\#\{F\text{ secundaria}\},\qquad
 J=\max_F(|F|-2),\qquad
 R_i=\sum_F (|F|-1-i)^+.
$$
Por TABLERO_DOS y GIRO_EXTERIORES tenemos $k\ge K$ y $R_1\ge k$. Esto da $J\le k-2$. En efecto, una secundaria de tamaño $k+1$ contendría todos los exteriores y sería la única secundaria de más de dos puntos. Daría $R_1=k-1$.

El tablero para intentar un primer piso libre tiene $K$ filas de longitud $h=k-1$ y una de cada longitud menor positiva. Su margen es $B-(x-1)$. Usamos el algoritmo D′ con las demandas $R_i$ de la geometría original. Por [TABLERO_DOS, §2](TABLERO_DOS.md#2-recta-máxima-con-pocos-exteriores), el argumento de vida y separación de niveles sigue siendo válido. Si se completa el tablero, se obtiene el primer piso libre y se resuelve el sistema. Suponemos por tanto una primera ronda con demanda positiva en la que faltan filas para definir la oferta. La cota ordinaria del mismo apartado da
$$
 B<x-1+\lfloor h/2\rfloor+\binom{J+1}2
 <\tfrac32 x+\tfrac12 K^2.
 \tag{1}
$$

## 3. Una cota más fina del desperdicio

Sea $q$ el tamaño del prefijo regular de la primera ronda. Se tiene $q\ge1$ porque $R_1\ge k$. Sea $c$ la cantidad de rondas anteriores al fallo en las que un prefijo regular no vacío consume una unidad por la diferencia de las primeras ofertas $u_0-u_1$. Usamos la notación del [Lema 2 de D′](../../continuacion-2026-11-27/informe.md). Demostraremos
$$
 c\le\sqrt{x}\,B^{1/4},\qquad
 B<x-1+c+qJ-\binom q2.
 \tag{2}
$$

Si en una ronda de las contadas quedan $d$ rondas contadas, incluida ella, hay al menos $2d$ filas libres. Como $u_1<h$, si en ese momento hay $p'$ niveles activos y la fila de índice $p'$ desde cero mide $f_{p'}$, quedan a lo sumo $p'+f_{p'}=1+u_1$ filas. Las longitudes inferiores a $f_{p'}$ no se repiten. Luego el pago regular al nivel uno vale al menos $2d-1$. Al sumar, $c^2\le R_1$. Por Cauchy, $R_1^2\le B\sum_F(|F|-2)^2\le Bx(x-1)$, ya que los pares de las secundarias son disjuntos. Esto da la primera cota.

Sea $p$ la cantidad de niveles activos al fallar. En la primera ronda se hicieron $J-q$ reservas por las salidas de los niveles posteriores al prefijo. Fueron exactas porque los tamaños pedidos eran distintos y menores que $h$. No hubo cargos sobre una reserva de esa ronda durante la propia ronda.

Recordamos los cargos del Lema 2 de D′. Cada unidad de desperdicio distinta de $u_0-u_1$ se carga a una reserva menor que la fila retirada. Para cada reserva las filas que originan cargos son distintas. Sea $X$ el número de pares formados por una reserva y una fila libre mayor al fallar. Como en el lema citado, también se cuenta cada una de esas filas como cargo pendiente sobre la reserva.

Una reserva de la primera ronda tiene a lo sumo $q$ cargos, contando los pendientes. Tomamos la primera ronda posterior con a lo sumo $p'$ filas libres mayores que esa reserva, siendo $p'$ la cantidad de niveles activos en ella. Existe por el fallo. Antes de esa ronda solo pudieron cargarla las salidas. Desde el final de la primera ronda hubo a lo sumo $q-p'$ salidas. A partir de allí hay a lo sumo $p'$ cargos, incluidos los pendientes. Para las reservas posteriores se aplica el mismo argumento numerándolas desde uno después de la primera ronda. La reserva número $j$ recibe a lo sumo $q-j$ cargos. Hay a lo sumo $q-p$ de estas reservas, porque las salidas de demanda cero no usan filas.

Si $W$ es el desperdicio total antes del fallo, resulta
$$
 W+X\le c+(J-q)q+\binom q2-\binom p2.
$$
Como en D′, en el fallo ninguna fila libre alcanza $h$. De quedar una, habría al menos $h-(J-p)\ge p+1$ filas libres. Con a lo sumo $p$ filas el área libre es a lo sumo $\binom{p+1}2+X$, por la cuenta de longitudes libres y reservadas. El margen es estrictamente menor que el área libre más el desperdicio, pues queda demanda positiva. Usando $p\le q$,
$$
 B-(x-1)< c+(J-q)q+\binom q2+p
 \le c+qJ-\binom q2.
$$
En particular podemos reemplazar el último término de (2) por $\binom{J+1}2$ si solo usamos $q\le J$.

## 4. Tamaños y pares

Dos cotas de incidencias son
$$
 B\ge\frac{K^2 k}{x-1}\ge \frac{K^2}{2},\qquad
 B\ge (K-1)(J+1)+1.
 \tag{3}
$$
La primera es Cauchy en [TABLERO_DOS, §3.1](TABLERO_DOS.md#31-margen), con $k\ge K$. Para la segunda se toman las secantes de una máxima y una secundaria de tamaño $J+2$, excluyendo el punto común si existe. Se suma la secundaria elegida.

Se sigue que $K^2<10x$. Si $J\ge3K/4$, el segundo término de (3) es mayor que $3K^2/4$. Se compara con (1). Si $J<3K/4$, en (1) podemos usar $\binom{J+1}2\le 9K^2/32+3K/8$. Para $K\ge20$ esto es a lo sumo $3K^2/10$. Comparamos ahora con la primera cota de (3). Para $K<20$ basta $x\ge2K$. Así obtenemos de (1), (2) y (3)
$$
 B<6.5x,\qquad c<1.6x^{3/4},\qquad B>K^2-10K,
 \tag{4}
$$
donde la última desigualdad usa $(K-1)/(x-1)\le K/x$.

En la clase intermedia se tiene $R_r<k$. Si no, se aplica GIRO_EXTERIORES con $U,V$ de pesos $v,w$. En particular $q\le r$, pues una demanda inferior a $k$ solo puede pagar regularmente la oferta $h=k-1$ si es exactamente $h$, y las demandas positivas decrecen estrictamente. Al contar los pares en esa clase resulta
$$
 m(m-1)-K(K-1)
 \le r(r+1) B +(K+r)R_r.
 \tag{5}
$$
En efecto, $l(l-1)-r(r+1)=(l-1-r)(l+r)$ para cada tamaño $l$ de secundaria. Como $K(K-1)+(K+r)(m-K)<(K+r)m$, de (4) se deduce
$$
 m<6.5r(r+1)+\sqrt{10m}+r+1.
$$
Esto exige $m<15r^2$. Para $m\ge15r^2$ se divide por $m$ y se reemplazan los denominadores por sus mínimos con $r\ge3$. El lado derecho dividido por $m$ es a lo sumo $26/45+\sqrt{2/3}/3+4/135<1$.

En la clase mayor escribimos $K_w$ para el tamaño máximo. Por TABLERO_DOS, al fallar las condiciones de capacidad,
$$
 K_w\ge2r+1,\qquad m>(2r-1)\frac{n-1}{K_w-1}.
 \tag{6}
$$
Tenemos $n\ge2K_w\ge10$ y $K_w^2<10n$. Por eso $(n-1)/(K_w-1)>\sqrt{n/10}$. Al combinar con $m<15r^2$ y $2r-1\ge5r/3$, obtenemos $n<810r^2$.

## 5. Exclusión de $r\ge1024$

En la clase mayor, por $K_w^2<10n$ y (6), se tiene $n>0.4r^2$. Luego $c<n/15$ por (4). Usamos (2) con $q\le J$ y $J\le K_w-2$. Como $K_w>2048$,
$$
 0.995K_w^2 < B < (1+1/15)n+K_w^2/2.
$$
Por tanto $n>0.46K_w^2$ y (6) da
$$
 m>0.46(2r-1)(2r+1)>1.83r^2.
$$

Volvemos a los datos de la clase intermedia y ponemos $x_0=m/r^2$, $y_0=\max(1,K/r)$ y $s=\max(x_0,y_0)$. Por (4), $c<0.05m$. En (2) se tiene $q\le r$ y $J\le ry_0$. La expresión $q r y_0-\binom q2$ crece hasta $q=r$. Así
$$
 B/r^2 < 1.05x_0+y_0-0.49.
$$
Si $K\ge r$, por (4) tenemos $B>0.99K^2$. Si $K<r$, basta $B\ge m-1$ por el conteo de rectas de un espacio lineal no colineal. En ambos casos $B/r^2>0.99y_0^2$. Además (5) da
$$
 B/r^2> x_0^2\frac{1-(K+r+1)/m}{1+1/r}>0.99x_0^2.
$$
La última desigualdad usa $K<\sqrt{10m}$, $m>1.83r^2$ y $r\ge1024$. Resulta $0.99s^2<2.05s-0.49$. Esto es imposible porque $s>1.83$ y la diferencia del primer lado menos el segundo ya es positiva y creciente desde $1.83$. Queda probado el teorema.

## 6. Límites

Usar directamente el término $\lfloor h/2\rfloor$ de (1) en ambas clases no da esta comparación. En la clase mayor permitiría una cota inferior para $n$ de orden $K_w^2/3$ en lugar de $0.46K_w^2$. En la intermedia, perder el tamaño del primer prefijo deja una cota de desperdicio cuadrática en $J$, aunque las demandas superiores a $r$ salgan en la primera ronda.

Cuando la clase mayor es colineal, el conteo de secantes en (3) para esa clase deja de estar disponible. El argumento tampoco trata todos los tamaños menores al umbral. El resultado no presupone una verificación de los intervalos que quedan.

[Revisión independiente](REVISION_ARCOIRIS_UMBRAL.md).
