# Caminos y ciclos con hasta dos ternas por punto

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Resultado

**Teorema candidato CDSX1.** Sea $N$ un matroide sin lazos de rango tres.
En su simplificación, supongamos que las rectas largas tienen exactamente tres puntos.
Supongamos que cada punto pertenece a lo sumo a dos rectas largas.
Entonces el vector $h$ de independencia de $N^*$ es una O-sucesión pura.

Llamamos larga a una recta con al menos tres puntos.
Los pesos individuales son arbitrarios.
En particular, podemos tomar cualquier grafo cúbico simple.
Sus aristas representan puntos y sus estrellas representan rectas largas.
El resultado incluye el grafo de Petersen.

Construimos un grafo $G$ con un vértice por terna.
Un punto de dos ternas da una arista entre ellas.
Un punto de una terna da un terminal en su vértice.
Cada vértice tiene tres incidencias contando terminales.
Las aristas ordinarias forman un grafo simple.
Borramos temporalmente los puntos sin terna.

Usamos los árboles de [Particiones planas](PARTICIONES_PLANAS.md), PPLX2.
En cada nodo hay dos o tres hijos y tres listas expuestas.
Las ternas entre hijos usan tres hijos distintos.
Deben ser incomparables en el producto de las listas enfrentadas.
Los hijos se concatenan en cada lado según PPLX, (1).

**Lema candidato CDSX2.** Toda componente de $G$ admite un árbol con hojas individuales,
salvo posiblemente la componente $K_4$ sin terminales.

Resolvamos por separado las componentes.
El $K_4$ cerrado representa la configuración de Pasch.
Para esa hoja usemos [Hojas de Pasch](HOJAS_DE_PASCH.md), HDPX.
Juntemos las componentes por nodos binarios.
Agreguemos así también los puntos sin terna.
Por HDPX y PPLX se obtiene CDSX1 de CDSX2.

## 2. Herramientas

Solo necesitamos controlar un lado expuesto en cada unión.
Podemos asignar los hijos a las posiciones para que aparezcan
en cualquier orden deseado sobre ese lado.
En los hijos se pide la lista de la dirección correspondiente.
La permutación cíclica de ejes permite llevar una dirección a otra.
También podemos invertir una lista expuesta.
Para ello reflejamos el árbol intercambiando los otros dos índices en todos los nodos.
La regla de concatenación invierte entonces simultáneamente los tres órdenes, renombrando los ejes.
La incomparabilidad se conserva.

Un conjunto sin ternas admite cualquier orden en un lado por uniones binarias.
Podemos sustituir una hoja por un árbol.
En las ternas anteriores usamos cualquier punto del nuevo bloque en lugar de la hoja.
Dos comparaciones estrictas opuestas siguen siendo estrictas.
En particular podemos insertar libremente un punto aislado en una posición de una lista.
Véase [Escaleras y Pasch](ESCALERAS_Y_PASCH.md), EYPX, §2.

### Un camino con dos terminales

Tomemos un camino simple de vértices $v_1,\ldots,v_k$.
Sus extremos tienen terminales elegidos $p_0,p_k$.
Permitimos $k=1$ con dos terminales distintos en un vértice.
Escribamos $p_i$ para la arista entre $v_i,v_{i+1}$.
Cada $v_i$ tiene un tercer punto $s_i$.
Si el camino tiene cuerdas, dos de los $s_i$ pueden coincidir.

Formemos un hijo con los $p_i$ de índice par y otro con los de índice impar.
El tercero recibe todos los puntos restantes, incluidos los $s_i$.
Las ternas internas del tercero corresponden al grafo sin el camino.
Cada arista que sale del camino queda como terminal en el extremo restante.
Cada cuerda queda como punto sin terna interna.

Supongamos resuelto ese hijo.
Asignemos valores reales $z_s$ estrictamente crecientes en su lista enfrentada.
Fijemos $x_0$ y calculemos
$$
                   x_i=-z_{s_i}-x_{i-1}\qquad(1\le i\le k).       \tag{1}
$$
Si los $x$ son distintos dentro de cada paridad,
ordenemos los primeros dos hijos por $x_i$ creciente.
Cada terna transversal tiene suma cero.
Dos de ellas difieren en alguna entrada, luego son incomparables.

Para dos posiciones de la misma paridad, la diferencia de los $x$
es la suma alternada de los $z$ en un intervalo par no vacío.
Si ninguna de esas sumas es idénticamente nula, podemos evitar todos sus ceros.
En efecto, el orden estricto deja un abierto y hay finitos hiperplanos propios.
Esto sirve en particular para todo camino inducido.
También sirve si ningún intervalo par tiene todos sus terceros puntos emparejados dentro del intervalo.

## 3. Reducción por cortes

