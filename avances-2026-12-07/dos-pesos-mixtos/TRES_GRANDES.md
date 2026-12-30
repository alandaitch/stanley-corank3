# Tres exteriores grandes y dos órdenes de las alturas

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultados

En la simplificación de un matroide $N$ de rango tres sin lazos
los pesos son las multiplicidades. Sobre una recta $A$ están los
centros, y los $e$ demás puntos son los exteriores. Para un entero
$c\ge1$ supongamos que exactamente tres exteriores tienen peso
mayor que $c$. Los llamaremos grandes. Los demás son pequeños y
su masa total es $S$. Denotemos por $b_1\ge b_2\ge b_3$ los pesos
de los grandes. La suma de todos los pesos exteriores es $K$.

**Teorema candidato TGR1, a mano.** Para tener el vector $h$ de
independientes de $N^*$ como O-sucesión pura basta que haya
suficientes centros de peso $c$ y que
$$
                         b_1-b_3\ge S+c-1 .                       \tag{1}
$$
No se restringen los demás pesos de centros. La cantidad
suficiente depende solo de los pesos exteriores y de $c$.

En realidad se puede reemplazar (1) por el criterio del §2, que
admite también casos de pesos muy cercanos. Separamos la columna
de un grande de la tira de los demás exteriores. Los dos lados
pueden usar las alturas en órdenes distintos y las capas de
centros simples en momentos distintos. Solo hay que coordinar
tres alturas de la columna separada.

## 2. Criterio

Usamos las listas de [Nivelar grandes](NIVELAR_GRANDES.md), NGR,
§2, incluidas las de rectas libres de dos puntos.
Una lista corresponde a un centro no simple, con su peso como
base $d$, o a una recta libre de centros, con base cero.
Sus grupos son los de esa referencia.
Si una recta contiene los tres grandes, solo una lista tiene
grandes juntos y se aplica
[Sectores](SECTORES_CON_EXTERIORES_GRANDES.md), SEG1.

En los demás casos hay tres listas distintas que contienen una
pareja de grandes en un grupo. En efecto dos parejas distintas
tienen un punto común. Demos nombres $X,Y,Z$ a los grandes,
usando las mismas letras para sus pesos. Las tres listas en el
orden $XY,XZ,YZ$ tienen bases $d_1,d_2,d_3$. En la lista $t$
denotemos por $p_t$ la masa de los pequeños junto a la pareja y
por $s_t$ la de los pequeños en el grupo del tercer grande.
Pongamos $W_t=d_t+p_t$, $V_t=d_t+s_t$.

Definimos tres alturas y tres cotas.
$$
\begin{array}{c|c|c}
t&H_t&U_t\\\hline
1&Y+W_1&\max(Y+W_1,Z+V_1)\\
2&Z+W_2&\max(Z+W_2,Y+V_2)\\
3&V_3&Y+Z+W_3
\end{array}                                                       \tag{2}
$$

Sea $E$ el conjunto de pequeños que en ninguna de esas listas
están con $X$. Denotemos las masas de conjuntos por $w$.
Tomemos una permutación $L_1,L_2,L_3$ de $H_1,H_2,H_3$
y repartamos $E$ entre cuatro conjuntos $E_0,\ldots,E_3$,
permitiendo vacíos. Para $t=1,2,3$ definamos
$$
          z_t=\left(\sum_{k<t}(L_k-d_k)+\sum_{j=0}^{t-1}w(E_j)
                       \right)\bmod c,\qquad 0\le z_t<c .          \tag{3}
$$
La primera suma empieza en $k=1$.

**Teorema candidato TGR2, a mano.** En lugar de (1) basta que
para alguna elección de nombres, permutación y reparto se tenga,
en cada paso $t$, al menos una de estas dos desigualdades.
$$
                  L_t+z_t\le U_t
              \qquad\text{o}\qquad
                  L_t\le\max(Y,Z)+1 .                              \tag{4}
$$

### Consecuencias

