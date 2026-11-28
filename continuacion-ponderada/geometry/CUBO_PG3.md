# Tres pesos individuales en el plano proyectivo ternario

En $PG(2,3)$ elijamos hasta tres puntos con pesos individuales arbitrarios.
Los puntos restantes reciben cualquier peso común $b$.
Entonces el vector $h$ del dual tiene una realización pura.

Si los puntos elegidos son colineales, aplicamos COLINEALES.md.
En otro caso forman una base $B$. Tomemos inicialmente $b=1$.
El núcleo $Q$ obtenido retirando $B$ tiene diez puntos.
De sus rectas, cuatro tienen cuatro puntos y seis tienen tres puntos.
Las tres restantes son ordinarias.
En efecto, exactamente tres rectas contienen dos puntos de $B$.
Cada punto de $B$ pertenece a otras dos rectas exclusivas.
Las cuatro rectas restantes evitan $B$.

En grados hasta siete, la fórmula simple por rectas da
$$h_Q=(1,3,6,10,15,21,24,18).$$
Cada escalera de una contracción por un punto de $B$ tiene partes $(2,3,3,2)$.
Sus partes extremas corresponden a las otras dos clases de $B$.
Sus cortes son $2,5,8$.
Todas las proyecciones de grado hasta seis ya caben en la escalera.
En grado siete solamente faltan $(2,5)$ y $(5,2)$.

Construyamos todos los monomios de grado hasta siete en tres variables.
Quitamos los múltiplos de las tres permutaciones de $(6,0,0)$ y de $(2,2,2)$.
Quitamos además las seis permutaciones de $(0,5,2)$.
Los cuatro primeros exponentes eliminan cuatro monomios en grado seis.
Sus sombras inmediatas tienen tres elementos cada una y son disjuntas.
Ninguna de las seis permutaciones adicionales está en esas sombras.
Así desaparecen dieciocho monomios en el grado máximo, como pide $h_Q$.

El ideal restante es puro.
Hasta grado cuatro conserva todos los sucesores.
Ningún sitio de grado cinco pierde sus tres hijos, pues las cuatro bajas están separadas.
Para el grado seis basta clasificar los sitios por sus coordenadas ordenadas.
Las particiones supervivientes son $(5,1,0),(4,2,0),(4,1,1),(3,3,0),(3,2,1)$.
Admiten, respectivamente, los sucesores
$$(5,1,1),\quad(4,3,0),\quad(4,2,1),\quad(4,3,0),\quad(4,2,1).$$
Cada uno sobrevive y todas sus permutaciones también.
Las proyecciones satisfacen simultáneamente las tres escaleras por las seis bajas prescritas.

Para $b$ arbitrario, dilatamos el ideal y las tres escaleras por $b$.
La compatibilidad de sus proyecciones permanece.
El pegado cúbico de CUBO.md construye el ideal final para cualquier peso de la base.
El control cubo_plano3.py verificó 25 sustituciones y todos los coeficientes buscados.
La suma de los volúmenes verificados fue 124.488 monomios.
