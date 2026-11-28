# Tableros parametrizados para un único centro

Sea $p$ un centro de peso arbitrario $a$, con los demás puntos inicialmente unitarios.
Sean $r=g_1\ge g_2\ge\cdots\ge g_s$ sus rayos, con $s\ge2$ y $W=\sum g_j$.
Sea $H$ la mayor longitud exterior y $E_i=\sum_{L\text{ exterior}}(|L|-i-1)^+$.

**Teorema.** Elijamos $R=r$ o cualquier entero $1\le R\le g_2$.
No hace falta que exista un rayo de cardinalidad $R$.
Sea $k=W-R$. Tomemos $R$ filas de longitud $k$ y las longitudes $1,\ldots,k-1$.
Eliminemos las longitudes positivas
$$z_u=\sum_j(g_j-u)^+-(R-u)^+,\qquad 1\le u<r.$$
Basta asignar cadenas decrecientes con sumas por nivel $E_i$.
La repetición de $k$ está permitida dentro de cada cadena.
Cada etiqueta requiere una fila suficiente, y la primera requiere dos.
Un certificado así demuestra pureza para cualquier $a$ y cualquier peso común exterior independiente $b$.

**Demostración.** Pongamos $z_0=k$, y $z_u=0$ desde $u=r$.
Se tiene $z_u-z_{u+1}=\#\{j:g_j\ge u+1\}-\mathbf1_{R\ge u+1}$.
Con $R=r$ esto cuenta solamente los rayos secundarios.
Con $R\le g_2$, hay al menos dos rayos contados mientras se reste esa unidad.
Por tanto todos los $z_u$ positivos decrecen estrictamente.
Además $z_1=k-s+1<k$.
El área del tablero es
$$Rk+\binom k2-\sum_j\binom{g_j}2+\binom R2=\sum_{i<j}g_i g_j.$$

Para $h=1,\ldots,k$, la cantidad de filas suficientes es $W-h-d_h$, con $d_h=\#\{u\ge1:z_u\ge h\}$.
Construimos la composición del piso $h$ con una parte distinguida $a+d_h$.
Cada cadena activa agrega uno más su número de etiquetas que alcanzan $h$.
Completamos con unidades hasta sumar $W+a-h$.
La disponibilidad de filas garantiza esta capacidad, incluyendo la doble reserva de la primera etiqueta.
Subsiste alguna parte fuera de la distinguida porque el tablero tiene una fila de longitud $k$.
Cada parte baja hasta una unidad al siguiente piso, por la distinción entre $z_u$ positivos.
El mismo [orden de desprendimientos](../raiz/TABLERO_DE_RAYOS.md) produce escaleras anidadas.
Sus cajas tienen grado maximal $W+a-3$.

Explicitemos el numerador, escribiendo $n=W+a$.
Las cadenas aportan tantas partes de tamaño $c\ge2$ como exteriores de longitud mayor que $c$.
Para $c\ge a$, la distinguida aporta
$$ z_{c-a}-z_{c-a+1}=\#\{j:a+g_j\ge c+1\}-\mathbf1_{a+R\ge c+1}.$$
Para $c<a$ aporta cero.
El primer término recoge todos los rayos verdaderos.
El segundo resta por completo las apariciones de un rayo de cardinalidad $R$.
En el numerador, cada parte $c$ contribuye $y^{n-c}-y^{n-c-1}$ hasta grado $n-3$.
La constante telescópica de los pisos es $1-y^k$, con $k=n-(a+R)$.
Compensa exactamente la resta de aquel rayo en la masa $a+R$.
En masa $a$ queda la corrección puntual $s-1$.
Se obtiene así el numerador matroidal en todos los grados necesarios.
Para $a<3$ la corrección puntual queda sobre el grado final.
Colocando primero la distinguida, las cajas dependen de $a$ sólo mediante una anchura $a+X$.
La [dilatación por dos regiones](../raiz/TABLERO_DE_RAYOS.md) proporciona el peso común exterior $b$. $\square$

**Dos aperturas equivalentes.** Fijemos $a\ge H-1$.
Podemos definir el algoritmo firmado usando como principal cualquier exterior de longitud $H$.
Antes de aplicarlo no presuponemos su terminación.
Sus filas son $H$ copias de $k'=W+a-H$ seguidas de las longitudes menores.
El segundo peso, entre las restantes rectas, puede tratarse como $a+r$, aun con empate.
Los $a+r-2$ niveles tienen ofertas iniciales
$$u_i=\min(k',a+W-i-1).$$
La posición necesaria existe porque $W\ge r+H-1$.
Para $i\le H-2$ la demanda original vale $k'+E_i$.
Para $H-1\le i\le a-1$ vale $a+W-i-1=u_i$.
Por tanto los niveles $1,\ldots,a-1$ aceptan un pago regular.
Para $i=a-1+j$, $1\le j<r$, la demanda vale $\sum_v(g_v-j)^+$.
Es positiva y estrictamente menor que $W-j=u_i$.
En efecto, los mínimos $\min(g_v,j)$ suman al menos $j+1$.

El prefijo consume $a$ filas superiores, dejando una de cada longitud desde uno hasta $W-1$.
Esto vale incluso para $a=H-1$, cuando queda una única fila $k'=W-1$.
Las reservas posteriores toman exactamente las longitudes solicitadas, positivas y distintas.
Las necesidades pendientes son precisamente $E_i$, seguidas de ceros que D″ poda.
Desde entonces todas las filas son distintas y llegan hasta $W-1$.
La cota original $k'\ge W-1$ nunca recorta otra oferta.
Así todas las rondas restantes coinciden literalmente con el tablero $R=1$.
Para $a=1,H=2$ y $r>1$, el nivel inicial de salida se duplica.
Ese caso degenerado tiene todas las exteriores ordinarias y se resuelve sin cadenas.
La equivalencia de estados se afirma para $a\ge\max(2,H-1)$.

Si se toma como principal el rayo de masa $a+r$, resulta el tablero $R=r$.
En efecto, los $a-1$ primeros niveles pagan $W-r$, incluyendo cualquier demanda externa adicional.
Los niveles posteriores solicitan exactamente $\sum_{j\ge2}(g_j-u)^+$ y salen.
El prefijo retira $a$ filas completas; subsisten $r$ de ellas y las longitudes menores.
Las reservas son exactamente los huecos originales. Los niveles pendientes vuelven a valer $E_i$.
Esto contempla también $J\ge k$, porque la apertura dispone de suficientes filas completas.

**Primer certificado alternativo.** Si $E_1\le W-2$, el tablero $R=1$ concluye en una ronda.
En efecto, su mayor hueco es $W-s\le W-H$.
Las primeras $H-1$ filas son $W-1,\ldots,W-H+1$.
Ponemos en una sola cadena las demandas $E_i$, estrictamente decrecientes hasta cero.
La primera cabe dos veces y la $i$-ésima cabe con $E_i\le W-i-1$.
Si $H=2$, no se necesita ninguna cadena.

**Controles.** Se buscaron contraejemplos en 384 geometrías genuinas. El [programa](tableros_virtuales.py)
comparó 1.866 tableros y reconstruyó sus numeradores con tres multiplicidades centrales.
Hubo 165 tableros con menos rondas que $R=r$, y 75 con más. [Registro](tableros_virtuales.log)
La [auditoría independiente](../hall/rev_tableros_ficticios.py) verificó 717 aperturas y 3.495.315 monomios.
En 68 casos el tamaño elegido no pertenecía a ningún rayo. [Registro](../hall/rev_tableros_ficticios.log)

No se probó que alguno de estos tableros deba terminar en toda geometría.
