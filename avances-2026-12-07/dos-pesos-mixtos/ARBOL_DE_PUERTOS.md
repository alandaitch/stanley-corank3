# Reconstrucción de un árbol de flujos a partir de sus puertos

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Qué se deja libre

Usamos [Flujos de caras](FLUJOS_DE_CARAS.md), FC,
[Flujos débiles](FLUJOS_DEBILES.md), FD, y
[Arcos saturados](ARCOS_SATURADOS.md).
El grafo es el dual. Un nodo corresponde a una cara del disco de FC.
Las aristas a $*$ son las salidas.
El perfil cuenta las masas de los nodos menos los pesos de las aristas
internas por sus monomios, sin incluir las salidas.

Consideremos un grafo plano conexo con un nodo señalado $O$ distinto de
$*$. Se permiten lazos únicamente en $O$.
Fijemos las ternas de reparto no negativas y enteras en las incidencias,
incluidas las de $O$. En una arista interna de peso $d>0$ las dos
ternas suman $d\mathbf1$, donde $\mathbf1=(1,1,1)$.
Cada una tiene mínimo cero y máximo $d$.
Una salida de color $i$ y peso $d>0$ da la terna $d e_i$ a su nodo.
Las salidas alrededor de $*$ están en tres arcos de colores $1,2,3$
en sentido horario y de suma $n$ por arco.
En cada nodo, salvo $O$, se pide el balance de FC con una masa positiva
y la desigualdad estricta $d<M$ para las internas.

Un **puerto de la región** es una incidencia en $O$.
Usamos todas las apariciones, incluidas las dos de cada lazo.
Escribamos la lista de ternas en orden antihorario en $O$ como
$q_1,\ldots,q_m$. Se cumple $\sum q_i=S\mathbf1$ para cierto $S$
por balance fuera de $O$. Admitimos $m\ge3$.

Sustituyamos $O$ dentro de un disco pequeño por cualquier árbol plano
que se conecte a esos puertos en ese orden.
Podemos elegir la topología del árbol, sus masas, los pesos de sus
aristas y los tres repartos internos.
El grafo completo debe ser un certificado estricto de FC con el
perfil prescrito. Por tanto el perfil pedido debe tener momentos
$n$ y $n^2$. Se conservan las ternas externas, sin agrupar puertos.
El árbol puede tener un solo nodo.

**Teorema candidato ADPX1.** Fijados los datos externos, toda solución
da los mismos sitios y el mismo perfil. Se puede decidir si existe
una solución y reconstruir un árbol en $O(m^3)$ operaciones,
además de leer los datos externos y comparar los perfiles.
Se cuentan operaciones aritméticas, de comparación y de manejo
de índices. El algoritmo no enumera los árboles.

La afirmación incluye el siguiente principio de cambio de topología.
Para el perfil que da una solución sirven todos los árboles que pasan
las pruebas locales del §2. Incluso se pueden usar árboles distintos
para diferentes pesos. El §4 describe las regiones en que las pruebas
permanecen constantes.

## 2. Las dos pruebas locales

Para $I$ un intervalo de puertos sea
$$
       Q_I=\sum_{i\in I}q_i,\qquad
       l_I=\min Q_I,\qquad m_I=\max Q_I,\qquad d_I=m_I-l_I .
$$
Los extremos se toman sobre las tres coordenadas.

### El peso no se elige

Cada arista del árbol separa dos intervalos complementarios de puertos.
En efecto, al engrosar el árbol se obtiene un disco. Al cortar la
banda de una arista se obtienen otros dos discos y cada uno toma un
tramo del contorno original. En una solución estricta no hay ramas
sin puertos, por la exigencia de al menos tres incidencias por nodo
de FD, §4.

Sea $I$ el tramo de una de las dos partes.
La suma de todos los balances de esa parte muestra que el envío
hacia ella a través de la arista, sumado a $Q_I$, es constante
en los tres colores. Su mínimo debe ser cero y su máximo debe ser
el peso de la arista por FD, §§2 y 4. Por tanto los envíos son
$$
             m_I\mathbf1-Q_I\quad\text{hacia la parte de }I,
             \qquad Q_I-l_I\mathbf1\quad\text{hacia la otra}.
                                                               \tag{1}