Procedemos por inducción en la cantidad de vértices de una componente conexa.
Si hay dos terminales o más, elijamos un camino más corto entre dos de ellos.
No tiene cuerdas. Apliquemos el §2 e inducción al resto.
Ninguna componente restante puede ser un $K_4$ cerrado,
pues una componente propia tiene al menos una arista hacia los vértices retirados.

Quedan cero o un terminal.
Con un puente separamos sus dos lados y lo tratamos como terminal en cada lado.
Ambos lados admiten árboles por inducción.
Sustituyamos la hoja del puente en uno por todo el otro árbol.
En la terna antigua usemos el terminal correspondiente del segundo árbol.
Así se comparte exactamente el punto del puente.

Supongamos que no hay puentes.
Para un conjunto propio no vacío de vértices llamemos frontera a las aristas que salen de él.
Buscamos un conjunto $S$ con dos aristas de frontera que no contenga el posible terminal.
Si hay un solo terminal, descartamos el caso en que el complemento sea solo su vértice.
Elijamos $S$ mínimo por inclusión entre las posibilidades restantes.
Ambos lados son conexos pues cada componente necesitaría dos aristas de frontera.

Las dos aristas salen de vértices distintos $u,v$ en $S$.
Si coincidieran, su tercera arista sería puente.
Tampoco son adyacentes $u,v$ dentro de $S$.
Si lo fueran, a cada uno le quedaría una arista hacia $S-\{u,v\}$.
Este conjunto sería menor y tendría frontera dos.
Por tanto añadir $uv$ al lado $S$ da un grafo cúbico simple más pequeño.

El lado complementario se resuelve por inducción con dos terminales nuevos $x,y$.
Si el lado cerrado de $S$ difiere de $K_4$, apliquemos también inducción allí.
Sustituyamos la hoja $uv$ por el árbol del complemento.
En las estrellas de $u,v$ usemos $x,y$ respectivamente.

Si el cierre es $K_4$, las ternas de $S$ se escriben
$$
             (x,a,b),\quad(y,a',b'),\quad(z,a,b'),\quad(z,a',b).
$$
Tomemos el complemento como primer hijo, con $z$ insertado entre $x,y$.
Renombremos los extremos si hace falta para tener $x>z>y$.
En los otros dos hijos usemos $a<a'$ y $b<b'$.
Las cuatro ternas son incomparables.

En lo que sigue se cumple por tanto la propiedad siguiente.

**Propiedad de corte.** Toda frontera tiene al menos tres aristas,
salvo la que aísla al único vértice con terminal, cuando existe.

En efecto, en cada corte de dos aristas queda un lado sin terminal.
Solo se descartó el caso indicado.
El $K_4$ cerrado se exceptuó desde el enunciado de CDSX2.

## 4. Un ciclo par mínimo

El grafo es conexo sin puentes, de grado máximo tres.
No tiene vértice de corte, pues dos partes precisarían cuatro incidencias.
Tiene algún ciclo y algún vértice de grado tres.
Existe un ciclo par.
En efecto, si un ciclo impar tiene cuerda, hay tres caminos internamente disjuntos entre dos vértices.
Si no tiene cuerda, alguno de sus vértices tiene grado tres por existir a lo sumo un terminal.
Su vecino exterior pertenece a una componente exterior que vuelve a otro vértice del ciclo.
De lo contrario habría un puente.
Así obtenemos un camino exterior entre dos vértices distintos del ciclo.
De nuevo hay tres caminos y dos tienen la misma paridad.

Elijamos un ciclo par mínimo $C$ de longitud $2r$.
Toda cuerda une vértices de la misma paridad cíclica.
En otro caso daría un ciclo par menor.
Hay a lo sumo una cuerda.
Para verlo, dos cuerdas tienen extremos distintos por el grado.
Si no se alternan, sustituyamos los dos arcos disjuntos correspondientes por las cuerdas.
Ambos arcos tienen longitud par al menos dos.
Se obtiene un ciclo par menor.
Si se alternan, hay dos maneras de cerrar usando ambas cuerdas y dos arcos opuestos.
La suma de las longitudes de los dos arcos elegidos es par en ambos casos.
La menor longitud de ciclo resultante es a lo sumo $r+2$.
Esto basta si $r>2$.
Para $r=2$ dos cuerdas darían la componente $K_4$.

### Tres caminos de la misma paridad

Buscamos dos vértices unidos por tres caminos internamente disjuntos de igual paridad.
Llamemos brazos a los tres caminos.
Sea $H=G-V(C)$.
Si una componente de $H$ tiene tres conexiones o más con el ciclo,
tomemos un árbol generador de esa componente.
Numeremos los vértices del ciclo consecutivamente.
En cada conexión sumemos el índice cíclico y la profundidad del extremo exterior en el árbol.
Dos conexiones tienen sumas de la misma paridad.
Sus extremos en el ciclo son distintos por el grado máximo tres.
El camino que los une por el árbol tiene la paridad de su diferencia de índices.
En efecto, a la distancia en el árbol se añaden dos aristas.
Por tanto este camino y los dos arcos del ciclo son los tres brazos buscados.

