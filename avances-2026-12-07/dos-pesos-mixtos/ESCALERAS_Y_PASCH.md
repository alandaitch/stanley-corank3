# Escaleras, cortes y la configuración de Pasch

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Enunciado

Tomemos una simplificación de rango tres con pesos enteros positivos arbitrarios.
Supongamos que toda recta larga tiene tres puntos y que cada punto
pertenece a lo sumo a dos rectas largas. El grafo de intersección
tiene un vértice por recta larga y una arista por par de ellas con un
punto común. Es simple y de grado máximo tres.

**Teorema candidato EYPX1.** Si el grafo de intersección admite una
coloración propia de aristas con tres colores, el vector $h$ del dual
de la expansión es una O-sucesión pura.

En particular se incluyen todos los grafos cúbicos que admiten tal
coloración, incluso con circuitos impares. Equivalentemente se puede
suponer que los puntos que participan en las ternas admiten tres colores
con los tres presentes en cada terna. Los puntos de una sola terna
reciben los colores que faltan en su vértice.

Usamos [Particiones planas](PARTICIONES_PLANAS.md), PPLX,
[Dos familias de ternas por grafos bipartitos](BIPARTITOS_Y_TERNAS.md),
BPTX, [Flujos débiles](FLUJOS_DEBILES.md), FD, y
[Redes oblicuas](REDES_OBLICUAS.md), RO.

Un árbol de esta nota es uno de PPLX2 con hojas de un solo punto.
En cada nodo las ternas que cruzan hijos deben tomar un punto de
cada uno de tres hijos y formar una anticadena en las listas expuestas.
La lista en una dirección $i$ concatena las de los hijos en el orden
$k,i,j$ para $(i,j,k)$ cíclico, omitiendo los ausentes.
Por tanto, al construir un árbol con un único lado prescrito,
podemos elegir la permutación de los hijos sobre ese lado.
Un conjunto sin ternas admite cualquier lista en un lado, por subdivisión
binaria. El árbol en sí no exige rango tres.

## 2. Operaciones con árboles y reducción

Son válidas las siguientes operaciones.

1. **Sustituir una hoja por un árbol.** Cada terna anterior que usaba
   el punto puede usar un punto cualquiera del árbol nuevo, distinto
   incluso para ternas distintas. En todos los antepasados la lista
   nueva ocupa el bloque de la hoja. Las comparaciones estrictas entre
   bloques persisten. Dos ternas incomparables mantienen dos
   comparaciones estrictas opuestas aunque un empate se rompa.
   Se agregan las ternas internas del árbol nuevo.
2. **Insertar un punto libre en una lista.** Se sustituye una hoja
   por dos hojas sin terna con el nuevo punto antes o después de ella
   en la lista prescrita. También se puede desdoblar una hoja en dos
   puntos y repartir entre ellos sus incidencias.
3. **Restringir.** Al borrar puntos se omiten sus ternas, se podan
   los hijos vacíos y se suprimen los nodos de un solo hijo.
   Las fórmulas de listas dan exactamente las listas restringidas.
   Se pueden omitir también ternas cualesquiera.

Consideremos ahora un multigrafo cúbico conexo finito sin lazos con
una coloración propia de aristas con tres colores. Marquemos algunas
aristas como **abiertas**. Cada una de ellas da dos puntos distintos,
uno en cada extremo. Cada arista restante, llamada cerrada, da un
solo punto común a sus extremos. Todas las demás etiquetas son distintas.
Se exige a lo sumo una cerrada entre dos vértices dados.
Las ternas requeridas son las tres incidencias de cada vértice,
que llamaremos su estrella.

**Lema candidato EYPX2.** Estas ternas admiten un árbol, salvo
cuando el grafo es $K_4$ con las seis aristas cerradas.

Para aplicar el lema a un grafo de intersección de grados hasta tres,
tratemos cada componente por separado. Si no es cúbica, tomemos ocho
copias indexadas por $\{0,1\}^3$. Cada vértice al que falte el color
$i$ se conecta con su copia con el bit $i$ invertido por una arista
de color $i$. El nuevo grafo es simple y cúbico. En cada componente
que contiene una copia dada los índices recorridos son los obtenidos
cambiando libremente los bits de colores ausentes en algún vértice.
Si la componente original tiene al menos tres vértices hay así seis
o más en cada nueva componente. Para dos vértices se usan dos bits
y para uno los tres. No aparece $K_4$.
Tomando todas las aristas cerradas, los puntos de una sola terna de
la copia elegida se identifican con las aristas nuevas correspondientes.
El árbol se restringe a esos puntos y a las aristas originales de
esa copia. Se omiten las demás estrellas. Si la componente ya es
cúbica, aplicamos el lema directamente o el §7 para $K_4$.
Los puntos sin ternas son libres.