* Para TGR1 ponemos $Y=b_1$, $Z=b_3$, $X=b_2$ y $L_t=H_t$.
  Dejamos $E$ para $E_3$. En el primer paso $z_1=0$.
  En el segundo se cumple $Z+p_2+c-1\le Y$ y en el tercero
  $s_3+c-1\le Y+Z$. Vale la primera desigualdad de (4) en
  los tres pasos.
* Si $|d_2-d_3|+S+c-1\le Y$, podemos intercambiar $H_2,H_3$
  con el mismo reparto. En efecto $V_3+c-1\le Y+V_2$ y
  $Z+W_2+c-1\le Y+Z+W_3$. Esto sirve, por ejemplo, cuando
  dos bases son iguales y $S+c-1\le b_3$.
* Supongamos $s_3+c-1\le Y+Z+p_3$. Con $L_t=H_t$ basta que
  algún subconjunto $E_1$ de $E$ dé $Y+p_1+w(E_1)$ múltiplo
  de $c$. Se dejan los demás para $E_3$, y $z_1=z_2=0$.
  También basta que $XZ$ sea una recta libre de dos puntos,
  sin condición de congruencia. En ese caso dejamos todo para
  $E_3$ y usamos la segunda desigualdad de (4) para $t=2$.

## 3. El tablero y la columna de la izquierda

Se elige un centro simple $p$ y se usa el tablero de NGR, §2.
Cada columna tiene el ancho del exterior correspondiente.
La de $X$ queda primera. La altura es $D$, la masa de los
centros distintos de $p$, más la suma de los anchos posteriores
en el orden final. La edad se mide por pasos arriba o a la
derecha hasta una marca más próxima. Para $[q]=1+\cdots+z^{q-1}$
y $[0]=0$ basta para cada grupo $G$ de cada lista la contribución
$$
       [d][w(G)]+T(G),\qquad
       T(G)=\frac{\sum_{i\in G}[b_i]-[w(G)]}{1-z} ,
$$
donde $b_i$ denota el peso de cualquier exterior $i$.
Cada centro simple distinto de $p$, de peso $d$, pide
$\sum_i[d][b_i]$.

Al pie se ponen capas por los centros simples sobrantes.
Las listas distintas de las tres del §2 se tratan primero por
los tramos de SEG, §3, con los cambios de orden de SEG, §2.
Cada grupo tiene a lo sumo un grande, y se deja siempre primero
el grande $X$, aunque no sea el de peso máximo. En efecto en SEG
se puede dar prioridad a cualquier grande.
Se aplican alturas $c$ para los centros de protección, cambios
e intercambios. Se termina en el orden de inicio de la parte
siguiente, con una capa común ordinaria de altura $c$.

Estos tramos están nivelados y dan las contribuciones indicadas
menos los productos $[b_i][b_j]$ de las parejas de cada grupo
de esas listas. Las parejas que involucren a $X$ y estén entre
las que se deben son exactamente las de $X$ con los pequeños
de $E$. Las parejas con un grande distinto de $X$ o un pequeño
que estén completamente a la derecha se contabilizarán allí.

En cada una de las tres listas del §2 quitamos $X$ de su grupo
y omitimos el grupo si quedó vacío. Por el cálculo de NGR, (7),
la diferencia de contribuciones es exactamente $[X][H_t]$.
Esto vale también al quitar un grupo unitario. En la columna
de $X$ usaremos por tanto tres rectángulos de alturas $L_t$,
además de un rectángulo de altura $b_i$ por cada $i\in E$ y
capas ordinarias de altura $c$. Omitimos los rectángulos de
altura cero. Las marcas se ponen en las esquinas superiores
derechas. Si usamos la misma cantidad nominal de capas de altura
$c$ que a la derecha, la cima de $X$ será la requerida, pues
$$
          \sum_{t=1}^3(L_t-d_t)+w(E)=Y+Z+S=K-X .                  \tag{5}
$$
Aquí los pequeños que acompañan a $X$ en las tres listas son
disjuntos por unicidad de la recta de cada pareja.