Si no existe tal componente, por la propiedad de corte solo puede quedar fuera
el vértice con terminal, aislado en $H$.
El caso $H$ vacío es imposible.
En efecto, las $2r$ incidencias del ciclo fuera de sus aristas
usarían a lo sumo una cuerda y un terminal, con $2r\ge4$.
Si fuera queda solo el vértice con terminal, hay dos conexiones con él.
En el ciclo no hay terminales, de modo que $2r\le4$.
Tenemos un cuadrado con una cuerda.
Las dos conexiones salen de los vértices opuestos que no usan la cuerda.
Entonces hay tres brazos de longitud dos.

## 5. La construcción en los tres brazos

Sean $u,v$ los extremos.
Numeremos las aristas de cada brazo desde cero, empezando en $u$.
Pongamos en el hijo $B$ los puntos de aristas de índice par.
Pongamos en $D$ los de índice impar.
Los demás puntos forman el hijo $A$.

Cada vértice interior de un brazo da una terna transversal.
Su tercer punto, en $A$, puede ser un terminal.
También puede ser una arista hacia otro vértice interior del mismo brazo o de otro.
O puede ser una arista hacia el resto del grafo.
Los extremos $u,v$ ya consumen sus tres incidencias en los brazos.

En $A$ resolvamos por inducción las componentes fuera de los brazos.
Cada arista que llega desde ellos da un terminal en el extremo restante.
Agreguemos por uniones binarias los demás puntos de $A$.
Todos los hijos son no vacíos.
A lo sumo un brazo es una sola arista por simplicidad.
En particular hay interiores y cada interior usa un tercer punto en $A$.

Como en el §2, elijamos valores genéricos $z$ crecientes en la lista expuesta de $A$.
Usemos (1) en los vértices interiores de cada brazo por separado.
En un mismo brazo no se fuerza ningún empate entre etiquetas de la misma paridad.
En efecto, una suma alternada idénticamente nula en un intervalo par
requeriría emparejar todos sus terceros puntos dentro de ese intervalo.
Solo quedarían en la frontera las dos aristas extremas del tramo.
El tramo contiene al menos dos vértices y su complemento contiene $u,v$.
Esto contradice la propiedad de corte.

Podemos sumar una constante a las etiquetas pares de un brazo,
restándola de sus impares, sin cambiar (1).
Así evitamos también todos los empates entre brazos.
En $B,D$ pedimos el orden creciente de las respectivas etiquetas.
Por (1) las ternas transversales son incomparables.
Falta realizar los órdenes pedidos dentro de esos dos hijos.

### Longitud par

Cada uno de $B,D$ tiene una sola terna interna, la de un extremo.
Con una sola terna puede exponerse cualquier orden.
Basta usar tres hijos con sendos bloques consecutivos, uno por entrada de la terna.
En cada bloque ya no hay ternas.

### Longitud impar

En $D$ no hay ternas.
En $B$ hay dos, las de $u$ y $v$.
En cada brazo de más de una arista las etiquetas inicial y final son distintas.
Para un brazo de una arista se trata del mismo punto.

Tomemos la etiqueta final menos la inicial para cada brazo.
Si hay diferencias de ambos signos, separemos en $B$ los tres brazos
mediante constantes suficientemente distantes.
Cada brazo constituye un bloque.
Usémoslos como tres hijos de $B$ en el orden deseado sobre el lado expuesto.
Sobre los lados enfrentados de esos hijos pidamos también los órdenes por etiquetas.
En un bloque sin ternas podemos imponer el mismo orden en dos lados.
Si los índices son $i,j$ distintos, usemos hijos binarios de índices $i,j$.
En ambos lados se leen esos hijos en el mismo orden según PPLX, (1).
Basta iterar la división en dos partes consecutivas.
Así las dos ternas son incomparables por las diferencias de signos opuestos.

Si todas las diferencias no nulas tienen el mismo signo,
intercambiemos los nombres de los extremos si hace falta.
Supongamos que en cada brazo largo la etiqueta inicial es menor que la final.
En un brazo impar invertir el sentido conserva la paridad de cada índice.
Traslademos las etiquetas pares de cada brazo largo para que
sus dos extremos queden a lados opuestos de cero.
En el posible brazo corto situemos en cero su única etiqueta.
Los otros empates se evitan perturbando las constantes de los brazos largos.
Las desigualdades estrictas se conservan.

