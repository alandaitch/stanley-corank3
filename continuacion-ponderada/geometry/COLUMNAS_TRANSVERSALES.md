# Un centro de multiplicidad arbitraria en todo diseño transversal

Un $TD(s,g)$ tiene $s$ grupos de $g$ puntos.
Sus bloques tienen un punto por grupo.
Toda pareja de puntos en grupos distintos pertenece a un único bloque.
Añadamos un punto $p$, con una recta por cada grupo.
Estas rectas contienen $p$ y todo el grupo correspondiente.
Los bloques son exactamente las rectas exteriores.
Hay $g^2$ bloques, por las parejas de dos grupos fijos.

**Teorema.** En esta geometría, $p$ admite cualquier multiplicidad positiva.
Los puntos exteriores pueden tener cualquier multiplicidad positiva común.

**Un lema de matrices.** Para $g≥a≥1$ existe una matriz simétrica entera no negativa $A$ satisfaciendo
$$\sum_{j=1}^a jA_{ij}=g\qquad(1≤i≤a).$$

**Demostración.** Inducimos en $a$ y, para $a$ fijo, en $g$.
Con $a=0$, la matriz vacía sirve para cualquier ancho.
Si $g≥2a$, sumamos las soluciones correspondientes a $a$ y $g-a$ como anchos.
Ambos son menores que $g$ y alcanzan $a$.

Supongamos $a≤g<2a$.
Para cada índice $i≤a$ con $1≤g-i≤a$, usamos una copia de $i$ y otra de $g-i$.
Esto incrementa $A_{ii}$ y $A_{i,g-i}$ una unidad.
El incremento diagonal es doble cuando $i=g-i$.
El índice complementario realiza el incremento transpuesto, por lo que se conserva la simetría.
Si $i=g$, ponemos una sola copia en $A_{ii}$.
Estas filas suman $g$ tras ponderar.
Sólo quedan los índices $1,\ldots,\max(0,g-a-1)$.
Forman un bloque inicial independiente de tamaño menor que $a$.
Lo completamos por inducción con el mismo ancho $g$. $\square$

**Construcción de la pared.** Trabajemos primero con exteriores unitarios.
Si $g=1$, todos los exteriores son colineales y sirve el producto con $p$.
Para $g>1$, un punto exterior pertenece a $g$ bloques.
En efecto, sus parejas con cualquier otro grupo determinan esos $g$ bloques.
Fijemos un bloque $L$.
Otros $s(g-1)$ bloques lo tocan, sin repeticiones por unicidad de parejas.
Así $s(g-1)≤g^2-1$ y $a=s-1≤g$.

La escalera de la contracción por $p$ contiene $a$ franjas verticales.
Todas tienen ancho $g$ y sus alturas son $g,2g,\ldots,ag$.
Usamos la matriz anterior.
En la franja de altura $ig$, elegimos una composición con $A_{ij}$ partes de longitud $j$.
Marca su columna final en cada parte, sobre toda la altura de esa franja.
Queda marcada también cada esquina de la escalera.
La distancia dirigida hasta una marca es la distancia a la próxima columna marcada.
En efecto, subir preserva la abscisa y las posiciones de las marcas dentro de esa franja.
Salir horizontalmente exige atravesar su última columna, ya marcada.
Así, cada parte $j$ aporta $ig$ copias de cada distancia desde cero hasta $j-1$.

Por simetría, $\sum_i iA_{ij}=g$ para todo $j$.
Las partes de longitud $j$ aportan entonces $g^2$ copias de cada distancia $0,\ldots,j-1$.
Sumando sobre $j$, la distancia $d$ ocurre $g^2(s-1-d)^+$ veces.
Es precisamente el perfil de las $g^2$ rectas exteriores de longitud $s$.
El [lema de marcas](../raiz/MARCAS.md) entrega la afirmación para $p$.
Su dilatación permite también cualquier multiplicidad exterior común. $\square$

## Una geometría exterior con rectas de longitudes distintas

**Teorema.** Sea $Q$ cualquier espacio lineal sobre $h≥2$ puntos.
Reemplacemos cada punto por un grupo de $g$ puntos.
Añadamos un centro común $p$ para esos grupos.
Para cada recta macroscópica $L$, elijamos sobre sus grupos un diseño $TD(|L|,g)$.
Siempre que estos diseños existan y $g≥h-1$, el centro admite multiplicidad arbitraria.
Los exteriores admiten cualquier multiplicidad común.

**Demostración.** Los diseños cubren cada pareja entre grupos distintos exactamente una vez.
Cada pareja dentro de un grupo pertenece a su recta por $p$.
Así las incidencias definen un espacio lineal auténtico.

Numeremos los puntos macroscópicos $0,\ldots,h-1$.
Para $t≥1$, sea $D_{tj}$ el número de sus rectas con exactamente $j≥1$ puntos anteriores a $t$,
contando solamente las rectas incidentes en $t$.
Las rectas por $t$ particionan sus $t$ puntos anteriores.
Por tanto, $\sum_j jD_{tj}=t$.
Una recta con $m$ puntos aporta exactamente una entrada para cada $j=1,\ldots,m-1$.
Luego $\sum_t D_{tj}=b_j$, donde $b_j$ cuenta las rectas macroscópicas de longitud superior a $j$.

