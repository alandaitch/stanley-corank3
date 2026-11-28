# Un centro arbitrario con hasta dos rayos mayores que tres

Sea $p$ una clase de multiplicidad positiva arbitraria $a$.
Sean los restantes puntos de multiplicidad común positiva $b$.
Las rectas incidentes en $p$ dividen esos puntos en rayos.

**Teorema.** Si hasta dos rayos contienen más de tres puntos, el dual cumple Stanley.
Los dos rayos mayores, las rectas exteriores y sus concurrencias tienen tamaños arbitrarios.

**Prueba.** Trabajemos inicialmente con $b=1$ y $W$ puntos exteriores.
Si todos son colineales, su producto con la clase independiente de $p$ sirve.
Para hasta dos rayos sirve la [pared de dos extremos](RECTAS_QUE_EVITAN_EL_CENTRO.md).
En adelante el núcleo sin $p$ tiene rango tres.

Denotemos por $r$ la cardinalidad del mayor rayo y por $H$ la máxima longitud exterior.
El máximo de recta del núcleo es $Q=\max(r,H)$.
Con $d$ recorriendo las longitudes exteriores, pongamos $M=\sum_{d\ge4}(d-2)$, contando repeticiones.
Si $M\le W-r-1$, construimos la [pared de triángulos](../raiz/TRIANGULOS_CENTRO.md).
Desde ahora supongamos $M\ge W-r$.

Leamos primero el segundo mayor rayo y, decrecientemente, los restantes salvo el mayor.
Reservemos el mayor para el final. Ponemos $A=\sum_j(g_j-2)^+$.
En el procedimiento del [primer ladrillo](../local/PARED_EN_NUCLEO_SIMPLE.md), el primer rayo siempre cabe.
Para ello, cuando hay empate, elegimos como principal una recta distinta del primer rayo.
El rayo final comienza en $W-r+1>W-Q$ y no necesita control.
Para los intermedios de tamaño uno o dos tampoco se requieren desigualdades adicionales.

Un intermedio de tamaño tres sólo pide $R_1\ge v$ si su posición inicial $v$ no supera $W-Q$.
La demanda $R_1$ del primer nivel cuenta los excesos de todas las rectas del núcleo salvo la principal.
Por tanto
$$R_1\ge M+A-(Q-2)\ge W-Q+A-r+2.$$
Las triples exteriores sólo pueden ampliar esta demanda.
Sea $n$ la cantidad de rayos de tamaño al menos tres. Entonces $n\ge3$.
Esos rayos ocupan exactamente $2n+A$ posiciones.
Antes del rayo intermedio considerado no figuran el máximo ni ese propio rayo.
Por eso $v\le2n+A-r-2$.

Ahora $W-Q\ge2n$. Si $Q=H$, una exterior máxima quita hasta un punto por rayo.
Si $Q=r$, subsisten al menos tres puntos en cada uno de $n-1$ rayos.
Como $n\ge3$, esto también deja al menos $2n$ puntos.
Concluimos $R_1\ge v+4$, más que lo requerido.
La pared lateral existe para todos los rayos y simultáneamente sirve para cualquier multiplicidad de $p$.
La [dilatación de las paredes](../raiz/MARCAS.md) admite cualquier peso exterior común $b$. $\square$

**Consecuencia en el caso general.** Aun con rayos intermedios mayores, los de tamaño tres ya cumplen su condición.
Primero se descarta la rama de triángulos y se conserva el mismo orden.
Sólo deben verificarse los rayos intermedios de tamaño cuatro o mayor.

El [control](tercer_rayo_tres.py) construyó 380 geometrías. Se contaron 435.974 parejas exteriores.
La rama lateral cubrió 261 casos; en 148 el mayor rayo excedió la máxima exterior.
Las 967 obligaciones intermedias pasaron. [Registro](tercer_rayo_tres.log)
