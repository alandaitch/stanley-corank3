# Tres centros sobre un núcleo uniforme ponderado

Sean tres centros independientes en un espacio lineal de rango tres.
Los demás puntos forman un núcleo uniforme de rango tres.
Toda recta no ordinaria tiene tres puntos: un centro y dos exteriores.
En particular, las triples de cada centro forman un emparejamiento del núcleo.
Distintos emparejamientos no comparten aristas, por unicidad de la recta entre dos puntos.
Los pesos de los tres centros son enteros positivos independientes.

Ordenemos las masas exteriores como $M\ge N\ge a_3\ge a_4\ge\cdots$.
Con tres exteriores ponemos $a_4=0$.
Sea $d$ el máximo común divisor de todos los pesos salvo $M,N$.
**Teorema.** Si $a_3+a_4\le N+d$, el vector $h$ admite una realización pura.

Esto comprende dos pesos exteriores dominantes arbitrarios sobre cualquier cantidad de pesos exteriores iguales.
Más generalmente, admite pesos exteriores distintos y cualquier cantidad de triples por centro.

## Las tres paredes necesarias

Elijamos un orden de núcleo $v_1,\ldots,v_m$, con sumas parciales $P_i$ y $W=P_m$.
Su ideal uniforme ponderado tiene cajas de anchuras
$$(P_i,P_j-P_i,W-P_j),\qquad 1\le i<j<m.$$
Cada caja usa coordenadas desde cero hasta su anchura menos uno.
Estas cajas se obtienen apilando sucesivamente los puntos de un uniforme.
En cada contracción las clases restantes son singulares.
El centro exterior más temprano fija la primera anchura acumulada.
El segundo corte fija la segunda anchura y los puntos restantes dan la tercera.
Una justificación directa aparece en la sección final de esta nota.

Llamemos $A,B,C$ a los colores de los tres emparejamientos.
En cada color, un grupo es una pareja del emparejamiento o un exterior suelto.
Una composición de pesos de grupos determina cortes interiores $c$.
La escalera asociada contiene las anchuras $(x,y)$ cuando $x\le c$ y $y\le W-c$.

Para proyectar las cajas sobre $XZ$, la pared $A$ necesita un corte en $[P_i,P_j]$.
Basta tratar $j=i+1$.
Para proyectarlas sobre $XY$, la pared $B$ necesita un corte en $[P_i,W-P_j+P_i]$.
Basta tratar $j=m-1$, cuando la ventana tiene anchura $w(v_m)$.
Para la pared $C$ usamos los ejes $ZY$.
Basta invertir el orden del núcleo e imponer la regla de $B$.
En efecto, invertir el núcleo intercambia exactamente las coordenadas $X,Z$ de todas las cajas.

Al cumplir estas tres proyecciones, aplicamos [el pegado cúbico](../raiz/PAREDES_PONDERADAS.md).
Para los pares de centros, la recta entre ellos carece de puntos del núcleo.
Por eso sus intervalos tienen longitud completa $W$ y no restringen los extremos.
El triple de centros es independiente.
Así basta con las tres inclusiones de proyecciones anteriores.

## Elegir los colores y los puntos extremos

Tomemos como primera masa $N$ y como última $M$, incluso cuando empatan.
Para cada color $J$, denotemos por $m_J$ el peso del socio de $M$.
Pongamos $m_J=0$ si $M$ queda suelto.
Definamos $n_J$ de igual manera para $N$.

Supongamos primero que $M,N$ no están emparejados entre sí.
Podemos asignar los colores de manera que
$$m_A\ge m_B,\qquad n_A\ge n_C.$$
Para verlo, elijamos un color de máximo $m$.
Si supera o iguala algún otro en $n$, úsese como $A$.
Ese otro será $C$, y el restante $B$.
Si el máximo elegido tiene $n$ estrictamente mínimo, usémoslo como $C$.
Entre los otros dos, asignamos $A$ al de mayor $m$ y $B$ al restante.

Ordenemos el núcleo agrupando contiguamente cada pareja de $A$.
Colocamos primero el grupo de $N$, empezando por $N$.
Colocamos último el grupo de $M$, terminando por $M$.
Ordenemos los demás grupos arbitrariamente.
Los cortes entre estos grupos dan la pared $A$.
Cada intervalo $[P_i,P_{i+1}]$ contiene un corte propio.
En efecto, no existen dos cortes de índices consecutivos omitidos por casas de hasta dos puntos.
Las ventanas consideradas satisfacen $1\le i<i+1<m$.

