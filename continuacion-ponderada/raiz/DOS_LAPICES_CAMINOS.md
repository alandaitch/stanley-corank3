# Dos lápices con rectas de longitud arbitraria que forman caminos

Sean $P,Q$ dos puntos, cuyas masas denotamos $p\ge q$.
Su recta común es ordinaria. Toda recta no ordinaria contiene exactamente uno de ellos.
Representemos esas rectas como vértices de un grafo bipartito, según contengan $P$ o $Q$.
Dos vértices opuestos son adyacentes cuando sus rectas comparten un punto exterior.
Supongamos que este grafo es una unión disjunta de caminos, admitiendo vértices aislados.
Los puntos exteriores incidentes en una única recta larga se llaman privados aquí.

**Teorema.** Supongamos que cada punto exterior pesa al menos $p-q$.
Entonces el vector $h$ del dual ponderado admite un ideal puro.
Los largos de ambas familias de rectas pueden ser arbitrarios.
Si los centros pesan lo mismo, todos los pesos exteriores son independientes y libres.

**Prueba.** Usaremos el eje $X$ para el lápiz de $P$ y el eje $Y$ para el de $Q$.
En ambas paredes, la coordenada compartida es $Z$.
La primera parte de la pared $X$ contiene $P$. La de la pared $Y$ contiene $Q$.
El primer grupo de una pared genérica contiene solamente su centro.
Sus restantes grupos son individuales.
En una pared activa, el primer grupo reúne los puntos ya vistos de la recta actual.
Todas sus demás partes siguen siendo individuales.
Los cortes de la pared $X$ miden $Y$ y los de la pared $Y$ miden $X$.

Inicialmente están solamente $P,Q$. Su ideal en rango ambiente tres es vacío.
Las dos composiciones individuales cumplen sus inclusiones.
Formar el primer centro activo desde su composición genérica permite incorporar un punto libre.
En efecto, la recta por el centro todavía no contiene otro exterior.

Supongamos activa una pared, con primer grupo de masa $D$.
La otra es genérica, con centro de masa $b$.
Para el paso que sigue necesitamos $D\ge b$.
Agreguemos un punto de masa $a$ sobre la recta activa.
Respecto de lo ya incorporado, es una extensión principal o un punto libre.
Trasladamos el ideal en el eje activo y anteponemos $a$ pisos de esa pared.
La proyección incluida garantiza cierre. Cada máximo tiene el grado esperado.
[La identidad de eliminación y contracción](MARCAS.md) calcula todos los grados.
La pared activa engrosa su primer grupo y conserva su proyección.

Si el nuevo punto es privado, se inserta después del centro en la pared genérica.
Si inicia la próxima recta opuesta, se fusiona con su centro.
En ambos casos reaparecen trasladados por $a$ todos los cortes antiguos.
Cuando hay inserción, el corte del antiguo primer grupo reaparece después de la nueva parte.
Esto cubre toda la proyección alta. Los pisos bajos sólo alcanzan $Z<W-D$.
El rectángulo de corte $b+a$ tiene altura $W-b\ge W-D$ y los cubre.
En caso de cambio, refinemos el grupo previamente activo hasta individuales, dejando primero su centro.
Ahora la nueva pared está activa y la anterior es genérica.
Al terminar una componente refinamos ambas.

Recorramos cada camino desde un extremo.
Cada recta extrema contiene un privado, pues necesita dos exteriores y sólo tiene una intersección.
Un vértice aislado también tiene privados.
Para empezar usemos siempre el eje de $P$, cuya primera parte pesa $p\ge q$.
Si la primera recta contiene $P$, agregamos su primer privado sobre esa recta todavía vacía.
Si contiene $Q$, agregamos su primer privado como libre desde $P$.
Lo fusionamos entonces con $Q$ y refinamos la primera pared.
Ese punto no estará en otra recta larga, por ser privado.
Luego agregamos los privados restantes de cada recta antes de pasar por su intersección saliente.
La recta activa ya contiene su centro y un exterior.
Si contiene $P$, alcanza automáticamente $q$.
Si contiene $Q$, pesa al menos $q+(p-q)=p$.
Esto garantiza la desigualdad usada durante todo el recorrido.
Los puntos que sólo pertenecen a rectas ordinarias se incorporan usando las paredes genéricas.
Se mantiene siempre el primer grupo de cada centro por el mismo refinamiento. $\square$

[Reconstrucción independiente de las incidencias y sus grados](dos_lapices_caminos.py)
