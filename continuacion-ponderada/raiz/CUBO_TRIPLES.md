# Tres clases libres sobre un núcleo con rectas de hasta tres puntos

Sea $B$ independiente, con hasta tres clases de pesos positivos arbitrarios.
El núcleo restante tiene peso común $b$ y su simplificación $Q_0$ tiene rango tres.
Supongamos que toda recta de $Q_0$ tiene hasta tres puntos.
Ahora los puntos especiales pueden pertenecer a cualquier número de triples del núcleo.

**Teorema.** El dual admite un ideal puro con el vector $h$ requerido.

**Prueba.** Usamos los diagramas del [pegado cúbico](CUBO.md). Conservamos las elecciones extremas de cada escalera.
Sólo necesitamos construir un núcleo compatible simultáneamente con las proyecciones requeridas.
Trabajemos con el núcleo unitario. Escribamos $m=|Q_0|$, $d=m-3$ y $t$ para su número de triples.
Su polinomio se obtiene borrando exactamente $t$ monomios del grado superior $d$.
En efecto, todos los complementos de tamaño mayor que tres generan.
Entre los complementos de tamaño tres fallan exactamente los triples colineales.

Para una cara especial $i$, la escalera $E_i$ sólo puede pedir huecos en grado $d$.
Un grupo triple con prefijo $c$ pide el punto $(d-c,c)$ en esa cara.
Esto sale del intervalo de dos enteros $[y+1,m-x-1]$ que debe contener un corte.
Con un grado menor, ese intervalo contiene al menos tres enteros y siempre alcanza un corte.
Sea $U$ la unión de los huecos exigidos y sea $h=|U|$.

Cada hueco corresponde a un triple de $Q_0$.
Si el triple contiene sobre su recta dos puntos especiales $i,j$, aparece en ambas caras.
Está situado entonces sobre el eje restante, en el mismo sitio de grado $d$.
En efecto, se asignó el grupo $ij$ al extremo correspondiente en ambas escaleras.
Tres especiales en esa recta violarían la independencia de $B$.
Por tanto $h\le t$. Los huecos pedidos por una misma cara quedan separados por al menos tres posiciones.

Ningún monomio de grado $d-1$ tiene sus tres múltiplos en $U$.
Los interiores tienen sus hijos fuera de las caras.
Un monomio con un solo exponente cero tiene dos hijos no axiales consecutivos en su cara.
A lo sumo uno puede ser obligatorio.
Para un monomio sobre un eje, consideremos su hijo axial.
Si es obligatorio, lo exige alguna cara incidente.
Su hijo vecino dentro de esa cara está libre por la separación de tres posiciones.
Cuando $d\ge2$, ese vecino no pertenece a ninguna otra cara.
Para $d=0$ no hay padres inferiores. Para $d=1$, el núcleo tiene cuatro puntos y $t\le1$.
Así queda demostrada la propiedad en todos los tamaños.

Sea $P=\binom{m-1}{2}$ la cantidad de monomios superiores.
Coloreemos $(x,y,z)$ mediante $x+2y$ módulo tres.
Cada padre tiene un hijo de cada color.
Para cada color $c$, reservemos sus monomios que están fuera de $U$.
Por cada hueco obligatorio de ese color, elijamos otro hijo libre para cada padre suyo.
Reservemos también esos hijos. Existen por el párrafo anterior.
Cada hueco obligatorio tiene hasta dos padres porque está en la frontera.
Si el color contiene $P_c$ monomios y $h_c$ obligatorios, reservamos hasta $P_c+h_c$ sitios.
Cada padre conserva un hijo reservado. Ninguna reserva pertenece a $U$.
Elijamos el color de menor cota. Reservamos hasta $(P+h)/3$ sitios.

Vale $2t\le P$. Para $m\ge6$ esto resulta de $3t\le\binom m2$ contando pares.
Para $m=5$, esa misma cuenta da $t\le3=P/2$.
Para cuatro puntos hay hasta un triple. Para tres puntos independientes no hay ninguno.
Como $h\le t$, fuera de la reserva quedan al menos $t$ sitios.
Quitamos los de $U$ y completamos hasta $t$ con otros sitios no reservados.
El ideal resultante es puro y satisface todas las paredes simultáneamente.
Su polinomio coincide con el del núcleo.
Dilatamos por $b$ y aplicamos el pegado cúbico. $\square$

**Control.** cubo_triples.py fuerza ejemplos donde dos especiales comparten un triple.
El segundo programa, rev_cubo_triples.py, implementa el coloreo y las proyecciones independientemente.