$$
El peso es $d_I$ y debe ser positivo.
La regla es simétrica porque $Q_{I^c}=S\mathbf1-Q_I$.

A la inversa, usemos (1) en todas las aristas de un árbol propuesto.
En cada nodo la suma de las ternas queda automáticamente constante.
En efecto, las ramas que parten del nodo, contando sus puertos propios
como ramas de una sola aparición, reparten la lista de puertos.
Cada rama aporta $Q_I-l_I\mathbf1$, también en los puertos propios
porque $\min q_i=0$. Por tanto la masa del nodo es
$$
                           M=S-\sum_I l_I .                         \tag{2}
$$
La suma recorre las ramas incidentes a ese nodo.

### Pruebas mediante soportes

En cada nodo, incluidos los exteriores al árbol pero sin incluir a
$*$, exijamos lo siguiente.

1. Cada color aparece con valor positivo. Si solo aparece en una
   incidencia, esa incidencia es una salida.
2. Para cualesquiera tres posiciones distintas en orden cíclico
   antihorario, elegir tres colores distintos con valor positivo en
   ellas nunca da el orden cíclico inverso a $1,2,3$.

El primer punto equivale, bajo balance, a masa positiva y desigualdades
estrictas en las internas. Implica al menos tres incidencias, pues con
dos habría dos ternas de soporte propio que tendrían que cubrir los
tres colores y todo color exclusivo de una posición la obligaría a
ser una salida unitaria en soporte.
El segundo punto es la igualdad en la fórmula del signo de FC, §3.

Ambos puntos son necesarios por FC y FD.
También bastan para los momentos.
El balance de un color da el primer momento.
Para el segundo usamos el argumento de área de FD, §2.
El mínimo cero en cada incidencia elimina el producto de tres
coordenadas. En una arista de peso $d$ las ternas tienen la forma
$(d,z,0)$ y $(0,d-z,d)$ tras permutar los colores.
Los dos costes suman $d^2$. Las salidas tienen coste cero.
El segundo punto da igualdad en la cota de área de cada nodo.
Por cancelación de lados se obtiene
$$
                 \sum_F M_F^2-\sum_{e\text{ interna}}d_e^2=n^2.
$$
Los tres repartos ya construidos dan los cortes. Por FD, §§3 y 4,
no puede quedar un lazo y se obtiene el disco de FC.
Esto justifica que el algoritmo no tenga que recordar las parejas
de puertos de un lazo para prohibir que terminen en el mismo nodo.

## 3. Unicidad del perfil y algoritmo

### Las regiones del grafo no cambian

Contraer las aristas del árbol conserva las regiones del grafo
esférico y da exactamente el grafo exterior con $O$.
Se puede contraer una arista no lazo por vez, conservando las rotaciones
inducidas. La región a cada lado de una incidencia exterior y las
regiones incidentes a $*$ quedan determinadas por el grafo contraído.

Las posiciones del disco de FC corresponden a estas regiones.
A través de cada arista exterior al árbol las diferencias de posiciones
vienen dadas por $u(q)=(q_3-q_1,q_1-q_2)$, con la convención de FC.
Ya en el grafo contraído estos datos determinan las posiciones salvo
una traslación porque el dual es conexo. La traslación se fija en
una esquina del triángulo de borde.
Así todas las reconstrucciones que pasan el §2 tienen los mismos
sitios, correspondientes a las regiones no incidentes a $*$.
Por [Redes oblicuas](REDES_OBLICUAS.md), §1, dan el mismo perfil.
No se usa solo la igualdad de los dos momentos para deducir la
igualdad de perfiles.

### Recurrencia por intervalos

Cortemos la palabra entre las posiciones $m$ y uno.
Se puede tomar como raíz el nodo en la esquina correspondiente del
árbol engrosado. Para cada hijo, el intervalo visto al bajar hacia él
no envuelve el corte. Las ramas en cada nodo aparecen en el orden
de sus intervalos. Recíprocamente, las particiones en intervalos
consecutivos en todos los nodos construyen un árbol plano con esa
lista de puertos. Se dibujan las ramas en sectores separados.

