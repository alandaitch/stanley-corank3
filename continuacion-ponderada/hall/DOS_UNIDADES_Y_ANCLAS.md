# Dos unidades exteriores y una recta con pesos arbitrarios

Sea $L$ una recta y supongamos que su complemento es uniforme de rango tres.
Dos puntos exteriores designados forman $U$, de peso común $b$.
Los demás exteriores forman $Z$ y tienen pesos positivos independientes.
Los puntos de $L$ pueden tener cualquier peso positivo mayor o igual que $b$.
Para $b=1$ todos sus pesos son libres.
En cada secante desde $L$, una pareja exterior contiene al menos un punto de $U$.

**Teorema.** El vector $h$ del dual es una O-sucesión pura.
No se limitan las incidencias permitidas ni la cantidad de pesos distintos.

**Prueba.** Usaremos la [semilla uniforme y la ventana de cortes](RECTA_Y_ANCLAS_EXTERIORES.md).
Para cada centro $q\in L$ que empareja dos anclas de $Z$ con las unidades,
dibujemos una arista entre ambas anclas.
Si empareja una sola ancla, conectémosla con un vértice ficticio privado.
Ubicar allí la unidad individual restante equivale a un ancla ficticia de masa cero.
Los centros sin parejas quedan para después.
También dejamos aparte el posible centro que agrupa ambas unidades.

Cada vértice real tiene grado hasta dos, aun contando multiplicidades.
Uno de sus enlaces usa la primera unidad y otro usa la segunda.
Repetir una de ellas violaría la unicidad de la recta por ese par.
Los ficticios tienen grado uno.
Así obtenemos caminos, ciclos y componentes con dos aristas paralelas.

Ordenemos un camino desde un extremo.
Para un ciclo con vértices $0,1,\ldots,n-1$ en orden cíclico,
usemos el orden $0,1,n-1,2,n-2,\ldots$.
Estas listas no anidan estrictamente ninguna pareja de aristas.
En el ciclo, las aristas avanzan una capa radial.
Entre capas consecutivas, ambas ramas mantienen su orden.
La posible arista de cierre une los dos vértices finales.
Para aristas paralelas usamos cualquier orden de sus dos vértices.

Concatenemos todas las listas.
En cada junta intercambiemos el último vértice anterior con el primero siguiente.
Estos canjes son disjuntos, pues toda componente contiene al menos dos vértices.
Los órdenes relativos dentro de una componente se conservan.
Los extremos izquierdos de una componente preceden todos los izquierdos de la siguiente.
En efecto, ninguna arista puede comenzar en el último vértice de su componente.
Análogamente, todos sus extremos derechos preceden los derechos de la componente siguiente.
En cada junta alguna arista termina después del comienzo de la primera posterior, por el canje.

Dispongamos las aristas por extremos izquierdos crecientes, desempatando por extremos derechos crecientes.
Los extremos derechos también crecen, por ausencia de anidamiento.
Cada par consecutivo se solapa como intervalos de posiciones.
Dentro de una componente, una separación estricta dividiría el grafo en dos partes sin aristas cruzadas.
Entre componentes, se aplica el canje de la junta.
Anteponemos los vértices de $Z$ sin enlaces, manteniendo el orden de los demás.

Incorporemos los centros asociados en orden inverso de aristas.
Para cada centro usemos el mismo orden de vértices reales y ficticios.
Un extremo real incluye su unidad en el propio grupo del ancla.
Un extremo ficticio aporta su unidad individual. Los demás ficticios no aportan ninguna parte.
En cada prefijo hay hasta dos unidades adicionales respecto de las masas de las anclas.
Al pasar a la siguiente arista, su cantidad aumenta en cero o uno.
Esto se deduce del orden simultáneo de extremos y del solapamiento.
La masa acumulada aumenta entonces en cero o $b$.
Las ventanas cubren ambos valores porque el centro anterior pesa al menos $b$.
Omitir los prefijos repetidos no elimina un corte positivo.

A lo sumo un centro empareja las dos unidades entre sí.
Al incorporarlo, sustituyamos las dos unidades separadas por una parte de masa $2b$.
La colocamos inmediatamente después del primer extremo utilizado en la composición anterior.
En el primer extremo real dejamos el ancla individual antes de la parte doble.
En el segundo extremo real queda solamente el ancla individual.
Para un extremo ficticio omitimos el ancla correspondiente.
Antes del primer extremo y después del segundo, todos los cortes anteriores permanecen.
Entre ambos, cada corte se desplaza exactamente $b$ a la derecha.
El corte final total del exterior ya es propio por la masa presente en $L$.
Si este centro fue el primero, sirve directamente la semilla uniforme.

Finalmente cada centro totalmente genérico refina la composición precedente en individuos.
Conserva todos sus cortes. Repetimos la misma lista para los siguientes.
La pila resultante prueba la pureza. □

El [control](dos_unidades_y_una_recta.py) reconstruyó 148 espacios y 29.655.803 monomios para $b=1$.
Incluyó 395 extremos ficticios y 74 centros que juntan las unidades. [Registro](dos_unidades_y_una_recta.log).
La [auditoría independiente](../local/rev_dos_unidades_anclas.py) cubrió 120 espacios, 273 caminos y 59 ciclos.
Verificó 8.601.573 monomios y 60 incorporaciones de la parte doble. [Registro](../local/rev_dos_unidades_anclas.log).
