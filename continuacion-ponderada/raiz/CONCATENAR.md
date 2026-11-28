# Pegar pilas de componentes con pesos arbitrarios

Sean $A,B$ dos subconjuntos de un espacio lineal ponderado, ambos de rango tres.
Cubren todos los puntos. Supongamos $|A\cap B|\le1$.
Cada recta con tres o más puntos debe quedar dentro de alguno de los dos.
Todas las multiplicidades son enteros positivos arbitrarios.

**Teorema.** Supongamos que las restricciones a $A$ y $B$ admiten pilas numéricas.
Si comparten $e$, la pila de $A$ debe conservar $e$ hasta su resto terminal.
Entonces el espacio entero admite una pila numérica.
En particular, las uniones disjuntas de cualquier cantidad de bloques con pilas vuelven a admitir pilas.

**Prueba.** Sea $q$ el primer centro de la pila elegida para $B$.
Ordenemos linealmente $B$ comenzando por $q$.
Después van sus grupos en el orden de la primera contracción.
Dentro de cada grupo se puede usar cualquier orden.
Si hay intersección, cortemos la lista como $X,e,Y$.
Sin intersección pongamos $X$ vacío y $Y$ igual a la lista completa.

Ejecutemos la pila prescrita de $A$ con estos cambios en cada contracción.
Antes de sus grupos pongamos los puntos de $X$, individualmente y en orden.
Después coloquemos de igual manera los de $Y$.
Estas son las clases reales por cada centro de $A\setminus B$.
En efecto, todas las rectas cruzadas son ordinarias.

Compare cada corte superior con un corte de la fila anterior.
Dentro de $X$ los cortes se conservan.
Dentro de la parte de $A$ las ventanas se trasladan por la masa constante de $X$.
Ambos extremos de esa parte también se comparan, cuando generan cortes propios.
El izquierdo permanece fijo. El derecho retrocede el peso del centro eliminado.
Dentro de $Y$ ocurre ese mismo retroceso.
Así se conserva el anidamiento.

Termina la pila de $A$ con un resto colineal.
Eliminemos uno por uno los puntos restantes de $A\setminus B$.
En sus filas, el resto local no vacío forma un único grupo.
Sus cortes son precisamente los extremos ya controlados.
Al desaparecer ese grupo puede quedar una unión de dos tramos consecutivos.
Todos sus cortes nuevos proceden de los externos anteriores, con el mismo retroceso permitido.

En la última de estas filas queda la lista lineal completa de $B$ con grupos unitarios.
Si hay articulación, el resto local en esa fila es exactamente $\{e\}$.
Si no la hay, ese resto es vacío.
Para cada corte de la primera contracción de $B$, existe el mismo corte aumentado en $w_q$.
Está en la lista completa por la posición de $q$ y el refinamiento de los grupos.
La primera escalera de $B$ cabe por tanto en la última escalera anterior.
Seguimos la pila de $B$ hasta terminar. □

**Control.** concatenar.py reconstruye pilas y sus ideales sobre 90 pares de bloques.
rev_componentes.py revisa independientemente los cortes y polinomios.
La articulación puede diferir del primer centro elegido en $B$.
