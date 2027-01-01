# Ciclos sobre un núcleo con colores y pesos libres

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ un matroide simple de rango tres. Sus puntos se dividen en un
núcleo no vacío $S$, otro conjunto $Q$ y los privados adicionales
descritos enseguida. Sobre $Q$ tome
un grafo simple de grado máximo dos. Cada arista $uv$ recibe un color
$c\in S$. Las aristas incidentes en un vértice tienen colores distintos.
Cada arista determina la recta con $u,v,c$ y, opcionalmente, uno o más
puntos privados adicionales. Un punto privado está solo en esa recta entre
las rectas de tres o más puntos. En los ciclos pedimos que dos aristas
consecutivas no lleven ambas privados adicionales. En los caminos no hay
restricción. Fuera del núcleo, estas son todas las rectas de tres o más
puntos. Admitimos cualquier geometría interna en $S$.

**Teorema candidato a mano.** Para todos los pesos enteros positivos,
el vector $h$ del dual de la expansión es una O-sucesión pura siempre que
el núcleo tenga la proyección del §2. En particular, basta que $S$ sea
uniforme o admita una pila real para los pesos en cuestión. Si el núcleo
admite pila real se la puede prolongar sin cambiar su orden.

Se pueden incluir además componentes de bosque de grado arbitrario
sin puntos privados adicionales por [Bosques por postorden](POSTORDEN_BOSQUES.md),
procesándolas antes de los ciclos. En esa referencia se intercambian los
nombres de núcleo y centros respecto del papel que cumplen aquí.
[El giro de ciclos](GIRO_CICLOS.md) pide grado máximo dos en el grafo
formado al borrar en un orden de pesos. Aquí el grafo se prescribe antes
de dar pesos y las aristas llevan los colores del núcleo. Pueden repetirse
tantas veces como se quiera en aristas disjuntas.

## 2. Una letra que se mueve

Para una lista de pesos positivos de masa $D$ su escalera es la unión de
los rectángulos de lados $t,D-t$ con $t$ una suma parcial propia. Todos
los rectángulos parten del origen y los exponentes comienzan en cero.
Se pide que el núcleo de rango tres admita un ideal puro de la serie
correcta cuya proyección en dos ejes esté contenida en la escalera de
algún orden de los puntos de $S$ por separado. En rango menor se toma
el ideal vacío. Con una pila real basta abrir los grupos de la última
fila y agregar el último punto. Los cortes previos siguen sirviendo y
la masa total crece.

Se insertan los puntos fuera de $S$ por la regla de
[las pilas](../../RESULTADO.md). Al incorporar un punto se usa la
escalera de los grupos de puntos anteriores sobre las rectas por él.
La losa tiene el espesor del punto y se traslada la parte vieja en ese
eje. La serie se deduce por borrado y contracción, y las esquinas de
la losa tienen grado final igual a la masa acumulada menos tres. Basta
que la escalera reciba la proyección vieja. Entre dos filas, si el
punto de la anterior es $p$, de peso $P$, basta que cada corte anterior
$t$ tenga un corte nuevo en $[t,t+P]$. Incluimos los extremos. En cada
comparación se pueden abrir los grupos viejos porque esto agrega cortes.

En la palabra abierta de una fila están los colores en el orden fijo
de $S$, con otras letras intercaladas. Para la fila siguiente se puede
agregar $p$ junto a un color $C$ y fusionarlo con él. Los cortes anteriores
se trasladan en cero o $P$, pues solo se agranda la parte de $C$. También
se puede agregar $p$ suelto en cualquier posición.

Usaremos dos variantes cuando hay una letra anterior $h$ de peso $H\le P$.

* Si $C$ precede a $h$, en el mismo paso de agrandar $C$ se puede mover
  $h$ hacia la derecha cualquier cantidad de posiciones. Los cortes entre
  la posición vieja de $h$ y la nueva reciben el aumento $P-H$ en vez
  de $P$. En particular los dos cortes junto a la posición vieja pueden
  ir al mismo corte. Si $C$ sigue a $h$ se puede mover $h$ hacia la
  izquierda por reflexión.
* Suponga que $C$ precede a otro color $B$. Si se mueve $h$ hacia la
  derecha desde algún lugar entre $C$ y $B$ hasta justo antes de $B$,
  se puede en ese paso fusionar $h$ con $B$. También sirve si ya estaba
  allí. Para el corte viejo inmediatamente anterior a $B$ se usa el
  comienzo de la nueva parte $[h,B]$, con avance $P-H$. Para los cortes
  desde el final de $B$ se usa $P$. Se admite la regla reflejada.

Esto permite cruzar pesos arbitrariamente grandes sin pagar su masa.

## 3. Elegir el comienzo de un ciclo

