# Ordenar rayos mediante el peso del próximo punto

Fijemos un orden de eliminación de las clases de un dual ponderado de rango tres.
Nos detenemos al quedar un resto colineal.
En una fila con centro $p$ agrupamos los puntos posteriores por rectas incidentes.
Su peso total es $W$. Sea $q$ el centro siguiente, cuando exista.
Escribamos $G$ para su grupo, $A=w_q$, y $d$ para el máximo común divisor posterior.

**Teorema.** En cada transición supongamos que todo grupo distinto de $G$ pesa hasta $A+d$.
Entonces existe una pila de escaleras que realiza el vector $h$ del dual.
La condición sólo se exige cuando el resto tiene rango tres.

**Prueba.** Ponemos $G$ en un extremo de la fila inicial.
En la fila siguiente, $H=G-\{q\}$ constituye un grupo si tiene puntos.
Cuando existe, ponemos $H$ en ese mismo extremo.
Si el grupo saliente es distinto, lo ponemos en el extremo opuesto.
Si $H$ es vacío, ambos extremos quedan disponibles.
Así se puede satisfacer esta regla durante todo el orden.

Por reflexión de ambas filas, basta analizar una transición con $G$ primero.
Sea $h=w(H)$. Todo corte interno $b'$ de la fila siguiente verifica
$$h\le b'\le W-A-d.$$
Cada grupo pesa un múltiplo positivo de $d$.
El primer corte anterior vale $A+h$.
Es interior porque antes de cada transición hay al menos dos grupos.
Si $b'\le A+h$, ese corte pertenece a $[b',b'+A]$.
De lo contrario, el último corte anterior alcanza $W-A-d$ por hipótesis.
Tomemos el primer corte anterior $c\ge b'$.
Su predecesor vale a lo sumo $b'-d$ porque todos son múltiplos de $d$.
El grupo intermedio difiere de $G$ y pesa hasta $A+d$. Luego $c\le b'+A$.

Cada esquina de la segunda escalera cabe así en la primera.
Al retirar una clase de peso $a$, se anteponen $a$ copias de su escalera de contracción.
Detrás se traslada la pila correspondiente al resto.
La inclusión probada garantiza cierre por divisores en cada cruce.
Las esquinas de cada última copia alcanzan el grado global, pues su peso total disminuye exactamente.
Para la última clase con resto colineal usamos el producto con su escalera.
La fórmula de eliminación y contracción cuenta los mismos pisos. [Identidad y escaleras](MARCAS.md)
Esto prueba la afirmación. $\square$

**Corolario.** Todas las rectas no ordinarias son triples e incluyen algún punto de peso mínimo $b$.
Los pesos estrictamente mayores son distintos y dos consecutivos difieren al menos $b-1$.
Entonces se admiten todas las multiplicidades descritas.

**Prueba.** Si hay pesados, retiremos primero el más liviano entre ellos.
Siguen los restantes en orden decreciente y finalmente los puntos de peso $b$.
Cuando $q$ es pesado, su peso $A$ supera al menor pesado en al menos $b-1$.
En particular $A\ge2b-1$.
Fuera del grupo de $q$, un grupo con dos puntos incluye al menos un liviano.
El otro pesa como máximo $\max(b,A-b+1)$.
Los grupos dobles pesan por tanto como máximo $A+1$, y los unitarios también.
El divisor $d\ge1$ permite aplicar el teorema.
Cuando $q$ es liviano, todos los supervivientes pesan $b$.
Entonces $A=d=b$ y cualquier grupo pesa hasta $2b$.
Si todos los puntos eran livianos, el mismo argumento vale desde el principio. $\square$

[Control por incidencias y polinomios](grupo_siguiente.py) · [Registro](grupo_siguiente.log)

[Reconstrucción independiente](../local/rev_grupo_siguiente.py) · [Registro independiente](../local/rev_grupo_siguiente.log)