## 3. El caso de tres aristas para desconectar

Probemos EYPX2 por inducción en el número de vértices.
Cada arista está en un ciclo bicolor, por lo que no hay puentes.
Empecemos con un grafo que no puede desconectarse quitando dos aristas.
Si hay paralelas, los dos extremos juntos tienen a lo sumo dos
aristas de salida. Por tanto solo hay dos vértices.
Sus estrellas usan al menos dos aristas abiertas y podemos poner
las respectivas incidencias en órdenes opuestos en dos listas.
La tercera lista es libre. Esto da una anticadena en la raíz.

Queda el caso simple. Si es $K_4$ con alguna apertura, empecemos
con una sola arista abierta. Las estrellas se escriben
$$
     (x,a,b),\quad(y,a',b'),\quad(z,a,b'),\quad(z,a',b).
$$
Con $x>z>y$, $a<a'$ y $b<b'$ son una anticadena.
Cualquier otra apertura se realiza desdoblando una hoja.
Fuera de $K_4$ basta tratar todas las aristas cerradas por la misma
razón. Para grafos bipartitos basta BPTX2.
En lo que sigue el grafo $G$ es simple, conexo y no bipartito,
sin cortes de una ni de dos aristas y distinto de $K_4$.

### Etiquetas

Sea $F$ el espacio de funciones reales sobre aristas cuya suma es
cero en cada estrella. Como en BPTX, escribimos $e\sim f$ si todas
las funciones de $F$ dan el mismo valor en ambas aristas.
Las funciones constantes por color con suma cero muestran que una
clase solo contiene un color. Una función genérica separa todas las
clases, pues hay un número finito de hiperplanos propios que evitar.
Ordenemos las tres listas de colores por valor creciente.
Dos estrellas con ternas de valores distintas son incomparables
por la igualdad de sus sumas. Los vértices con idénticas ternas
de valores se llaman gemelos.

**Cada clase de aristas tiene tamaño a lo sumo dos.**
Si $e\ne f$ y $e\sim f$, la diferencia de sus coordenadas es combinación
de las ecuaciones de estrella. Existen números $s_v$ con $s_u+s_v$
igual a $1,-1,0$ según que $uv$ sea $e,f$ u otra arista.
Como $G-e-f$ es conexo, los $s_v$ tienen todos valor absoluto
$1/2$. Sus signos cambian por todas las aristas menos $e,f$.
En presencia de $e\sim g$ para una tercera arista $g$, el producto
de las dos funciones de signos cambiaría precisamente por $f,g$.
Esto contradice la hipótesis sobre cortes.

**Dos gemelos son adyacentes.**
Si no lo fueran, fijemos sus seis aristas y proyectemos $F$ en ellas.
Esta imagen tiene dimensión dos, pues sus coordenadas son iguales
por colores, con suma cero, y admite todas las funciones constantes
por color con esa suma.

Por otra parte, la matriz de incidencia sin signos de un grafo
tiene rango igual al número de vértices menos el número de componentes
bipartitas, incluidos los aislados. En efecto, una dependencia de
filas es una función que cambia de signo en cada arista, con un
parámetro por componente bipartita.
Si $b$ es el número de componentes bipartitas después de borrar ambos
vértices gemelos, el núcleo de la proyección se identifica con el
espacio de etiquetas en ese grafo residual. Su dimensión es
$|E|-6-(|V|-2)+b$, mientras que $\dim F=|E|-|V|$.
Luego $4-b=2$ y $b=2$. Cada componente residual usa al menos tres
de las seis incidencias con los vértices borrados. Son dos componentes
bipartitas, cada una con tres incidencias.
En una de ellas, la diferencia de las cantidades de incidencias
en sus dos partes es múltiplo de tres por suma de grados.
Así, las tres están en la misma parte. Invirtiendo signos por componente
si hace falta, damos a los dos vértices borrados un mismo signo opuesto
al de los extremos residuales de las seis incidencias.
Esto haría bipartito a $G$.

