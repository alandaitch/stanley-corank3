# Un centro libre y las rectas de longitud próxima a la raíz cuadrada

Sea $p$ un centro de multiplicidad arbitraria con $W$ puntos exteriores de multiplicidad común positiva.
Las rectas que evitan $p$ se llaman exteriores. Ordenemos los tamaños de sus rayos como $g_1\ge g_2\ge\cdots$.
Escribamos $r=g_1$, $V=W-r$, y $H$ para la mayor longitud exterior.
Definamos
$$\tau=\min_{0\le j\le s}\left(j+\sqrt{W-\sum_{i=1}^j g_i}\right),$$
donde $s$ cuenta todos los rayos.

**Teorema.** Existen constantes absolutas computables $c>0$ y $W_0$ con la propiedad siguiente.
Supongamos $W\ge W_0$. Consideremos sólo las exteriores de longitud $c\sqrt W<\ell<\tau+8192$.
Si sus parejas totalizan hasta $W^2/128$, el dual tiene una O-sucesión pura.

En particular, basta $\tau+8192\le c\sqrt W$ sin imponer restricciones sobre las longitudes exteriores.
También basta que la franja declarada no contenga longitudes exteriores.
Los dos multiplicadores, el del centro y el del fondo, son independientes.

## Reservar las longitudes superiores

La multiplicidad exterior puede reducirse a uno mediante dilatación del certificado de pared.
La escalera $E$ contiene $D_{V-1}$ en cualquier orden de sus rayos.
Aquí $D_d$ tiene los puntos enteros no negativos que satisfacen $x+y\le d$.
Reservemos todos los triángulos de las exteriores con $\ell-1\ge8\sqrt W$.
Un triángulo de grado $\ell-2$ paga exactamente $\binom\ell2$ sitios.
Su borde superior diagonal marcado produce el perfil positivo correspondiente.
Las distancias dentro de la pieza no se acortan al salir por una coordenada.

Sea $m$ la cantidad reservada. Sea $h=\lceil8\sqrt W\rceil$.
Eliminando el rayo mayor, cada una conserva un conjunto $A_i$ de al menos $h$ puntos.
Sus intersecciones dos a dos tienen hasta un punto.
Trunquemos cada conjunto a exactamente $h$. Si $m>0$ y $d_x$ cuenta grados truncados,
$$m^2h^2/V\le\sum_x d_x^2\le mh+m(m-1).$$
Luego $m\le V(h-1)/(h^2-V)\le h/63$. También $m\le(64/63)V/h<\sqrt W/7$.
Por otro lado, usando los conjuntos originales y acotando las repeticiones por parejas,
$$\sum_i(\ell_i-1)\le\sum_i|A_i|\le V+\binom m2.$$
Resulta $\sum_i\ell_i\le9W/8$.

Para $m\ge3$, distribuyamos las rectas en tres lotes de cantidades tan iguales como sea posible.
Cada lote tiene ancho total $b_j=\sum_{i\in j}(\ell_i-1)$.
Su ancho alcanza $\lfloor m/3\rfloor h\ge mh/5\ge\binom m2$.
Por consiguiente $b_i+b_j\le V$ para cada par de lotes.
En cada lote ubicamos triángulos en una hilera horizontal de diámetro total $b_j-1$.
Las tres hileras caben en los tres vértices de $D_{V-1}$ sin tocarse.
En efecto, cada par de sus grados suma hasta $V-2$.
Para $m=1$ basta colocar el triángulo directamente, pues $\ell_1-1\le V$.

Si $m=2$ y sus anchos suman hasta $V$, usamos dos vértices.
En otro caso suman $V+1$. Entonces $A_1,A_2$ cubren todo el complemento del rayo mayor.
Cualquier otra exterior tiene hasta tres puntos: hasta uno por cada una de esas tres rectas.
Concluye el [teorema de dos exteriores libres y triples](../raiz/TRIANGULOS_CENTRO.md).
Con $m=0$ no se necesita ninguna reserva.

## Superficie que queda

Llamemos $S$ al área de la escalera fuera de los triángulos reservados.
Los [regímenes de rayo dominante](RAYO_DE_TRES_SEPTIMOS.md) y [exterior dominante](../local/DIAGONALES.md) permiten suponer
$$r<3W/7, \qquad H<3W/4.$$
La segunda condición basta porque las exteriores secundarias de una máxima pierden a lo sumo un punto al quitarla.
Sus longitudes secundarias valen hasta $W-H+1$.
La superficie inicial es $P=(W^2-\sum g_i^2)/2\ge WV/2>2W^2/7$.

Si $H\le W/4$, las reservas cuestan hasta $H\sum_i(\ell_i-1)/2\le9W^2/64$.
En otro caso cada punto fuera de una exterior máxima produce al menos $H-1$ parejas transversales con ella.
Otra exterior reservada elimina hasta $\ell_i-1$ de esas parejas, pues su intersección es a lo sumo uno.
Así $S\ge(W-H)(H-1)-9W/8\ge W^2/16-11W/8$.
Para $W\ge64$, en ambas ramas tenemos $S\ge W^2/32$.

## Costo de las longitudes intermedias

Escojamos $j$ que realiza $\tau$. Pongamos $v=W-\sum_{i\le j}g_i$.
Cada exterior de longitud al menos $\tau+8192$ conserva al menos $u=\lceil\sqrt v+8192\rceil$ puntos
fuera de los $j$ rayos retirados.
Si $v<u$, no existe ninguna. En caso contrario, el mismo doble conteo da
$$\#\{L:|L|\ge\tau+8192\}\le v(u-1)/(u^2-v)\le v/8192.$$
Cada una todavía no reservada tiene $\binom\ell2\le50W$ parejas.
En total las no reservadas de esta clase consumen menos de $W^2/128$.
Por hipótesis, la franja crítica consume otras $W^2/128$ parejas, a lo sumo.
Queda un área de al menos $W^2/64$ correspondiente a exteriores con $\ell\le c\sqrt W$.

