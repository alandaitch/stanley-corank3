# Una clase adicional en el primer sitio

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado

Usamos el marco de [Sitios unitarios](SITIOS_UNITARIOS.md). En un matroide simple de rango tres se distinguen una base $Q$ de $n\ge1$ puntos de peso $w$ y los demás puntos, llamados centros. Ninguna recta contiene tres centros y toda recta mixta con al menos tres puntos es una terna. En $Q$ se permiten rectas arbitrarias. Los pesos son enteros positivos. Los centros se ordenan por peso no decreciente salvo el último, que es libre. Los demás centros pesan al menos $w$. En cada fila $a$ tenemos el conjunto $F_a$ de vecinos anteriores de $a$ en el grafo de ternas con dos centros.

Llamamos grafo de conflictos al que une a dos centros cuando pertenecen a un mismo $F_a$. Solo interesa el conjunto de centros que aparecen al menos una vez en esos conjuntos. Al resto se le puede asignar cualquier sitio.

**Teorema.** Supongamos que después de retirar del grafo de conflictos un conjunto independiente de centros de un mismo peso el resto se puede colorear con $n$ colores. Entonces el vector $h$ del dual de la expansión es una O-sucesión pura.

En particular se puede retirar **un centro cualquiera**, sin restricción sobre su peso dentro del orden. Esto admite grafos de conflictos de número cromático $n+1$, por ejemplo cuando cada eliminación de un vértice baja el número cromático de $n+1$ a $n$. Para un ejemplo realizable con $n\ge2$ tomemos $n+1$ centros iniciales de pesos arbitrarios al menos $w$ y después un centro distinto por cada par de los iniciales, con peso mayor que todos ellos. Cada centro nuevo define sus dos aristas precisamente con los dos de su par. Las aristas se pueden marcar con $n$ puntos de $Q$, distintos en cada centro. El grafo bipartito de aristas entre centros iniciales y nuevos tiene grado máximo $n$. Se completa a un multigrafo bipartito $n$-regular agregando vértices aislados hasta igualar los tamaños de los lados y aristas entre déficits enfrentados. El teorema de Hall da un emparejamiento perfecto por conteo de grados y se repite tras quitarlo. Los $n$ emparejamientos dan las marcas sin repetición incidente. Estas ternas sin pares repetidos definen una geometría de rango tres completando con rectas ordinarias. El grafo de conflictos contiene una clique de tamaño $n+1$ y los centros nuevos no intervienen en los conflictos.

## 2. Elección de unidades y palabras

Ubicamos los $n$ colores en $n$ sitios y agregamos el conjunto retirado, que llamaremos $D$, al sitio primero. Fijamos unidades de $w$ y escribimos $b$ para el peso normalizado común de $D$. Si $D$ está vacío sirve Sitios unitarios directamente. El primer sitio puede exigir **dos** adherencias en una fila. Si esto ocurre, una de las dos es de un centro de $D$ y la otra de un centro del color primero.

Usamos los excesos de cero o uno en las fronteras de Sitios unitarios, §§2–4. Cuando no hay doble adherencia, distribuimos las unidades como en esa referencia. Cuando la hay, ponemos dos unidades en el primer sitio, una en cada pareja mixta. Al menos un sitio posterior no pide adherencia, pues $|F_a|\le n$. Tomamos el primero de esos sitios para no poner ninguna unidad. Hasta él se mantiene el exceso uno y tras él se vuelve a cero. Los sitios posteriores libres se utilizan para las parejas ordinarias y las unidades individuales como en la referencia. Quedan exactamente $n-|F_a|$ unidades para ellas. No cambia la regla de los demás sitios. La verificación de cada uno en aquella referencia solo exige del exterior los excesos y que los bloques viejos sean individuales de peso entre uno y la ventana, o parejas de peso al menos dos. Las parejas mixtas del primer sitio respetan esto.

En el sitio primero el exceso izquierdo siempre es cero. Denotamos por $R$ el exceso derecho. Cuando $R=0$ hay una unidad suelta o una sola pareja mixta. Cuando $R=1$ hay una pareja ordinaria o dos mixtas. En cualquier fila con un miembro de $D$ ya presente en la palabra elegimos uno de ellos como letra distinguida. Si uno de esos centros recibe adherencia en esta fila, es el que se elige. La identidad puede cambiar entre filas y su peso $b$ es constante.

Se siguen estas reglas de orden dentro del primer sitio.

- Con $R=0$ ponemos la letra distinguida al final, si existe, junto con su adherencia si la tiene. Una pareja mixta que no contenga a la distinguida se pone al principio. La unidad suelta, si la hay, puede ir al principio.
- Con dos mixtas se pone al final la de la letra distinguida y al principio la otra.
- Con pareja ordinaria y letra distinguida se deja ésta al final y se pone la pareja ordinaria inmediatamente antes. Sin letra distinguida se puede poner la pareja al principio. Hay una excepción de preparación. Si en la transición siguiente se agrega un centro en este mismo sitio y en el destino se usa $R=0$ con la distinguida adherida, se pone la pareja ordinaria al final, haya o no letra distinguida en la fila actual.