Tomemos la matriz simétrica $A$ del lema, con $a=h-1$.
La matriz $V=AD$ indica las nuevas composiciones de las franjas.
El total del ancho en su fila $i$ satisface
$$\sum_j jV_{ij}=\sum_t A_{it}\sum_jjD_{tj}=\sum_t tA_{it}=g.$$
Para cada longitud $j$, su contribución total es
$$g\sum_i iV_{ij}=g\sum_t\left(\sum_i i A_{it}\right)D_{tj}=g^2b_j.$$
Cada recta macroscópica produce $g^2$ exteriores, con su misma longitud.
Por lo tanto, el perfil obtenido es exactamente el requerido.
Volvemos a usar las columnas marcadas y el lema de marcas. $\square$

**Controles.** `columnas_transversales.py` construyó 3.871 matrices y 53 diseños auténticos.
Reconstruyó los vecinos y las distancias globales para sus 3.786.176 celdas.
`inflacion_por_columnas.py` comprueba la extensión usando rectas macroscópicas de tamaños variables.

## Recortar las partes por dominación acumulada

Abreviemos $b_j=\#\{L:|L|>j\}$ para las rectas exteriores del espacio verdadero.
Su perfil de distancias pide $b_j$ intervalos horizontales de cada longitud $j$.
En efecto, una recta de longitud $l$ aporta una copia de cada longitud $1,\ldots,l-1$.

**Lema.** Cada copia de una parte de longitud $j$ admite una reducción independiente.
Podemos conservar una parte $t≤j$ y sustituir las $j-t$ posiciones restantes por unidades.

**Prueba.** Consideremos un intervalo horizontal fijo, repetido en toda una franja vertical.
Ordenemos sus nuevos tamaños de abajo hacia arriba, en orden creciente.
En cada fila ponemos la parte de tamaño $t$ al extremo derecho.
El tramo izquierdo se marca completamente.
Por tanto, cada marca superior de ese intervalo ya existía debajo, con igual abscisa.
Un movimiento vertical no alcanza nunca una marca más rápidamente.
Tampoco sirve salir horizontalmente, pues el extremo derecho del intervalo sigue marcado.
Las distintas reducciones no se interfieren. $\square$

**Teorema.** Supongamos que existen $r≥3$ rayos con al menos $d≥r-1$ puntos cada uno.
Permitimos otros rayos de cualquier tamaño.
Pedimos que todas las exteriores tengan longitud hasta $r$ y que
$$\sum_{L\text{ exterior}} (|L|-2)≤d^2(r-2).$$
Entonces el centro admite multiplicidad cualquiera y los exteriores cualquier multiplicidad positiva común.

**Prueba.** Coloquemos primero esos $r$ rayos al construir las franjas de derecha a izquierda.
En la franja número $i=1,\ldots,r-1$, la altura verdadera es al menos $id$.
Su ancho verdadero es al menos $d$.
Pongamos el rectángulo de ancho $d$ y altura $id$ en su esquina superior derecha.
Llenemos los otros sitios de la escalera con marcas.
Dentro de cada rectángulo usamos la matriz $A(r-1,d)$.
Por la simetría, los rectángulos contienen $d^2$ intervalos de cada longitud $1,\ldots,r-1$.
Ningún sitio interior alcanza un marcador exterior más pronto.
Moverse arriba mantiene la franja o sale del tablero, y su borde derecho está marcado.

Para un umbral $i≥2$, se necesitan $\sum_L(|L|-i)^+$ intervalos de longitud al menos $i$.
Disponemos de $d^2(r-i)$ intervalos así.
Para cualquier $2≤l≤r$ e $i≤r$, tenemos
$$(r-2)(l-i)^+≤(r-i)(l-2).$$
La hipótesis garantiza entonces todos los umbrales simultáneamente.
Asignemos las longitudes verdaderas en orden decreciente, siempre a un intervalo disponible suficientemente largo.
Si alguna fallara, fallaría el conteo de su propio umbral.
Por el lema, acortamos cada intervalo asignado hasta alcanzar la longitud recibida.
Los intervalos restantes se convierten en unidades.
Cada longitud mayor que uno aparece ahora exactamente la cantidad requerida.
El área de la escalera es $\sum_L\binom{|L|}{2}$ por unicidad de las parejas.
Eso fuerza también el conteo correcto de las unidades.
El lema de marcas completa la prueba. $\square$

La misma reducción se aplica a las inflaciones de la sección anterior.
Un nuevo perfil basta si cada demanda acumulada cabe en su molde.
En particular, pueden reemplazarse independientemente rectas por sus parejas ordinarias, conservando el centro.

**Control numérico.** `recortar_columnas.py` compara las distancias mediante ambos vecinos en cada sitio.
Verificó 35 geometrías auténticas, incluyendo 34 con rayos desiguales.
Doce tenían más de $d^2$ exteriores no ordinarias.
En conjunto comprobó 144 intervalos recortados y 501.559 celdas.