Numeremos en el sentido elegido los vértices $v_1,\ldots,v_m$ de un ciclo
de longitud $m\ge3$. Escribamos $c_i$ para el color de la arista de
$v_i$ a $v_{i+1}$, con $v_{m+1}=v_1$. Los órdenes de colores se comparan
según su posición en la palabra de $S$.

**Lema.** Se puede elegir el comienzo y el sentido para que
$w(v_{m-1})\ge w(v_1)$ y exista un índice $2\le j\le m-1$ con
$w(v_j)\ge w(v_1)$ tal que

- si $c_1<c_m$, entonces $c_j\le c_1$,
- si $c_1>c_m$, entonces $c_j\ge c_1$.

En efecto, empiece en un vértice de peso mínimo. Si ningún sentido
sirve, sus dos colores son el mínimo y el máximo de todo el ciclo
y cada uno aparece solo allí en una arista. De otro modo, en uno
de los dos sentidos habría otro color igual o más extremo que el
inicial en la dirección que se pide. Elija entonces el más liviano
entre los dos vecinos del vértice mínimo, y recorra el ciclo dejando
el vértice mínimo para el final. El otro vecino es ahora $v_{m-1}$.
Los colores $c_m,c_{m-1}$ son los extremos únicos y $c_1$ es interior.
Sirve $j=m-1$. $\square$

## 4. Insertar el ciclo

Tratemos primero las ternas. El punto $v_1$ entra sin fusiones. Al insertar
$v_{i+1}$ se incorpora en la palabra $v_i$ como parte de $[c_i,v_i]$
en el orden que convenga, para $1\le i<m$. Solo en la última fila hay
una segunda fusión, la de $h=v_1$ con $B=c_m$.

Por reflexión basta tratar $c_1<B$. En la fila de $v_2$ se pone $h$
inmediatamente después de $c_1$. Hasta la operación de índice $j$ del
lema, las nuevas letras que se fusionen con ese color van a la izquierda
del color. Así se conserva la posición inmediata de $h$ a su derecha.

Si $j=m-1$, el color $c_j$ precede a $h$, que precede a $B$. Usamos
la segunda variante del §2 con $p=v_j$ y $C=c_j$ al insertar $v_m$.

Si $j<m-1$, usamos la primera variante con $p=v_j$ y $C=c_j$ al
insertar $v_{j+1}$. Dejamos $h$ inmediatamente antes de $B$ si
$c_{m-1}<B$ e inmediatamente después si $c_{m-1}>B$. En ambos casos
se llega moviendo hacia la derecha. Hasta el cierre, toda nueva letra
que se fusione con $B$ se coloca del lado opuesto a $h$. En la última
fila basta la segunda variante, sin mover ya a $h$, usando la reflexión
si corresponde y $w(v_{m-1})\ge w(h)$.

Al empezar cada componente nueva se abre la palabra anterior y se añade
el punto de la última fila sin fusión. La primera de todas las componentes
empieza con el orden de $S$. Así se pueden concatenar todos los ciclos.
En un camino se insertan los vértices desde un extremo y no hace falta la
segunda fusión ni mover letra alguna. Un aislado entra sin fusiones.

## 5. Puntos privados

En una arista de índice $i<m-1$ con privados, haga la operación de
$v_i$ con $c_i$ en la fila del primer privado en vez de la de $v_{i+1}$.
Si hay que mover a $h$, muévalo en esa operación. Inserte después los
demás privados de esa arista y por último $v_{i+1}$, agrandando en
cada palabra el grupo ya formado por $c_i,v_i$ con el pivote de la fila
anterior. Cada corte previo se conserva o avanza en el peso de ese
pivote. Cuando el grupo contiene a $h$ o se quiere preservar una vecindad
inmediata con un color, se ordena por dentro o se agranda por el lado que
no rompa la vecindad. Esto solo se usa al abrir el grupo en la comparación
siguiente. En un camino se hace lo mismo en todas las aristas.

De las dos aristas del ciclo que llegan a $v_m$ a lo sumo una lleva
privados. En ese caso, después de $v_m$, se prolonga el grupo de esa
arista con $v_m$ y luego con cada privado a su turno. En el primer paso
el otro grupo se abre. El mismo argumento de cortes cubre esos pasos.
Quedan así todas las rectas reales en las contracciones. $\square$

## 6. Control

El [programa](control_ciclos_de_colores_libres.py) con Python 3 y aserciones
activas produce el [registro](ciclos_de_colores_libres.log). Enumera los
ciclos de tres a cinco vértices con cuatro colores disponibles, todos los
órdenes de pesos distintos en los vértices y un orden fijo de colores.
Son 30 960 casos. Se agregan 2 000 ejemplos con semilla fija, empates
permitidos y 16 364 privados en total, con ciclos hasta longitud 16. Se
verifican las particiones reales por cada pivote, todos los cortes y la
coincidencia de numeradores entre las losas y la geometría. La prueba
no depende de este control.