Para una sola posición la rama es el puerto original, con el tipo
de arista original. Para un intervalo $I$ de dos o más posiciones,
distinto de toda la palabra, la rama debe tener $d_I>0$.
En su primer nodo se usa una partición de $I$ en al menos dos
ramas ya admitidas. A la lista de aportes de esas ramas se añade
el aporte $m_I\mathbf1-Q_I$ de la arista hacia el padre.
Probamos el nodo por los dos puntos del §2.
Si pasa, el aporte de esta nueva rama a su padre será
$Q_I-l_I\mathbf1$. En la raíz se usa la palabra entera con al
menos tres ramas y sin aporte de padre.
Estas reglas son necesarias y suficientes por el §2.

El estado de una lista parcial contiene solo una cantidad acotada de
datos. Para cada color guardamos si no apareció, si apareció una vez
indicando el tipo de arista, o si ya apareció dos veces o más.
Guardamos las parejas ordenadas de colores distintos que aparecieron
en dos posiciones en ese orden. Al leer una posición nueva rechazamos
si completa con alguna pareja una terna negativa. Después actualizamos
las parejas con las apariciones anteriores y finalmente las apariciones.
Así nunca se usan dos veces los colores de una sola posición.
Contamos también la cantidad de ramas hasta tres.
La prueba lineal de ternas sirve para el orden cíclico porque el signo
no cambia por rotación de una terna.

Para cada extremo izquierdo $a$ y derecho $b$ guardamos los estados
posibles de particiones parciales de $[a,b]$, sin el padre.
Procesamos $a$ en orden decreciente y $b$ en orden creciente.
En una lista de al menos dos ramas se ensayan la última rama
$[j+1,b]$ y una lista ya calculada de $[a,j]$, con $a\le j<b$.
La última rama ya se conoce porque su inicio es mayor que $a$.
Probamos ahora el cierre del nodo con su padre o el de la raíz.
Solo después de resolver el intervalo permitimos incluir su estado
de una única rama para listas mayores. Las listas de una sola posición
se inicializan con su puerto.

Hay $O(m^2)$ intervalos, un número absoluto de estados por intervalo
y $O(m)$ cortes por intervalo. Las ternas se calculan en tiempo
constante por sumas de prefijos. Basta retener un predecesor por
estado porque las otras ramas solo consultan el aporte y el tipo de
incidencia. Al terminar, reconstruimos un árbol, calculamos su perfil
y lo comparamos con el exigido. Si difiere, ninguna otra reconstrucción
sirve por la primera parte de este apartado. Esto demuestra ADPX1.
$\square$

## 4. Regiones de pesos

Supongamos que los datos exteriores y las ternas en los puertos
son formas lineales de unos parámetros. Trabajemos donde valen
los balances y las condiciones exteriores del §1 y del §2.
Para cada intervalo lineal $I$ fijemos los signos, incluidos los ceros,
de las tres diferencias de coordenadas de $Q_I$.
Fijemos también los tipos de arista y los soportes externos.

**Corolario candidato ADPX2.** En esa región el conjunto de árboles
que pasan las pruebas locales es constante. Cada árbol de ese conjunto
tiene masas y pesos lineales en la región. Para comprobar que sirve
con un perfil prescrito por formas lineales basta una muestra donde
formas diferentes sobre la región tengan valores distintos.
Se comparan las formas del perfil prescrito y las de un solo árbol
reconstruido, incluidas sus cancelaciones.

En efecto, las pruebas del §2 solo usan los extremos y los empates de
cada terna $Q_I$, además de los datos fijos. Las fórmulas (1) y (2)
son lineales una vez elegidos los extremos. En la muestra, la igualdad
de perfiles implica igualdad de multiplicidades netas por forma lineal
restringida a la región. Entonces la igualdad persiste en toda ella.
La afirmación para datos reales puede leerse mediante medidas discretas
en los valores de las formas. Para justificar la unicidad del perfil
en ese caso, aproximemos los datos externos reales por datos externos
racionales, sin exigir que estos últimos provengan de los parámetros.
Conservar los balances, los tipos, los soportes y los signos indicados
solo requiere ecuaciones e inecuaciones estrictas con coeficientes
racionales, tras fijar los extremos de las ternas externas.
En ese espacio racional las aproximaciones existen, por eliminación
lineal y apertura relativa. Ambos árboles que se comparan siguen
pasando las pruebas. Se dilata a enteros, se aplica ADPX1 y se deshace
la dilatación. Al pasar al límite, las dos medidas discretas todavía
coinciden porque todas las masas y pesos convergen.