## 4. La tira de la derecha

La tira de la derecha se inicia con un grande, en todo momento
$Y$ o $Z$ según convenga. En las tres listas proyectadas
se construye lo siguiente.

* En los pasos uno y dos, usamos el tramo nivelado de SEG, §3.
  Los grupos tienen a lo sumo un grande. Elegimos primero el
  sector de cualquiera de los dos grandes, empezando dentro de
  él por ese grande y su grupo.
* En el tercer paso, como en SEG, §4, se usa la escalera con
  tapas de [TEG](TAPAS_ENTRE_GRUPOS.md) sobre todos los exteriores
  de esa tira, poniendo primero el grupo de $Y,Z$ y empezando por
  cualquiera de esos grandes. Ya no se nivela. Es el orden final
  de la tira.

Los dos primeros pasos dejan pendientes sus parejas internas a
los grupos, pero el tercero aporta además todas las parejas de la
tira que no son internas a sus grupos. Éstas son precisamente las
pendientes de todos los pasos anteriores en la derecha. Se puede
continuar después de la escalera final con tantas capas comunes
de altura $c$ como se quiera, conservando las diferencias de altura
entre las columnas de esa tira. Las marcas de cada capa tienen la
misma suma de coordenadas y ésta crece con la capa. Las columnas
tienen alturas no crecientes, así que una celda nueva no puede
alcanzar las marcas anteriores. Se mantienen por ello tanto la
cuenta de la escalera como la de las capas añadidas.

Los órdenes sucesivos de los comienzos de los pasos se alcanzan
con [Rotar por diagonales](ROTAR_POR_DIAGONALES.md), RPDG3,
usando alturas $c$ en la tira derecha. Hacemos los cambios de
modo que el primer exterior sea siempre grande al principio y al
final de cada movimiento. Si se desea cambiar el primero, se
coloca antes el otro grande segundo dejando fijo el primero.
Luego se mueve el primero al final y se termina de ordenar
dejando el nuevo primero fijo. Las cantidades de capas que se
necesitan son acotadas según $K,c$.

Usamos coordenadas desde uno en la tira derecha, con abscisa
uno en la primera celda a la derecha de la columna de $X$.
Todas las marcas de la tira derecha tienen abscisa al menos $c$.
En efecto, esto vale en los pasos nivelados por SEG, §3, en
la escalera final por el primer ancho y en cada movimiento de
RPDG3 porque, si se mueve el primero, toda abscisa inicial
positiva es una suma de alturas $c$ o al menos el ancho del
nuevo primero. Si no se mueve el primero, su ancho basta.

### Las primeras marcas de cada paso

Llamemos $B_t$ al nivel común justo antes de la parte de base
$d_t$ del paso $t$, tras su protección inferior. En el tercer paso
usamos también esa protección. Si empleamos la primera desigualdad
de (4) tomamos el orden que alcanza el máximo en $U_t$ en (2).
En los dos primeros pasos, al retirar $X$ del grupo, el primer
grupo en el orden elegido tiene precisamente masa $U_t-d_t$.
En el tercero esa masa es $Y+Z+p_3$.

En ese orden toda marca del paso estrictamente por encima de $B_t$
tiene suma de coordenadas al menos $B_t+U_t$.
Para la escalera inicial esto se lee en las tapas de TEG.
En un tramo nivelado del primer sector, la celda de abscisa uno
justo por encima de $B_t$ tiene como destino la primera esquina
del primer grupo y ésta da la cota, como en NGR, §4.
Si tal esquina corresponde a una primera parte de altura cero
se tiene $d_t=0$ y el primer grupo solo contiene el grande.
Entonces la cota se deduce de la abscisa mínima del sector.
Los otros sectores empiezan después del primer grupo y sus
marcas superiores a $B_t$ tienen altura al menos $B_t+d_t$.
En el último paso las capas sobre la escalera conservan la cota.