Sin brazo corto, las tres entradas iniciales preceden a las tres finales.
Usemos dos bloques consecutivos, cada uno con una sola terna.
Con un brazo corto hagamos tres bloques consecutivos.
El primero contiene las dos entradas iniciales y el punto común.
Cada bloque siguiente contiene una de las dos entradas finales restantes.
El primer bloque tiene una sola terna.
La segunda terna cruza los tres bloques y es la única transversal allí.
Las entradas libres se incluyen en los bloques respetando el orden.
Así se realiza la lista pedida y termina la inducción.
Esto demuestra CDSX2 y CDSX1. $\square$

## 6. Puntos usados una sola vez

**Lema candidato CDSX3.** Consideremos solo ternas como rectas largas.
Mientras alguna terna tenga un punto que no aparece en otra, retiremos esa terna
y ese punto. Podemos retirar también los puntos libres.
Si lo que queda tiene árbol con hojas individuales, también el sistema original.
Se admite un resto vacío.

En efecto, revertimos las operaciones.
Un punto libre se agrega por un nodo binario o como primera hoja.
Sea $\{a,b,c\}$ la terna a restaurar con $a$ nuevo.
Los puntos $b,c$ ya están presentes.
En el menor nodo que contiene ambos ocupan hijos distintos.
Si solo hay dos hijos, agregamos la hoja $a$ en la tercera posición.
La terna es la única transversal en ese nodo.
El orden relativo de todas las entradas anteriores se mantiene en cada lado.

Si hay tres hijos, escribamos la terna nueva como $(b,c,a)$
en el orden de los hijos que contienen $b,c$ y del hijo restante.
Ninguna terna previa tiene las dos primeras entradas $b,c$.
Para mantener la anticadena, las terceras entradas de las ternas con
primer par mayor o igual a $(b,c)$ deben quedar antes de $a$.
Las terceras entradas con primer par menor o igual deben quedar después.
Cada entrada del primer grupo precede a cada entrada del segundo.
En efecto, sus pares están ordenados en sentido opuesto y difieren.
Esto se sigue de la anticadena previa.
Elijamos cualquier hueco entre esos dos grupos, admitiendo grupos vacíos.
Insertemos $a$ en ese hueco de la lista expuesta del tercer hijo.
Es posible por la sustitución de una hoja del §2.
No se cambian comparaciones antiguas en ningún antepasado.
La terna nueva satisface todas las comparaciones requeridas. $\square$

En particular, podemos aplicar CDSX2 al resto si cada punto remanente
aparece en dos ternas a lo sumo y no queda ninguna componente $K_4$ cerrada.
Así se admiten puntos originales usados arbitrariamente muchas veces.
También se puede empezar con cualquier sistema de PPLX2 con hojas individuales.
La condición sobre las hojas permite insertar en cualquier hueco.
No afirmamos esa libertad dentro de una hoja de Pasch.

## 7. Construcción y controles

El [programa](caminos_de_dos.py) construye los maximales y verifica el numerador completo.
Usa Python 3.12 con aserciones activas.
No requiere dependencias.
Para las etiquetas crecientes toma potencias sucesivas de siete.
Un punto aparece a lo sumo dos veces en los terceros puntos del tramo.
Así, el término no nulo de mayor exponente domina los anteriores.
Las traslaciones de los brazos se realizan con enteros tras multiplicar por diez.
Se comprueba explícitamente cada orden y la anticadena en cada nodo.

El programa calcula los vértices de las particiones y les resta una unidad por coordenada.
La cuenta de divisores se hace por máximos en cuadrantes.
Se comparan todos los coeficientes con los obtenidos de las rectas.
No se necesita enumerar las copias paralelas.

~~~sh
python3 -B caminos_de_dos.py | diff - caminos_de_dos.log
python3 -B caminos_de_dos.py --petersen
echo '{"pesos":[1,2,4,5,3],"ternas":[[0,1,2],[0,3,4]]}' | python3 -B caminos_de_dos.py --entrada
~~~

En la entrada numeramos los puntos desde cero.
Cada terna de la lista representa una recta larga.
Las demás parejas son rectas ordinarias.
Para CDSX3 se puede agregar el campo `"pelar":true`.
Tras el pelado se pide un máximo de dos ternas por punto.
Si hay que restaurar ternas se excluyen del resto las componentes cerradas de Pasch.
Para CDSX1 directo se admiten esas componentes.
El programa está pensado para controles pequeños, con entrada de rango tres.
La búsqueda de un ciclo par mínimo enumera caminos simples.

El [registro](caminos_de_dos.log) incluye las cuatro variantes de tres brazos.
En Petersen usamos pesos de uno a quince en las aristas.
El [ejemplo](petersen.json) tiene 81 maximales de grado 117.
También se probaron una y dos componentes de Pasch y un ejemplo con puente.
Se agregaron 420 ensayos desde ciclos con emparejamientos y sus variantes.
Se ensayó también el agregado de ternas con puntos nuevos.
En esos 420 casos se verificaron 104 662 maximales.
Estos controles son auxiliares.
