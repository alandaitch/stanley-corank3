# Un rayo largo por centro y núcleo sin centros

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** Si cada centro de la recta $T$ tiene a lo sumo un rayo con más de un punto exterior, vale Stanley para cualquier peso entero positivo de los centros y cualquier peso común $w$ en los exteriores. No hace falta que $Q$ o $Q$ con un solo centro tengan rango tres. Verifiqué el argumento contra [D′, §4](../../continuacion-2026-11-27/informe.md), [RECTA_PERFILES, §3](RECTA_PERFILES.md) y el [pegado por soportes](../h-salto/REVISION_SUBSISTEMA.md).

## Construcción simultánea

Ordená los centros por tamaño no decreciente $s_i$ del rayo especial. Tomá $s_i=1$ si todos son unitarios. Sean $n=|Q|$, $W=nw$, $a_i$ los pesos, $c_i$ sus sumas parciales, $c_0=0$, $A=c_m$ y $D_i=A-c_i$. Como $T$ es una recta de un matroide simple de rango tres, $m\ge2$ y $n\ge1$.

En $c_{i-1}\le x<c_i$, para $(j-1)w\le z<jw$ y $1\le j\le n$, ponemos
$$
 0\le y<D_i+w(n-\max(s_i,j)).
$$
Es la escalera de $(s_iw,w,\ldots,w,D_i)$ con $n-s_i$ copias de $w$ después de la primera parte, omitiendo $D_i$ si es cero. Cuando $D_i>0$, el corte $nw$ es propio. Con $D_i=0$, el bloque $j=n$ está vacío. La altura no crece ni en $z$ ni al pasar al centro siguiente. En particular las reinserciones en orden inverso respetan la pared anterior.

Si $Q$ tiene rango tres, sea $K$ el tamaño de una recta mayor de $Q$. Entonces $K\ge s_m$. En efecto, si $s_m\ge2$, el rayo es la intersección con $Q$ de una recta que contiene un par exterior. Aplicamos D′ a $Q$ con sus $n-K$ pisos sobre $y$. Dilatamos por $w$ y trasladamos en $x$ por $A$.

En la pared unitaria $x=0$, un punto con $z=j-1$ satisface $y+1\le n-K$. También $y+1\le n-j-1$ por el grado $n-3$, de modo que solo se consideran bloques ocupados con $j\le n-2$. La primera cota basta para $j\le s_m$. La segunda basta para $j>s_m$. Al dilatar, la pared cabe en el último tramo. Si $Q$ tiene rango menor que tres se omite esta pieza.

Todo maximal de un tramo no vacío debe estar en $x=c_i-1$, al final de una meseta en $z$ y arriba en $y$. Si la meseta acaba en $z=jw-1$, su altura es $D_i+(n-j)w$. La suma de las tres coordenadas es $W+A-3$. Ese mismo grado tienen los maximales de la pieza trasladada. Si el último tramo está vacío, el primero sigue siendo no vacío porque $D_1>0$.

## Serie y rango bajo

Sea $E_i$ la escalera de los rayos solos, de suma $W$, y $J$ la de $(a_1,\ldots,a_m)$. Con $[a]=1+u+\dots+u^{a-1}$, la partición de cada altura en un tramo de tamaño $D_i$ y el resto da la serie
$$
 [W]H_J+\sum_i u^{A-a_i}[a_i]H_{E_i}+u^A H_{G_Q}.
$$
Se toma $H_{G_Q}=0$ si $Q$ no genera rango tres. Los tres términos corresponden a los conjuntos generadores cuyo soporte toca al menos dos centros, exactamente uno o ninguno. En el primer caso hace falta y basta al menos una copia exterior. En el segundo hay que tocar dos rayos distintos. Con un único rayo no existen tales generadores y la escalera de una sola parte está vacía.