Apliquemos la [paleta conjunta de longitudes heterogéneas](TERCER_RAYO_FIJO.md)
a todas las longitudes no reservadas, con $M=2+\lceil8\sqrt W\rceil$ como cota superior.
Recordemos la cota más precisa de su construcción. Cada lote de $n$ longitudes entre $a,b$ ahorra
al menos $n(a-1)/4$. Por tanto ahorra al menos
$$\frac14\sum_{L\text{ del lote}}(|L|-1)-n(b-a)/4.$$
Los lotes son consecutivos por longitud y tienen hasta $32M$ miembros.
La suma de sus diámetros $b-a$ vale hasta $M$. Así perdemos hasta $8M^2$.
Las menos de $34M$ longitudes apartadas consumen a lo sumo $O(M^3)$ al empaquetarlas individualmente.
A las exteriores ordinarias no hay que asignar piezas; cada una ahorra su sitio entero.
El área usada por el conjunto de piezas queda entonces por debajo de
$$S-\frac14\sum_{L\text{ no reservada}}(|L|-1)+O(M^3).$$

El barrido de la misma construcción pierde $O(MW)$ sitios.
En efecto, los rectángulos tienen dimensiones hasta $40M$.
Las vecindades de los bordes triangulares cuestan $O(M\ell+M^2)$ por pieza.
Como $\ell\ge8\sqrt W$ y $\sum_i\ell_i\le9W/8$, el costo total permanece $O(MW)$.
La misma cota cubre las pérdidas de la escalera y el ensanchamiento de las bandas.
Las constantes en estos cálculos son absolutas y computables.

Como $M\le10\sqrt W$ para $W\ge64$, el sobrecosto combinado vale hasta $K W^{3/2}$.
Las cortas proporcionan por sí solas
$$\sum_{\ell\le c\sqrt W}(\ell-1)
\ge \frac{2}{c\sqrt W}\sum_{\ell\le c\sqrt W}\binom\ell2
\ge \frac{W^{3/2}}{32c}.$$
Basta escoger $c\le1/(256(K+1))$ y tomar $W_0\ge64$.
La ganancia supera el sobrecosto, alcanzan todos los rectángulos y se marcan las celdas restantes.
El [criterio del centro](../raiz/MARCAS.md) demuestra el resultado. $\square$

**Condición alternativa.** La misma demostración alcanza cuando las longitudes no reservadas satisfacen
$\sum(\ell-1)\ge 4(K+1) W^{3/2}$, sin usar $\tau$.
Siempre se puede omitir el caso excepcional de dos largas porque ya está demostrado.

El [código de incidencias y colocación](escala_critica.py) reconstruyó once espacios con hasta 40.055 puntos.
Reservó 99 triángulos y generó 51 exteriores de tamaño intermedio.
Las parejas libres determinaron 1.459.144.375 ordinarias. [Registro](escala_critica.log)

## Reducción a rectas y rayos de orden raíz cuadrada

**Corolario.** Existe una constante absoluta computable $K_1$ tal que $\max(r,H)\ge K_1\sqrt W$
implica la conjetura para todo peso del centro y del fondo.
La conclusión no depende de las demás longitudes.

Los $rV$ pares entre el rayo máximo y su complemento pertenecen a exteriores.
En cada una caben hasta $\ell-1$ pares de este tipo.
También hay al menos $(H-1)(W-H)$ parejas entre una exterior máxima y puntos fuera de ella en otro rayo.
Nuevamente, cada exterior diferente contribuye hasta $\ell-1$.
En ambas cuentas las reservadas aportan hasta $9W/8$. Queda
$$\sum_{L\text{ no reservada}}(|L|-1)\ge
\max\{rV,(H-1)(W-H)\}-9W/8.$$
Con $V>4W/7$ y $W-H>W/4$ basta escoger $K_1\ge32(K+1)$.
Los regímenes dominantes ya se cubrieron anteriormente.
Aumentando $K_1$ hasta superar $\sqrt{W_0}$ hacemos vacua la hipótesis para $W<W_0$.
La condición alternativa del teorema demuestra el corolario. $\square$

Si sólo hay dos rayos, existe una pared en todos los casos.
Con tres rayos o más, el [umbral del tercer rayo](TERCER_RAYO_FIJO.md) también resuelve $W\ge Cg_3^2$.
En consecuencia, para $W$ suficientemente grande, todo caso restante cumple
$$c_1\sqrt W<g_3\le r<K_1\sqrt W.$$
Además $c_1\sqrt W<H<K_1\sqrt W$ tras reducir $c_1$ si hace falta.
En efecto, el [presupuesto para exteriores acotadas](../hall/SIETE_EXTERIORES.md) alcanza cuando $W\ge3H(H-1)$.
Todas las desigualdades describen restricciones necesarias para un caso pendiente.
No aseguran que alguna geometría de esa región carezca de certificado.

La [revisión independiente](../hall/rev_escala_critica.py) contó rectas por diferencias de segmentos de direcciones primitivas.
Construyó 42 grillas racionales con 552.665.543 rectas genuinas y reservó 238 triángulos.
Verificó ambas cotas de incidencia, la superficie residual y la disyunción. [Registro](../hall/rev_escala_critica.log)