### Desempates

Por tanto cada clase de gemelos no trivial es una pareja o un triángulo.
Cuatro vértices mutuamente adyacentes agotarían el grafo.
En un triángulo, para cada color hay una arista interior y otra por el
vértice opuesto que sale del triángulo. Están empatadas.
Ordenemos la de salida después de la interior en cada uno de los
tres colores. Las estrellas del triángulo son entonces incomparables.
Ninguna de estas clases dobles interviene en el desempate de dos
vértices ajenos al triángulo, pues una de sus aristas es interior.

Consideremos las clases de gemelos de dos vértices.
En cada pareja hay una arista común y dos clases dobles en los otros
colores. Debemos poner las aristas de esas dos clases en órdenes
opuestos al comparar los dos vértices.
Formemos un grafo auxiliar bipartito entre parejas y clases dobles
usadas por ellas. Cada pareja tiene grado dos. Cada clase tiene grado
a lo sumo dos, pues cada pareja usa un extremo de cada una de sus dos
aristas y las parejas son disjuntas.
Si no hay ciclos, se puede partir de un extremo de cada camino
y elegir sucesivamente comparaciones opuestas en las parejas.
Esto completa el orden de las listas y da una anticadena.

Si hay ciclo, cada clase doble del ciclo usa sus dos aristas para
unir dos parejas consecutivas por un emparejamiento perfecto.
Cada pareja usa sus dos vértices con la arista que los une y con
dos emparejamientos hacia las parejas vecinas del ciclo.
Se agotan los grados y, por conexión, se agota $G$.
Dos parejas en el ciclo darían $K_4$ por simplicidad.
Quedan las escaleras cerradas del apartado siguiente.
No se requiere que todas las comparaciones del ciclo se puedan
satisfacer con las tres listas iniciales.

## 4. Escaleras cerradas

Hay $r\ge3$ parejas numeradas de cero a $r-1$.
Escribamos $z_i$ para la arista interior de la pareja $i$.
Entre las parejas $i$ e $i+1$ hay dos aristas $A_i,B_i$ que denotamos
conjuntamente por $H_i$. Podemos numerar los vértices de cada pareja
de modo que para $1\le i<r$ sus estrellas sean
$$
          (A_{i-1},A_i,z_i),\qquad (B_{i-1},B_i,z_i).
$$
En la pareja cero quedan dos posibilidades.

* En el prisma, las estrellas son $(A_{r-1},A_0,z_0)$ y
  $(B_{r-1},B_0,z_0)$. Se tiene $r$ impar.
* En la escalera torcida son $(A_{r-1},B_0,z_0)$ y
  $(B_{r-1},A_0,z_0)$. Se tiene $r$ par.

Las paridades contrarias darían un grafo bipartito alternando los
signos en las dos cadenas y usando signos opuestos en cada pareja.

Ponemos $s=1$ para el prisma y $s=2$ para la escalera torcida.
En la raíz tomamos tres hijos.
$$
\begin{aligned}
 X&=H_0\cup\cdots\cup H_{s-1}\cup\{z_i:0<i<s\},\\
 Y&=H_s\cup\cdots\cup H_{r-1}\cup\{z_i:s<i<r\},\\
 Z&=\{z_0,z_s\}.
\end{aligned}
$$
Solo cruzan hijos las cuatro estrellas de las parejas cero y $s$.
Numeremos $X,Y,Z$ respectivamente con los índices $1,2,3$.
Las listas de esos hijos que se exponen a la raíz son respectivamente
$O_1(X),O_2(Y),O_3(Z)$.

### Construcción en $Y$

Hay un número par $L=r-s\ge2$ de grupos $H_i$ en $Y$.
Escogemos una letra $D$ de $A,B$ y llamamos $E$ a la otra.
Un hijo $I$ de $Y$ contiene todos los $D_i$ y todas las verticales
$z_i$ de $Y$. Los otros dos hijos contienen los $E_i$ separados
por paridad de $i$. Se exponen en el orden $I$, paridad de $r-1$,
paridad de $s$. En concreto, son los hijos $1,2,3$ de $Y$
en ese orden.

