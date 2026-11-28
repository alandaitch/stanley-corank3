# Cinco pesos libres, incluso con triples entre los puntos excepcionales

Sea una simplificación de rango tres con rectas de hasta tres puntos.
Distingamos cinco clases de pesos arbitrarios. Las otras $L$ clases tienen peso común $b$.
Sea $s_e$ la cantidad de triples que unen al especial $e$ con dos puntos comunes.
Sea $T$ la cantidad de triples enteramente comunes.

**Teorema.** Basta que $L\ge10$ y
$$\max_e s_e\le\left\lfloor\frac{L-8}{2}\right\rfloor,\qquad
T\le\left\lfloor\frac{(L-9)^2}{4}\right\rfloor.$$
Con $L\ge47$, la segunda condición vale automáticamente.
Las rectas formadas por tres especiales pueden elegirse sin restricción adicional.

**Caso sin triples especiales.** Se aplica [la construcción con testigos](FONDO_ABUNDANTE.md)
con $t=5$ y $k=L-5$. Las dos cotas anteriores implican las allí exigidas.

**Identidad para cada pérdida.** Ordenemos todos los puntos en una palabra de pesos $v_0,\ldots,v_{n-1}$.
El modelo uniforme se genera con una caja por cada sitio $i<j-1$, con anchuras
$$\left(\sum_{r\le i}v_r,\quad\sum_{i<r<j}v_r,\quad\sum_{r\ge j}v_r\right).$$
Para cada par de extremos, las posiciones correspondientes de las coordenadas exteriores
forman un rectángulo de lados $v_i,v_j$.
La altura de sus columnas es la mayor masa interior de algún subintervalo retenido.
Esto resulta directamente de las desigualdades entre las dos sumas exteriores.
La configuración uniforme cuenta correctamente los soportes generadores.
Clasificándolos por las clases extremas presentes, necesitan al menos una clase intermedia.
Las tres selecciones no vacías dan exactamente los tres factores de esa columna.

Podemos borrar un conjunto de sitios cumpliendo la regla siguiente.
Para $j=i+2$ no pedimos nada. En otro caso exigimos conservar un hijo de coste mínimo.
Los hijos $(i+1,j)$ y $(i,j-1)$ cuestan respectivamente $v_{i+1},v_{j-1}$.
Cada subintervalo propio cabe en alguno de esos hijos.
Entonces se pierde exactamente $m=\min(v_{i+1},v_{j-1})$ de altura.
La versión invertida de la pérdida es $[v_i][m][v_j]$, con $[a]=1+t+\cdots+t^{a-1}$.
La inversión se toma respecto del grado máximo, suma de pesos menos tres.
Cada triple real elimina del uniforme precisamente los soportes que tocan sus tres clases solamente.
La pérdida invertida es, por tanto, el producto de los tres intervalos de sus pesos.
Ningún soporte puede atribuirse a dos triples. Basta producir su inventario exacto.

**Núcleos finitos.** Ordenemos los cinco pesos individuales y $b$, resolviendo empates arbitrariamente.
Las seis etiquetas de orden son $0,\ldots,5$. Son rangos, no masas.
Cinco puntos admiten como máximo dos triples.
En efecto, las triples distintas comparten a lo sumo un punto.
Dos de ellas ocupan los cinco puntos y comparten exactamente uno.
Las cuatro parejas disponibles forman entonces un cuadrilátero, que no contiene ningún triángulo.
Una tercera triple es imposible.

Fijada la posición de $b$, hay diez opciones de una triple especial.
Hay quince pares admisibles de triples, eligiendo su centro común y emparejando los cuatro restantes.
Así aparecen $6\cdot10=60$ y $6\cdot15=90$ casos.
El [certificado finito](cinco_reservorio.json) da una palabra para cada uno.
Cada palabra usa los cinco especiales y $g\le8$ clases de peso $b$.
También indica un lugar donde insertar clases adicionales.

Los sitios fijos representan todas las triples especiales del caso.
Representan además cada posible triple con dos especiales y una clase común.
Una pareja incluida en una triple especial nunca puede requerir esa segunda representación.
Las demás parejas se incluyen juntas, independientemente de cuáles aparezcan en la geometría.
El [generador](cinco_reservorio.py) enumera palabras y selecciona sitios con hijos mínimos conservados.
La [verificación independiente](../hall/rev_cinco_reservorio.py) comprueba las listas directamente.

**Ampliar una palabra.** Insertemos una corrida de $R=L-g$ clases comunes en el lugar indicado.
Los sitios fijos conservan sus pérdidas.
En 149 casos se inserta después de toda la palabra, sin cambiar ningún vecino interno.
En el restante, la inserción queda dentro de cuatro clases comunes consecutivas.
Ningún extremo fijo pertenece a esas cuatro. Los vecinos y los hijos usados quedan fuera de la inserción.
Las afirmaciones sobre este caso se leen también directamente en el certificado.

Consideremos un especial a la izquierda de la corrida.
Las comparaciones siguientes usan el orden fijado, también para resolver empates.
Si su vecino derecho pesa al menos $b$, usemos al especial como extremo izquierdo.
Como extremo derecho elegimos el segundo punto de cada pareja sucesiva de la corrida.
El vecino anterior a ese extremo pesa $b$. El sitio que termina en ese vecino queda retenido.
Por tanto, la pérdida produce la triple deseada con dos pesos $b$.

En el caso contrario, el certificado garantiza que el especial pesa a lo sumo $b$.
También garantiza que la clase inmediatamente anterior es común.
Tomémosla como extremo izquierdo y mantengamos los mismos extremos derechos.
El primer vecino interior es el especial. El hijo que empieza en él queda retenido.
La pérdida tiene de nuevo los tres pesos buscados.
Entre distintos especiales no se repite el extremo emisor.
Cada emisor es el propio especial o el punto común inmediatamente anterior.
A la derecha de la corrida se utiliza la construcción reflejada.
Las dos orillas utilizan extremos externos distintos, incluso cuando coinciden sus extremos interiores.
Así tenemos $\lfloor R/2\rfloor$ sitios por especial. Basta elegir $s_e$ de ellos.

Dentro de la corrida usemos sitios cuyo extremo izquierdo tiene índice local par.
El extremo derecho puede estar al menos dos posiciones después.
Su hijo izquierdo, cuando existe, empieza en una posición impar. Permanece retenido.
Hay $\lfloor(R-1)^2/4\rfloor$ sitios de esa forma.
Los elegidos producen las triples enteramente comunes.
Todos sus extremos pertenecen a la corrida. Por eso preservan las guardas de las dos orillas.
Los sitios omitidos en cualquiera de las tres familias sólo conservan más hijos disponibles.

Como $g\le8$, las hipótesis alcanzan para cada elección.
Los ápices retenidos tienen igual grado y sus pérdidas realizan exactamente la geometría.
Las desigualdades y los hijos certificados siguen valiendo al igualar pesos consecutivos.
Esto prueba el teorema para todas las multiplicidades enteras indicadas.
Finalmente $T\le L(L-1)/6$, contando las parejas comunes.
Para $L\ge47$ se cumple $(L-9)^2/4\ge L(L-1)/6$, expandiendo ambos lados. $\square$

**Controles.** El auditor comprueba las guardas y recalcula alturas mediante subintervalos.
También compara los polinomios completos sobre 150 geometrías auténticas.
Incluyó 46.792.928 monomios. [Registro principal](cinco_reservorio.log) · [Registro independiente](../hall/rev_cinco_reservorio.log)
