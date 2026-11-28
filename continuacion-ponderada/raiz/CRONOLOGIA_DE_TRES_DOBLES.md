# Longitudes de prefijos en tres clases dobles

**Teorema.** Con tres clases dobles bastan dos rectas distintas de masa al menos trece.
También bastan noventa y un puntos unitarios, sin restringir las masas de recta.
Se permiten dilataciones comunes.

Retomamos la [tabla con testigos comunes](HISTOGRAMAS_DE_TRES_DOBLES.md).
Usamos $J,k,K,e,H,a,c,V$ con sus mismas definiciones.
Faltaba $J=11$ para demostrar la primera afirmación.
Tras intersectar grados y prefijos quedaban 85 quíntuplas.
Daremos una condición necesaria para cada una.

## Cotas simultáneas de demanda

Fijemos $a,c$ compatibles con los [grados en tres testigos](GRADOS_EN_TRES_RECTAS.md).
Escribamos $G=K-2a$. La secundaria de tipo $(m,g)$ contiene $m$ dobles y $g$ unitarios.
Su masa es $2m+g\le J+2$ y su soporte tiene al menos dos puntos.
Una pura tiene $g\le H$. La colinealidad decide si pueden aparecer dos o tres dobles.
Con tres dobles en la principal, ninguna secundaria tiene dos.
Sea $x_{mg}$ la cantidad de secundarias de ese tipo. Valen las cuentas de parejas
$$
\sum_{m=0}x_{mg}=e-\mathbf1_{a=0},\quad
\sum mgx_{mg}=3V-aG,\quad
\sum \binom m2 x_{mg}=3-\binom a2,\quad
\sum \binom g2 x_{mg}=\binom V2-\binom G2.
$$
En la primera suma se recorren todos los $g$ con $m=0$.
Hay una secundaria de masa $J+2$.
Si $a>0$, hay una secundaria pura de longitud $H$.
Todos los dobles ven los $H$ puntos de una pura máxima por rectas diferentes.
Luego $\sum m\mathbf1_{g>0}x_{mg}\ge 3H-a\mathbf1_{G>0}$.

Para la incidencia pura total $I$ usamos las [cotas del primer momento](HISTOGRAMAS_DE_TRES_DOBLES.md).
Además $I\ge H+e-1+(H-3)^+(V-H)$.
Cada unitario exterior ve hasta tres puntos de la pura máxima mediante dobles.
Las conexiones restantes son puras. Una pura distinta aporta hasta su longitud menos uno.
Las [cotas de conexiones exteriores](TRES_DOBLES_REDUCCION.md) también se imponen sobre $a,G$.

El intervalo admisible para $R_i=\sum(2m+g-i-1)^+x_{mg}$ se acota por relajación lineal.
Explicamos la exactitud aunque el buscador de multiplicadores use números de máquina.
Escribamos las restricciones enteras $Ax\le b$ y $0\le x\le B$.
Las cotas coordenadas son las puras secundarias, $3V$ para un doble y tres para varios.
Toda secundaria con un doble contiene al menos un unitario.
Dado cualquier vector entero $y\ge0$ y cualquier objetivo entero $v$,
$$4096\,vx\le yb+\sum_i (4096v-yA)_i^+ B_i.$$
Aplicamos esto a $v$, a $-v$ y a cero. Se usa división entera hacia abajo.
Un máximo negativo para cero descarta la tabla.
El [certificador dual](relajacion_tres_lapices.py) verifica la desigualdad con enteros Python.
Cualquier elección de $y$ da una cota válida.

## Cuántas rondas regulares hacen falta

Sean $l_i,h_i$ los límites inferiores y superiores de $R_i$.
El primer prefijo regular tiene longitud $q$.
Sus ofertas son todas $k$, porque $K\ge J+2$.
Por eso $R_q\ge k$ y, si $q<J$, $R_{q+1}<k$.
Si $q=0$, la primera ronda financia todo.
Según el [presupuesto con descuento inicial](PREFIJOS_Y_PARES_TRES_DOBLES.md), un fallo requiere al menos
$$t=\max(0,e+c-\tbinom J2+\tbinom{J-q}2)$$
rondas regulares con primera oferta menor que $k$.
En efecto, el presupuesto disponible es $e-1+c$. La insuficiencia es estricta.
La primera ronda regular no cuenta. Si $t>\lfloor k/2\rfloor$, el fallo es imposible.
Si $t=0$, no descartamos por esta condición.