Dentro de $I$ tomamos tres hijos, las dos paridades de los $D_i$
y todas las verticales. En $O_2(I)$, que forma parte de la lista
$O_2(Y)$ vista desde la raíz, exponemos la paridad de $r-1$
antes de la de $s$. Por ejemplo, tomemos los hijos $1,2,3$ de $I$
como verticales, paridad de $r-1$ y paridad de $s$, respectivamente.
Por ello $D_{r-1}<D_s$ en la lista de $Y$.
También $E_{r-1}<E_s$ por el orden de los hijos de $Y$.
Los $D_i$ preceden a todos los $E_i$.

En cada hijo uniforme de una paridad las letras se ordenan por
índice decreciente, y las verticales por índice creciente.
Entonces las estrellas $(D_{i-1},D_i,z_i)$ son una anticadena en
$I$. Al crecer $i$ los dos índices de letras por paridad nunca
disminuyen y al menos uno aumenta. Las posiciones de las letras
se mueven así en sentido opuesto a las verticales.
El mismo argumento sirve para las estrellas $(E_{i-1},E_i,z_i)$ en
$Y$, pues las verticales en la lista $O_1(I)$ siguen en orden
creciente. Esto también sirve para $L=2$.
Aquí pedimos en el hijo uniforme de las verticales el mismo orden
para las comparaciones en $I$ y en $Y$. Con los índices sugeridos
se usa en ambos casos el lado uno de ese hijo. En general el mismo
orden puede pedirse incluso en dos lados distintos de un uniforme.
Nómbreselos $i,j$ en orden cíclico consecutivo. Una partición binaria
en hijos $i,j$ expone primero $i$ y después $j$ en ambos lados.
Repitamos esta partición en cada hijo según la lista deseada.

### Prisma

En $X$ ordenamos $A_0<B_0$ y en $Z$ ponemos $z_0>z_1$.
Elegimos $D=B$ en $Y$. Dentro de cada pareja de estrellas de la
raíz los órdenes de $X$ e $Y$ son opuestos.
Entre la pareja cero y la uno, el valor de $Z$ disminuye.
Si la entrada de $X$ no aumenta, la de $Y$ aumenta estrictamente.
En efecto, en la misma letra se usa $D_{r-1}<D_1$ o
$E_{r-1}<E_1$. Al pasar de $B_0$ a $A_0$ se usa $B_{r-1}<A_1$.
Esto prueba la anticadena.

### Escalera torcida

En $X$ usamos los tres hijos $H_0,H_1,\{z_1\}$, con $H_0$ antes
de $H_1$. Ordenemos $A_0<B_0$ y $A_1>B_1$, lo que resuelve las dos
estrellas interiores de $X$. Se piden esos órdenes en los lados
que miran hacia el centro de $X$ y también en los que participan
en $O_1(X)$. Sirve la misma subdivisión binaria en dos lados
del caso de las verticales. En concreto $H_0,H_1,\{z_1\}$ pueden
numerarse $3,1,2$ en ese orden. En $Y$ elegimos $D=A$.
En la pareja cero las dos entradas de $Y$ están invertidas respecto
de $X$ por el cruce de las letras. En la pareja dos se invierten
por el orden de $H_1$. Entre parejas el orden de $X$ es estricto
y usamos el opuesto $z_0>z_2$ en $Z$.

Así se termina el caso sin cortes de dos aristas.

## 5. Los cortes de dos aristas

Sea ahora $S$ un lado con el mínimo número de vértices entre todos
los lados de cortes de dos aristas del multigrafo de EYPX2.
Llamemos $R$ al resto. Cada lado es conexo, ya que cada componente
necesitaría al menos dos aristas de salida.
En cada lado los extremos de las dos aristas del corte son distintos.
Si coincidieran, la tercera arista del vértice común sería un puente.
Un lado de un solo vértice está excluido por los grados y la ausencia
de lazos.

Las dos aristas del corte tienen el mismo color.
En efecto, la cantidad de aristas de cada color que sale de $S$
tiene la paridad de $|S|$, pues cada vértice usa ese color una vez.
El total es dos. Cerremos cada lado añadiendo una arista virtual de
ese color entre los dos extremos. Ambos grafos siguen siendo cúbicos
con coloración propia y sin lazos.