En la clausura de la región se conservan los repartos no negativos
y las incidencias débiles. Si al especializar los datos son enteros,
$n>0$ y el perfil prescrito sigue siendo el pedido al omitir los pesos
cero, se aplica FD. En una región vecina se vuelven a evaluar las
pruebas con los nuevos signos. No se afirma que una región deba tener
árbol porque una vecina lo tenga. Tampoco se fija una única palabra
exterior para todas las geometrías. $\square$

## 5. Un orden de puertos para la búsqueda general

Sea $h$ la cantidad de maximales pedida. En el perfil de Stanley
positivo menos negativo es $1-h$ al evaluar en uno.

**Corolario candidato ADPX3.** Basta buscar las siguientes palabras
para ADPX1. Se usa un nodo $O$ y el vértice exterior $*$.

1. Se dibujan las salidas de $O$ a $*$ en los tres arcos, con pesos
   positivos enteros de suma $n$ por arco. Pueden elegirse todas de
   peso uno.
2. Entre salidas consecutivas del segundo color se admiten parejas de
   puertos de lazos de $O$. Cada pareja está en un mismo hueco entre
   salidas de ese color. No se alternan los extremos de dos parejas.
   En total hay $h$ parejas.
3. En el orden de lectura desde la primera hasta la última salida
   del segundo color, las dos ternas de una pareja son
   $(0,r,d)$ y $(d,d-r,0)$, con $1\le d<n$, $0\le r\le d$ enteros.

El sentido de lectura en $O$ es el antihorario de FC.
Para cada palabra probamos ADPX1 incluyendo en el perfil las
aristas correspondientes a los lazos. Existe un certificado si y
solo si alguna palabra sirve.

La suficiencia sigue de ADPX1. Para la necesidad partamos de un disco
estricto por FC, §§1 y 5. Por Redes oblicuas, §1, desde cada sitio hay una arista
que disminuye la primera coordenada sin disminuir las otras.
Elijamos una por sitio. Esas aristas forman un bosque dirigido hacia
los vértices del lado $x_1=0$, que corresponde al segundo color.
En efecto, el descenso estricto evita ciclos y cada sitio tiene una
sola salida elegida. Como sus otras dos coordenadas son positivas y
no disminuyen, se alcanza el interior relativo de ese lado.
Cada componente del bosque tiene una sola raíz en el borde.

El borde junto con el bosque no divide el interior del triángulo
en varias regiones. Esto se ve añadiendo las aristas del bosque
desde sus raíces hacia los sitios, una hoja por vez.
Por tanto en el grafo dual de las caras interiores las aristas no
elegidas conectan todos los nodos. Quedan exactamente tantas como
nodos menos uno por Euler, ya que se eligieron $h$ aristas.
Constituyen el árbol que vamos a contraer en el dual.

La contracción deja una palabra como la descrita. El recorrido de
la única región interior del borde con su bosque visita cada rama
desde su raíz y regresa por ella antes de continuar el borde.
Esto explica la posición y el anidamiento de las parejas.
En el viaje desde la raíz se incrementa la primera coordenada en $d$
y se reduce la segunda en $r$ y la tercera en $d-r$.
Por $u(q)=(q_3-q_1,q_1-q_2)$ y el mínimo cero se obtiene
$q=(0,r,d)$. El regreso usa la terna complementaria.
Cada $d<n$ porque la arista tiene un extremo interior.
Si se desea se subdividen las salidas en unidades sin cambiar los
pesos internos ni las masas. Esto prueba ADPX3. $\square$

Se puede descartar una palabra si el recorrido de posiciones desde
$(n,0)$ sale del triángulo o si al abrir parejas no se obtienen
$h$ sitios interiores distintos. En efecto, esas posiciones se
conservan en toda reconstrucción válida.
El criterio deja abierta la elección de la palabra. En particular,
no da una cota polinómica para la búsqueda completa.