Si $Q$ es colineal con $n\ge2$, su recta contiene a lo sumo un centro de $T$. Si lo contiene, todos los exteriores forman un solo rayo por ese centro. Queda último, con $s_m=n$ y $D_m=0$. Su tramo es vacío. Si $n=1$, todos los centros tienen un solo rayo. Entonces solo queda $[w]H_J$. El conteo directo evita aplicar un paso de rango tres a una restricción que ya perdió rango.

## Variante

En rango tres basta tener una lista de composiciones de rayos que satisfaga (1) de RECTA_PERFILES. Pedimos además que en la composición final todas las partes de tamaño al menos tres estén en un prefijo de suma a lo sumo $K$. En ese prefijo cada extremo es a lo sumo $K$. Más allá, el extremo del bloque $j$ es a lo sumo $j+1$, con índices desde uno. Las dos cotas de la pared siguen sirviendo. El resto del pegado es idéntico con la altura de cada escalera.

Por ejemplo, supongamos que en cada centro hay a lo sumo un rayo de tamaño $r_i\ge3$, y además $b_i$ pares. Ponemos $r_i=0$ si no hay tal rayo. Basta poder ordenar los centros de modo que
$$
 r_i\le r_{i+1},\qquad b_i\le b_{i+1}+\left\lfloor\frac{r_{i+1}-r_i}{2}\right\rfloor.
$$
En la composición final ponemos primero el rayo grande si existe. Al refinar hacia atrás, reservamos $r_i$ lugares consecutivos de la parte de tamaño $r_{i+1}$, si $r_i>0$. En el resto de esa parte y los pares de llegada caben los $b_i$ pares necesarios. Se divide lo demás en unos. Se conservan todos los extremos de llegada. Solo la composición final necesita el orden que da la inclusión de la pared.

## Dos listas con las partes largas al final

**Dictamen favorable para las dos listas.** Usamos exactamente las coordenadas de RECTA_PERFILES, §3. En ambos brazos $x$ es el eje común en que se miden los cortes. El primer brazo tiene altura en $y$ y el segundo en $z$. Cada lista debe satisfacer (1) de esa nota con las composiciones en esta misma orientación. Si $Q$ tiene rango tres, pedimos que en la última composición de cada lista no vacía las partes de tamaño al menos tres estén al final y que su suma en cada lista sea a lo sumo $K$.

Apilamos D′ para $Q$ en $x$. Todo punto unitario $(j,y,z)$ del ideal tiene $j<n-K$ y $j+y+z\le n-3$. El sufijo de partes largas empieza a partir de la posición $n-K$ o después. Por tanto, en cualquier posición ocupada $j$ con índices desde cero, el primer extremo estrictamente mayor satisface $e(j)\le j+2$. En la pared $z=0$ resulta
$$
 y+1\le n-2-j\le n-e(j).
$$
En la pared $y=0$ vale la misma cuenta para $z+1$. Tras dilatar por $w$, los dos bloques de borde caben simultáneamente. No se necesitan omisiones ni presencias elegidas por separado.

Los descensos de los brazos a la caja se conservan porque $0\le x<W$ en ambos. El resto del cierre, la pureza y la serie siguen de la §3 de RECTA_PERFILES. Si $Q$ tiene rango menor que tres no hay pieza exterior ni condición sobre las composiciones finales. La clasificación por soportes anterior sigue valiendo. De haber un centro con un solo rayo, su escalera vacía no contribuye a la suma de soportes con un único centro.

Con refinamientos hacia atrás puede elegirse libremente el orden de la composición final y poner las partes largas al final. En particular la condición numérica para $r_i,b_i$ de la sección anterior puede aplicarse por separado en cada una de dos listas. Para (1) sin refinamiento se exige la desigualdad en la orientación utilizada. Invertir arbitrariamente una composición puede cambiarla.

**Precaución.** Un intercambio literal de $x$ con la altura de todo el brazo podría dejar $x\ge W$ por el sumando de masa residual. El descenso a la caja quedaría sin apoyo. La prueba usa el eje común original y solo orienta las composiciones de rayos. El sufijo de partes largas en esta orientación equivale al prefijo de la versión de una lista cuando se intercambian los ejes de la escalera.