El cierre de $S$ no tiene corte de dos aristas.
De existir, elegiríamos un lado propio de ese corte que contenga
a lo sumo un extremo de la arista virtual. Su corte en el grafo
original también tendría tamaño dos, en contra de la minimalidad.
Así, el cierre es simple o tiene dos vértices.

En el cierre de $R$ marquemos la virtual como abierta y conservemos
las marcas de las aristas internas de $R$. Se admite la inducción,
pues no se ha creado ninguna pareja con dos cerradas y hay al menos
una apertura. Al obtener el árbol etiquetemos los dos puntos de la
virtual conforme a las incidencias originales en $R$.
Llamemos $x,y$ a los puntos del corte vistos desde $S$.
Si una arista de corte estaba cerrada, su punto ya está en el árbol
de $R$. Si estaba abierta, agreguemos libremente el punto del extremo
de $S$. En cualquier caso ya están $x,y$ en ese árbol.

* Si el cierre de $S$ es simple y no es $K_4$ sin aperturas al dejar
  la virtual cerrada, usemos el árbol de su cierre con esa virtual
  cerrada. Sustituyamos la hoja virtual por el árbol de $R$ con sus
  puntos agregados. Las dos estrellas que usaban la hoja pasan a
  usar respectivamente $x$ e $y$. Vale la operación del §2.
* Si el cierre es $K_4$ sin otras aperturas, usemos la descripción
  del §3 para la virtual abierta. El árbol de $R$ ocupa un hijo
  de la raíz. Según el orden de $x,y$ en el lado expuesto, intercambiemos
  sus nombres y simultáneamente los pares $a,a'$ y $b,b'$ si hace falta.
  Insertemos el punto de $S$ llamado $z$ entre ambos.
  En los otros dos hijos elegimos $a<a'$ y $b<b'$. Se aplica el
  desempate $x>z>y$.
* Si $S$ consta de dos vértices, sus dos aristas internas son
  paralelas y al menos una está abierta. El árbol de $R$ vuelve
  a ocupar el primer hijo. En cada uno de los otros dos ponemos
  los puntos de una arista interna. En una abierta elegimos el
  orden de sus dos incidencias opuesto al de $x,y$.
  Las dos ternas de la raíz son incomparables.

Esto prueba EYPX2. $\square$

## 6. Uniones por discos con listas de borde

Permitamos en una hoja de PPLX2 una geometría que ya tenga una partición
de su triángulo en polígonos convexos enteros con el perfil de RO,
§1, correcto. El perfil suma los símbolos de las masas de las caras y
resta los de las aristas internas, subdivididas en cada vértice.
En cada lado se debe disponer de una lista admisible en el sentido
de PPLX, §4. Es decir, los vértices del lado son cortes de la lista
de pesos de los puntos. Se permiten cortes adicionales sin vértice.
Esto incluye una hoja de un punto, con su triángulo entero de una cara.

El argumento de PPLX sigue dando una partición de perfil correcto
en cada nodo. Para comprobarlo coloquemos los discos en las esquinas
y usemos el polígono central de PPLX con los órdenes expuestos.
Dentro de cada esquina las aristas internas conservan todas sus
subdivisiones. El centro es una partición cara a cara en
paralelogramos y hexágonos. Cada lado superior de sus piezas da
una arista interna del nuevo disco, sin subdivisiones. En el contacto
con la esquina esto se debe a la admisibilidad. En el borde exterior
del triángulo grande solo hay lados inferiores.
Cada arista interna fuera de los interiores de las esquinas se
cuenta así exactamente una vez, pues un lado inferior interior del
centro tiene al otro lado uno superior.
En consecuencia el término neto que aporta cada pieza central es
$[a+b]-[a]-[b]$ o $[a+b+c]-[a]-[b]-[c]$, como en PPLX, §2.
Las masas y las longitudes se conservan bajo traslación al triángulo
mayor por la definición de RO. Los vértices que se añaden en los
lados de las esquinas no cambian su perfil interno.

Esto prueba la igualdad de perfiles y la regla de listas sigue
siendo la misma. Al llegar al triángulo total de rango tres se usa
RO, §1. Para unir componentes sin ternas entre ellas basta emplear
nodos de dos hijos, sin imponer orden particular a los hijos.

## 7. La configuración de Pasch