## 6. Un límite a las correcciones locales

Consideremos un reemplazo en una región conexa sin alterar el perfil
de la región ni los repartos exteriores.
Si el perfil neto de la región vale uno al evaluar en uno, el grafo
interno de cualquier reemplazo estricto conexo es un árbol.

Se pueden exigir grupos de puertos que permanezcan juntos en un mismo
nodo, aunque dos grupos puedan coincidir. Llamemos $B_i$ a la suma de
las ternas del grupo $i$. Por (1), todo peso de arista del reemplazo
es la diferencia entre el máximo y el mínimo de una subsuma de los
$B_i$. En particular, un coeficiente negativo del perfil en un grado
ausente de esa lista impide toda corrección de este tipo, aunque se
admitan cancelaciones nuevas y se puedan cambiar las masas.
En el caso de tres grupos basta mirar las tres diferencias individuales,
porque las subsumas de dos son complementarias.

### Una ventana que salta por encima del intervalo

En una fila de FD, §7, sean $A,B$ dos nodos contiguos unidos por una
arista de peso $u$. Sea $C$ un nodo de la fila siguiente con un
enlace de peso $g$ hacia $A$.
Congelamos lo demás, agrupando las incidencias exteriores por cada
uno de estos tres nodos. En particular suponemos que el parche consta
de esos tres nodos y las dos aristas indicadas.
Supongamos que el desplazamiento $\delta$ del corte cumple
$$
                        u<\delta<g .
$$
El enlace entero a $A$ deja el desplazamiento por encima de $u$
y moverlo a $B$ lo dejaría negativo.

Escribamos $M_A,M_B,M_C$ para las masas originales.
Las demandas que faltaría cubrir en el parche, calculadas con las
fórmulas de filas y manteniendo los repartos de las otras incidencias,
son
$$
 A:(u,g+u-\delta,0),\qquad
 B:(0,\delta,u),\qquad C:(g,0,g).
$$
En efecto, el enlace aportaría $(0,g,0)$ a $A$ y $(g,0,g)$ a $C$.
Se agrega formalmente el reparto de la arista de fila, incluso con
una entrada negativa en ella. Solo usamos la suma para calcular las
ternas exteriores por diferencia con las masas.

Las tres diferencias de extremos de las ternas exteriores son
$g+u-\delta,\delta,g$, todas mayores que $u$.
Si las ternas exteriores son no negativas, cada masa original es
también mayor que $u$ por las demandas anteriores.
El perfil que se quiere conservar en la región es
$$
                 t^{M_A}+t^{M_B}+t^{M_C}-t^u-t^g .
$$
Su coeficiente en grado $u$ es $-1$. Por lo tanto no existe reemplazo
estricto con los tres grupos conservados. Ni siquiera hace falta
suponer conexidad si el grafo completo es conexo y cada componente
del parche tiene algún grupo. En efecto, por balance la suma de las
ternas exteriores de una componente debe ser constante en los tres
colores, y ninguna subsuma propia no vacía lo es.

El mismo impedimento vale si solo se relajan las desigualdades en
las incidencias internas al parche y se preservan los grupos.
Se omiten las aristas de peso cero y los nodos de masa cero.
Cada componente restante sin incidencias exteriores tiene perfil nulo
por FD, §3. Las demás forman una sola componente por el argumento de
balance. Se contraen las igualdades internas usando FD, §3, sin
separar los grupos. Se vuelve al caso estricto.
Un cambio que involucre más nodos o permita otras ternas exteriores
no queda excluido.

## 7. Control auxiliar

El [programa](arbol_de_puertos.py) ensaya palabras cortas por la
recurrencia de intervalos y por enumeración de las particiones.
También comprueba los perfiles que se obtienen por los sitios y
las tres diferencias de la ventana del §6.
El [registro](arbol_de_puertos.log) se reproduce desde la carpeta
de la nota con Python 3.10 o posterior y las aserciones activas.

~~~sh
python3 -B arbol_de_puertos.py | diff - arbol_de_puertos.log
~~~