En la pared $B$ pongamos primero el grupo de $N$ y último el de $M$.
El primer corte está entre $N$ y $N+M$.
El último corte es $W-M-m_B$, al menos $P_{m-2}$.
En efecto, $w(v_{m-1})\ge m_A\ge m_B$.
Si $M$ está suelto en $A$, basta $m_B=0$.

Ahora cada masa distinta de $M,N$ es múltiplo de $d$.
Todos los prefijos de interés $P_i$, con $1\le i\le m-2$, son congruentes con $N$ módulo $d$.
También todos los cortes interiores de $B$ son congruentes con $N$.
Las brechas entre cortes interiores tienen longitud a lo sumo $N+d$.
Esto sigue de la hipótesis para parejas y de la cota $a_3\le N$ para sueltos.
Si un prefijo queda estrictamente dentro de una brecha, su espera al corte siguiente es $\le N$.
En efecto, dista al menos $d$ del corte anterior.
Si ocurre antes del primer corte, la espera es $\le M$ por $P_i\ge N$.
El último corte alcanza todo el rango necesario.
Por tanto la pared $B$ cumple las ventanas de anchura $M$.

Al invertir el núcleo, las masas extremas quedan $M,N$, en ese orden.
En la pared $C$ ponemos primero el grupo de $M$ y último el de $N$.
La primera espera está acotada por $N$.
En efecto, el socio de $M$ en $C$ es distinto de $N$ y pesa hasta $N$.
El último corte cubre todos los prefijos, pues $w(v_2)\ge n_A\ge n_C$.
Los prefijos y los cortes son congruentes con $M$ módulo $d$.
Cada espera interior es a lo sumo $N$, como antes.

Supongamos finalmente que $M,N$ forman una arista.
Su color es único. Asignémosle $B$.
Entre los otros dos, elijamos como $A$ el color de mayor $n$.
La pared $A$ y el orden del núcleo se construyen igual.
La pared $C$ conserva exactamente el argumento anterior.
En $B$ ponemos en primer lugar el grupo $\{M,N\}$.
Hay al menos un grupo posterior, pues $m\ge3$.
El primer corte vale $M+N$.
Toda brecha posterior tiene longitud $g\le N+d$ y múltiplo de $d$.
El grupo final también satisface $g\le M+w(v_{m-1})$, pues $w(v_{m-1})\ge d$.
El último corte alcanza entonces $P_{m-2}$.

Cada prefijo considerado es congruente con $N$, y cada corte con $M+N$.
La espera desde un sitio interior a su siguiente corte vale hasta $g-d+(M\bmod d)$.
Para justificarlo, la espera es estrictamente menor que $g$ y congruente con $M$.
Como $g$ es múltiplo de $d$ y $g\le N+d\le M+d$, resulta espera $\le M$.
Antes del primer corte sirve otra vez $P_i\ge N$.
Así se obtienen las tres paredes en todos los casos. $\square$

## La fórmula de las cajas uniformes

Para dejar explícito el modelo, sea $U_{3,m}$ uniforme sobre clases ordenadas de pesos $w_i$.
Con tres clases, el dual ponderado es el producto de tres intervalos de longitudes $w_i$.
Al agregar una clase inicial de peso $a$, la rama de contracción deja rango dos uniforme.
Su escalera $YZ$ tiene las cajas de anchuras $(P_j,W-P_j)$ para todos sus cortes internos.
Colocamos $a$ pisos de esa escalera y trasladamos el ideal anterior $a$ posiciones en $X$.
La proyección del ideal anterior cabe en esa escalera.
En efecto, $(P_j-P_i,W-P_j)$ está en su caja del corte $P_j$.
Las nuevas cajas de la parte inferior tienen primera anchura $a$.
Las antiguas cajas trasladadas tienen primera anchura aumentada en $a$.
Su unión coincide exactamente con la fórmula de dos cortes para la nueva lista.
Todas sus esquinas tienen grado común $a+W-3$.
La identidad de eliminación y contracción verifica su polinomio $h$.
La inducción prueba la fórmula.

**Control.** tres_parejas.py genera tres emparejamientos genuinos sin aristas repetidas.
Comprueba las tres inclusiones sobre cada caja positiva del núcleo.