Si $t>0$, el primer prefijo debe ser seguido por otra ronda regular.
La primera reserva exactamente sus pagos del sufijo.
Son longitudes distintas inferiores a $k$. Ninguna se gastó en el prefijo inicial.
Quedan $K-q-1$ filas de longitud $k$.
Sean $p$ los niveles activos al comienzo de la segunda ronda, luego $1\le p\le q$.
Por debajo de $k$ había $p-1$ longitudes entre $k-p+1$ y $k-1$.
Hasta $b=\#\{i>q:h_i\ge k-J\}$ de ellas pudieron reservarse.
Por tanto si $K-q-1\ge b+2$ quedan al menos $p+1$ filas de longitud $\ge k-p+1$.
La primera oferta de esa ronda también vale $k$.
Todo fallo requiere entonces las primeras
$U=t+1+\mathbf1_{K-q-1\ge b+2}$ rondas regulares.

## Cuánto pueden cobrar esas rondas

Hay $n=k+K-1$ filas. Sea $q_r\ge1$ el prefijo regular de la ronda $r$.
En cada ronda se gastan exactamente $q_r+1$ filas regulares.
Las demás filas retiradas son reservas definitivas de niveles que salen.
Las rondas con pagos reales en un nivel anterior a su salida son siempre regulares allí.

Primero calculamos cotas inferiores $L_r$ para $q_r$, de izquierda a derecha.
Con $s=\sum_{j<r}(1+L_j)$ se gastaron al menos $s$ filas regulares mayores.
La oferta de nivel $i$ es hasta $u^+_{ri}=\max(1,\min(k,n-s-i))$.
En efecto, las filas regulares se tomaron del mayor extremo disponible.
Con $p$ niveles activos, la capacidad en posición $p+1$ es hasta $n-s-p$ si es inferior a $k$.
La fórmula de la oferta agrega $p-i$ y topa en $k$.
Si la capacidad es $k$, el mismo límite permite $k$.
Las reservas intercaladas sólo reducen las capacidades disponibles.

Para obligar un prefijo $i$ en la ronda $r$ exigimos
$\sum_{j\le r} u^+_{jm}\le l_m$ para cada $m\le i$.
Por inducción esos niveles podían pagar todos sus prefijos anteriores.
Antes de cada pago queda al menos la oferta correspondiente.
Por tanto todos ellos siguen regulares.
Tomamos el mayor $i$ obligado o uno.
Si $\sum(1+L_r)>n$ hay contradicción.

Sea $F_r=\sum_{j\ge r}(1+L_j)$ el gasto futuro mínimo.
Calculamos hacia adelante una cota superior $B$ para las filas regulares ya gastadas.
Para probar que el nivel $i$ puede ser regular en $r$, los niveles activos son
al menos $p_0=\max(i,L_r)$.
Antes hubo como máximo $J-p_0$ reservas.
Al comienzo quedan al menos $f=\max(F_r,n-B-J+p_0)$ filas.
La unicidad de tamaños inferiores a $k$ da la cota de oferta
$u^-_{ri}=\max(1,\min(k,f-i))$.
En detalle, con $p$ niveles activos, la fila en posición $p+1$ vale al menos $\min(k,f-p)$.
Al agregar $p-i$ resulta la cota enunciada.

Si ese nivel sigue regular, lo fue en las rondas anteriores.
De ahí $\sum_{j\le r} u^-_{ji}\le h_i$.
Comprobamos los índices sucesivos hasta el primero que falla.
El mayor prefijo posible aumenta $B$ con su longitud más uno.
Si un índice obligatorio falla, las $U$ rondas son imposibles.
Ésta es la [propagación implementada](coste_cronologico.py).

El [barrido completo](cronologia_tres_lapices.py) dejó cero de las 85 quíntuplas.
[Registro](cronologia_y_grados_11.log)
El [segundo algoritmo](../geometry/rev_cronologia_cotas.py) hizo pasadas alternadas hasta estabilizar los intervalos.
Examinó 166 historias iniciales y las descartó todas.
Compartió con el primero los intervalos duales certificados.
Comprobó además 365 trazas, incluyendo 361 segundas rondas con oferta plena.
[Registro independiente](../geometry/rev_cronologia_cotas.log)

Así queda cubierto $J=11$. La [cota previa](GRADOS_EN_TRES_RECTAS.md) cubre $J\ge12$.
La [tabla conjunta](rondas_con_grados.log) da $V\le90$ para todos los $J\le10$ pendientes.
Esto prueba ambos enunciados. $\square$

Para reproducir el primer barrido se necesitan Python, NumPy y SciPy.
Desde esta carpeta, ejecutar `python3 cronologia_tres_lapices.py rondas_con_grados.log 11`.
El segundo recorrido se reproduce con `python3 ../geometry/rev_cronologia_cotas.py`.