Si empleamos la segunda desigualdad de (4) ponemos primero
el mayor de $Y,Z$. Basta entonces la propiedad más sencilla
de que toda marca de ese paso tiene abscisa al menos
$\max(Y,Z)$, por SEG en los tramos nivelados.
Podemos añadir después de los pasos nivelados capas ordinarias
del mismo orden hasta rebasar $B_t+d_t+2K+c$ antes del siguiente
cambio de orden. Así en la primera alternativa las marcas de
los movimientos posteriores tampoco bajan la cota. En la segunda,
tampoco afectan a los rectángulos considerados a continuación
por su altura suficiente.

## 5. Coordinación

Medimos las alturas desde la cima horizontal inicial del §3.
A la derecha $B_t$ difiere de la suma de las bases anteriores
por un múltiplo de $c$. Queremos que el rectángulo de altura
$L_t$ en la columna de $X$ comience justo encima de
$$
                              B_t+z_t .
$$
Antes de él, desde el fin del rectángulo especial anterior o
desde el pie en el primer paso, colocamos las alturas de $E_{t-1}$
y completamos con capas de altura $c$. Esto es aritméticamente
posible por (3). Al final se usan los pesos de $E_3$ y las capas
que falten para la altura final. Por (5) el número de capas
ordinarias de $X$ requerido es exactamente el nominal de la
derecha.

Comprobemos que alcanzan capas acotadas en función de $K,c$.
Por (4) se cumple $L_t\le d_t+K+1$. Se pueden poner en la
derecha suficientes capas comunes antes del primer paso, entre
pasos y después de la escalera final, para que cada intervalo
disponible tenga al menos $4K+4c+4$ filas además de la base del
paso anterior cuando la hay. Se mide el último intervalo hasta
el nivel común sin contar el exceso de la escalera. Esto cubre
el posible exceso del rectángulo especial sobre la base, el
desfase $z_t$ y los pesos de un $E_t$. Los números de capas
restantes de altura $c$ en la izquierda son no negativos.
La construcción usa por tanto una reserva acotada de centros
simples de peso $c$, independiente de las bases. Para elegirlos
basta contar además el pivote y los posibles centros no simples,
a lo sumo $\binom e2$.

En el borde de $X$ los rectángulos ordinarios y los de pequeños
requieren a lo sumo $c-1$ pasos hasta su marca. Entrar en la tira
derecha hasta una marca cuesta horizontalmente al menos $c$.
En el rectángulo especial $t$ ninguna marca de la derecha a altura
a lo sumo $B_t$ es alcanzable. En la primera alternativa de (4),
la esquina propia tiene suma a lo sumo $B_t+U_t$, tomando abscisa
cero en el borde de $X$. En la segunda, ascender en el borde a
lo sumo $L_t-1$ pasos cuesta a lo sumo la abscisa de cualquier
marca del paso. Las marcas posteriores tampoco pueden mejorar
la distancia por la separación vertical del §4.
La comparación en el borde se extiende a todas las celdas de
la columna.

Al empezar esta parte podemos poner en ambos lados una misma
primera capa ordinaria de altura $c$, alineada con la capa común
del §3, aumentando en una unidad la reserva si hace falta.
Esto asegura el contacto con la parte nivelada inicial.
Las cimas y las cuentas de los §§3 y 4 demuestran TGR2 y por
tanto TGR1. $\square$

## 6. Control auxiliar

El [programa](control_tres_grandes.py) usa los controles de ODP,
SEG y TEG. Construye tableros con las tres listas y el resto de
las parejas en rectas libres de dos puntos. Se recorrieron
160 tableros con pesos de reserva de uno a ocho. Se hicieron
86 permutaciones no triviales de las alturas, 56 cambios del
primer exterior de la tira derecha y 212 pasos con desfase
positivo. En ocho pasos se necesitó la segunda alternativa de
(4). Las 9 135 087 edades dieron el numerador previsto a partir
de las rectas, sin diferencias.

El [registro](tres_grandes.log) se reproduce con Python 3.12
y aserciones activas.

~~~sh
python3 -B control_tres_grandes.py | diff - tres_grandes.log
~~~