Las demás letras de centro son individuales y su orden es arbitrario. La regla solo mira los inventarios y posiciones de la fila siguiente y no requiere escoger de antemano sus disposiciones internas.

## 3. Verificación de las ventanas

En la comparación sea $S$ la masa antigua de centros del primer sitio, $A=S+1+R$ el final antiguo, $W\ge1$ el peso normalizado que entra y $e=W$ si entra en el sitio primero o cero si entra después. Si $R'$ es el nuevo exceso derecho, el final nuevo es $A'=S+e+1+R'$. Cuando se usa una letra distinguida en la fila nueva se tiene $1\le b\le W$.

Solo hay que evitar los cortes antiguos en la zona abierta de cada pareja nueva. Su longitud es a lo sumo uno. Las parejas al principio son seguras porque toda distancia positiva al inicio antiguo es al menos uno. Las individuales del destino pesan a lo sumo $W$. Para las demás parejas medimos la distancia $u=A-t$ de un corte antiguo $t$ hacia atrás desde $A$. El valor puede ser negativo si el corte es exterior al sitio. Cualquier intervalo abierto entre dos enteros consecutivos adyacentes a cero, $(-1,0)$ o $(0,1)$, queda libre por el tamaño mínimo de todos los bloques.

### Mixta al final

Su masa es $b+1$ y su zona consiste en las distancias
$$
 W+R-R'-e<u<b+1+R-R'-e. \tag{1}
$$
Para $e=W$, la zona es un subconjunto de $(-1,0)$, $(0,1)$ o $(1,2)$ según $R-R'=-1,0,1$. Solo el último caso requiere atención. Entonces antes había dos mixtas o una pareja ordinaria. Las dos mixtas dejaban al final un bloque de masa $b+1\ge2$. Ante una ordinaria se aplicó la excepción de preparación, dejando al final un bloque de masa dos. En ambos casos sirve.

Para $e=0$ ya existía una distinguida en el origen. No se usó la excepción de preparación. Si $R=0$, el último bloque medía $b$ o $b+1$. Si $R=1$ y había dos mixtas, el último medía $b+1$. Si $R=1$ y había pareja ordinaria, los dos últimos medían dos y $b$ en ese orden. Usamos estos datos para revisar (1).

- Con $R=R'=0$ la zona es $(W,b+1)$. El último bloque de masa $b$ no la alcanza y cualquier bloque previo agrega al menos uno. La otra masa posible $b+1$ ya alcanza el extremo superior.
- Con $R=R'=1$ la zona es la misma. El bloque final de masa $b+1$ basta, o los dos de masas $2,b$ dan distancias sucesivas $b,b+2$.
- Con $R=0,R'=1$ se obtiene $(W-1,b)$. El último bloque mide al menos $b$.
- Con $R=1,R'=0$ se obtiene $(W+1,b+2)$. Tras la última mixta se acumula $b+1\le W+1$ y la siguiente distancia es al menos $b+2$. En el caso ordinario las distancias son $b,b+2$.

Así una mixta final resulta siempre válida, incluso si la otra mixta ocupa el extremo inicial.

### Ordinaria al final

El intervalo prohibido se obtiene reemplazando $b$ por uno en (1), con $R'=1$. Para $e=W$ queda dentro de $(-1,0)$ o $(0,1)$. Para $e=0$ es $(W-1,1)$ o $(W,2)$. La primera zona está vacía de cortes por la separación mínima. La segunda no puede contener la masa de una individual, que no supera $W$, ni la de una pareja o de dos bloques, que alcanza dos.

### Ordinaria inmediatamente antes de la distinguida

Esta pareja empieza en $S+e-b$. Si $e=0$ y $R=0$, el bloque final antiguo tenía masa $b$ o $b+1$, dejando un corte una unidad después de ese comienzo o en el propio comienzo. Si $e=0$ y $R=1$, las dos mixtas antiguas dejan un corte una unidad después del comienzo y la ordinaria antigua lo conserva. La excepción de preparación no pudo aplicarse en la fila vieja porque el destino actual tiene una ordinaria. Un corte antiguo en el comienzo o una unidad después excluye todo corte en la zona abierta de longitud a lo sumo uno.

Si $e=W$ la zona en las distancias $u$ es
$$
 b-1+R<u<b+1+R-W .
$$
Para $R=0$ está en $(0,1)$ o es vacía, pues $1\le b\le W$. Con $R=1$ queda $(b,b+2-W)$. Si ya había una distinguida, la última mixta antigua tenía masa $b+1$ o bien la ordinaria estaba justo antes de una individual de masa $b$. No hay distancias en la zona. Si no había distinguida, la que ahora aparece es la propia letra entrante y $b=W$. En $(W,2)$ basta el argumento de las individuales y las parejas del apartado anterior.

Estas comparaciones cubren todos los inventarios y se hacen sobre los cortes de la palabra completa. No se pierde ningún control junto a una frontera de sitios. La entrada, la serie y la pureza siguen como en Sitios unitarios. $\square$

[Revisión independiente](REVISION_SITIO_DOBLE.md). En la ronda 3 se admite además una variante de pesos no crecientes por tramos.
