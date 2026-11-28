# Tres proyecciones para dos rectas y un punto exterior

El soporte fuera de $p$ consiste en dos rectas $L,T$.
Tienen un punto común de peso $c$, o son disjuntas y ponemos $c=0$.
Cada lado tiene al menos dos puntos propios.
Sus pesos propios forman sendas listas positivas $a_i,b_j$, de sumas $X,Y$.
Pongamos $A=\max a_i$, $B=\max b_j$, $W=X+Y+c$.
Una recta por $p$ agrupa como máximo un punto propio de cada lado.
El punto común, cuando existe, forma un grupo individual.

**Teorema.** Ordenemos los grupos por $p$, omitiendo $p$, para obtener sus cortes propios $C$.
Cualquiera de las siguientes condiciones permite cualquier multiplicidad del punto $p$.

1. Para $c>0$, hay un corte en $[Y,Y+c]$.
2. Para $c=0$, existen cortes en $[Y-B,Y]$ y $[Y,Y+A]$.
3. Para algún orden de los $b_j$, cada prefijo $y$ encuentra un corte en $[y,y+A]$.
   Incluimos la suma total $Y$ y excluimos el prefijo vacío.
   También sirve la condición simétrica sobre los $a_i$.

El orden de los grupos puede elegirse independientemente de los órdenes de ambas listas.

**Modelo del núcleo.** Denotemos por $Q$ la eliminación de la clase de $p$.
Fijemos órdenes de ambos lados y escribamos $x_i=\sum_{k\le i}a_k$, $y_j=\sum_{k\le j}b_k$.
En la celda rectangular $(i,j)$ del tablero $[0,X)\times[0,Y)$ pongamos altura
$$h_{ij}=c+X-x_i+Y-y_j.$$
Esto define un ideal, pues las alturas decrecen en ambas coordenadas.
Cada caja positiva tiene lados $x_i,y_j,h_{ij}$, cuya suma es $W$.
Por tanto el ideal es puro de grado $W-3$.

Para comprobar el polinomio, pongamos $[u]=1+t+\cdots+t^{u-1}$,
$U_A=\sum_i t^{X-a_i}[a_i]$ y $U_B=\sum_j t^{Y-b_j}[b_j]$.
Sumar la serie de cada columna da
$$(1-t)H_{\rm rejilla}=[X][Y]-t^cU_AU_B.$$
El término sustraído usa $x_{i-1}+y_{j-1}+h_{ij}=W-a_i-b_j$.

Para $c=0$, un soporte genera el núcleo cuando toca ambos lados y al menos tres clases.
Clasifiquemos los subconjuntos etiquetados con la suma de $(u-1)^{|S|}$.
Los que tocan ambos lados aportan $(u^X-1)(u^Y-1)$.
Tocar exactamente una clase de cada lado aporta
$\sum_{i,j}(u^{a_i}-1)(u^{b_j}-1)$.
Restemos y sustituyamos $u=1/t$.
Multiplicar por $t^{X+Y}/(1-t)^3$ da la fórmula de la rejilla.
Para $c>0$, contraer el punto común deja dos grupos de pesos $X,Y$.
Su escalera es el rectángulo de polinomio $[X][Y]$.
La eliminación y contracción ponderada da $t^cH_{Q(0)}+[c][X][Y]$.
También coincide con la fórmula anterior.

**Proyecciones.** La contracción por $p$ tiene escalera de ancho máximo $W$.
Un rectángulo de lados $u,v$ cabe si existe $q\in C$ con $v\le q\le W-u$.
Para apilar el peso libre de $p$, basta que quepa cada caja proyectada.
En efecto, repetimos la escalera tantas veces como indique ese peso.
Encima colocamos la rejilla del núcleo. La inclusión garantiza cierre por divisores.
Los maximales posibles alcanzan todos grado $W+w_p-3$.
La eliminación y contracción identifica la suma de los dos polinomios.

Con $c>0$, la proyección horizontal tiene lados $X,Y$, dando la primera condición.
Con $c=0$, sólo la última celda rectangular tiene altura nula.
Sus dos esquinas vecinas dan rectángulos de lados $X,Y-b_{\rm último}$ y $X-a_{\rm último},Y$.
Elegir últimos los pesos máximos da la segunda condición.
Lateralmente, sobre el prefijo $y_j$, la mayor altura vale $c+X-a_1+Y-y_j$.
Usándola como ancho y $y_j$ como alto, la ventana es $[y_j,y_j+a_1]$.
Tomamos $a_1=A$ para obtener la tercera condición. Intercambiar lados prueba su simétrica. $\square$

**Dos consecuencias.** Si un grupo distinto del punto común pesa al menos $\min(X,Y)$, alcanza.
Por simetría supongamos $Y\le X$. Su peso $g$ también cumple $g\le A+B$.
Lo ubicamos primero para realizar el corte propio $g$.
Ponemos primero un punto de peso $B$ en el segundo lado.
Para cada prefijo $y$ se cumple $y\le Y\le g\le B+A\le y+A$.
Por tanto sirve la tercera condición.

Si $c>0$, basta que una subsuma de los demás grupos diste de $Y$ a lo sumo $c$.
Elegimos esa subsuma, sumándole el grupo común cuando cae debajo de $Y$.
El resultado pertenece a $[Y,Y+c]$. Es un corte propio, pues $Y>0$ y $Y+c<W$.
Cualquier subsuma propia se convierte en corte ordenando sus grupos primero. $\square$

**Límite.** Con lados $(18,18,18,1,1)$ y $(13,13,13,13,2)$, emparejados por posición,
fallan las tres vistas para $c=0$, en todos los órdenes.
Estos emparejamientos son realizables sobre los racionales.
Usemos dos rectas paralelas, con puntos de abscisas idénticas en ambas.
Tomemos $p$ en la dirección vertical de su completación proyectiva.
Esta obstrucción sólo descarta las tres proyecciones de esa rejilla.

**Controles.** Se verificaron 5.713.155 monomios y un ejemplo positivo con trece puntos.
En él funciona sólo una vista lateral entre las dos clases de proyecciones.
[Constructor](rejilla_dos_rectas.py) · [Control del núcleo](../geometry/rev_rectas_intersectadas.py)
· [Control lateral](../geometry/rev_vistas_dos_rectas.py)

Una construcción posterior resuelve todos los pesos. [Prueba general](DOS_RECTAS_COMPLETO.md)