La excepción de EYPX2 es genuina para árboles con hojas individuales.
En el primer nodo con ramas, asignemos los tres residuos módulo tres
a los hijos. En cada estrella la suma de los tres residuos es cero
porque es interna a un hijo o transversal.
En $K_4$ las aristas opuestas tienen entonces el mismo residuo.
En efecto, sumemos las ecuaciones en dos vértices y restemos las
de los otros dos. Queda dos veces la diferencia de las opuestas.
Si no todos los residuos coinciden, los tres pares de opuestas
tienen colores distintos. Las cuatro estrellas deben ser transversales
y formar una anticadena en tres listas de dos puntos.
Esto es imposible. En el cubo binario las cuatro estrellas forman
una de las dos clases de paridad y por tanto incluyen el mínimo
o el máximo, cualquiera que sea el orden en cada lista.

Sin embargo la geometría de Pasch sirve como hoja del §6.
Escribamos las estrellas como
$$
        xyz,\quad x'y'z,\quad x'yz',\quad xy'z'.
$$
Denotemos los pesos por las mismas letras. Intercambiando $x,y$
y simultáneamente $x',y'$ si hace falta, se cumple $y'\ge x'$.
Apliquemos FD, §7, en orden de inserción $x,y,z,x',y',z'$.
Las dos primeras filas, de centros $y,z$, tienen un solo rayo.
En las otras tres usemos las palabras de rayos
$$
     x\mid z\mid y,\qquad
     x\mid zx'\mid y,\qquad
     xy'\mid z\mid x'y .
$$
De una de estas palabras a la siguiente emparejemos los cortes
internos por su posición. Los desplazamientos son $0,x'$ en la
primera transición y $y',y'-x'$ en la segunda.
Están entre cero y el peso del centro anterior, como requiere FD.
Los extremos se envían a los extremos.
El grafo tiene por tanto el perfil correcto y admite los tres repartos.

Cada salida tiene peso de una suma de grupos disjuntos de puntos
que, por cada color, cubren todos los puntos una vez.
En los dos flancos se toma primero el grupo $xy$ y luego los centros
siguientes. En el último lado se toman los rayos finales y se agrega
el centro al rayo extremo. Las contracciones de FD, §§3 y 4, conservan
los pesos y el orden de estas salidas. El disco geométrico obtenido
por [Flujos de caras](FLUJOS_DE_CARAS.md) tiene por ello las tres
listas admisibles, refinando cada grupo en cualquier orden.
La misma observación sirve con cualquier pila del §7 de FD.

Ahora usamos el §6 para unir las componentes obtenidas por EYPX2,
las de Pasch y los puntos libres. Así se prueba EYPX1. $\square$

La hipótesis de coloración en EYPX1 no cubre todos los grafos de grado
máximo tres. Además la prueba no permite en general que un mismo
punto se repita en tres o más ternas.

## 8. Control auxiliar

El [programa](escaleras_y_pasch.py) construye árboles para grafos
de prueba. Fija la unión de dos colores en ciclos de tamaños
$(4)$, $(6)$, $(8)$, $(4,4)$, $(10)$ o $(4,6)$. Ensaya todos los
emparejamientos del tercer color que dan un grafo conexo simple.
Toma una elección de aperturas por índices de arista y también
el grafo sin aperturas salvo en el caso excepcional.
Agrega multigrafos con pares de paralelas.

La separación en clases se calcula mediante eliminación racional.
Se prueban los órdenes de desempate, y si no se encuentran listas
se construye la escalera. Para cada árbol se reconstruyen los tres
órdenes de cada nodo desde las hojas y se prueban todas sus
comparaciones obligatorias. Hubo 1 306 árboles comprobados.
Se ensayaron también las escaleras de 3 a 50 parejas directamente,
incluyendo las dos paridades. Para Pasch se comprobaron los
desplazamientos y el perfil de las filas en las 2 560 asignaciones
de pesos del uno al cuatro con $y'\ge x'$.
No hubo discrepancias. La prueba a mano no depende de estos ensayos.

El [registro](escaleras_y_pasch.log) se reproduce desde la carpeta
de la nota con Python 3.10 o posterior y las aserciones activas.

~~~sh
python3 -B escaleras_y_pasch.py | diff - escaleras_y_pasch.log
~~~
