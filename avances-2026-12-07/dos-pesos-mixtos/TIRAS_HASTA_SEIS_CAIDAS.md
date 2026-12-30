# Tiras para el caso de hasta seis caídas

30 de diciembre de 2026. Prueba candidata asistida por cómputo.
No hay prueba general. Ningún humano revisó este texto.

## 1. Dos resultados

Quitamos los colazos de un matroide de corrango tres y llamamos
$N$ a su dual de rango tres, sin lazos. En la simplificación de
$N$ hay $m$ puntos cuyos pesos son las multiplicidades.
Contamos también las rectas de dos puntos.
Escribamos $n$ para la suma de pesos, $r=n-3$ y $h$ para el
vector de independencia de $N^*$.

**Teorema candidato TSCX1.** Fijemos una recta $A$. Sean
$b_i$ los pesos de los $e\ge6$ puntos exteriores,
$K=\sum_i b_i$ y $b=\max_i b_i$. Si $b\le5$, para que $h$
sea una O-sucesión pura basta que haya suficientes centros
de peso tres en $A$. La cantidad suficiente solo depende de $K$.
Los centros son los puntos de $A$. No se acotan los pesos de
los demás centros ni las caídas.

**Teorema candidato TSCX2.** Si hay a lo sumo seis caídas
estrictas de $h$ y $m$ es suficientemente grande, entonces $h$
es una O-sucesión pura. Los pesos son arbitrarios. No hace falta
un mínimo de puntos fuera de cada recta.
No damos un umbral explícito para $m$.

Deducimos primero TSCX2. Ante una sucesión de contraejemplos
con $m\to\infty$ tomamos en cada uno una recta $A$ de máxima
cantidad de puntos. El número $e$ de exteriores queda acotado
por [Exteriores y caídas](EXTERIORES_Y_CAIDAS.md), EXCF1.
Si $e\le5$ basta [Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).
Pasando a una subsucesión podemos suponer $e\ge6$ fijo.
Por [Diferencias](DIFERENCIAS.md), §2, las caídas forman
un segmento final. Luego $h_{r-6}\ge h_{r-7}$ para $m$ grande.

Si hay un punto de peso al menos ocho, toda recta que lo
evita tiene masa a lo sumo ocho por
[Transversales acotadas](TRANSVERSALES_ACOTADAS.md), §2.
Ese punto está en $A$ cuando $m$ es grande. Todo otro punto
está en una recta que lo evita por rango tres. Luego $b\le7$
y cada centro salvo aquel tiene peso $d$ con $d+b\le8$,
por la recta con un exterior de peso máximo.

Si todos los pesos son menores que ocho, la fórmula (1) de
Diferencias da
$$
                 \sum_L(w_L-8)_+\le n-8 ,
$$
con $w_L$ la masa de la recta. Al descontar $A$ queda a lo sumo
$K\le7e$. Las rectas por un exterior de peso máximo y los
centros son todas distintas. Por ello a lo sumo $K$ centros
pueden tener $d+b>8$.

En ambos casos fijamos la lista exterior por subsucesión.
Hay un peso $d\le8-b$ cuya cantidad de centros tiende a infinito.

* Para $d=1$ o $2$ aplicamos, respectivamente,
  [Pulsos](PULSOS_EN_LA_TIRA.md), PET1, o
  [Centros de peso dos](CENTROS_DE_PESO_DOS.md), CPDO1.
* Si $d\ge b$ aplicamos [Tapas entre grupos](TAPAS_ENTRE_GRUPOS.md),
  TEG1.
* Si $3\le d<b$ y $d+b\le8$, solo quedan $d=3$ y $b=4,5$.
  Se aplica TSCX1.

Esto prueba la deducción. La reducción permite que un peso
individual tienda a infinito. Por sí sola no resuelve
$m$ acotado y $n$ sin cota.

## 2. Cambios en dos columnas

Probemos TSCX1. Si el segundo mayor peso exterior, con
repeticiones, no pasa de tres, basta TEG1.
Tomemos por tanto $b\in\{4,5\}$ con segundo mayor $g\ge4$.
Elijamos tres índices distintos de pesos $u,b,g$, con
$u=\min_i b_i$. Ordenamos los exteriores empezando por esos
tres, en ese orden. Sean
$$
             a=\min(3,u),\quad B=b+1,\quad
             [s]=1+z+\cdots+z^{s-1}.
$$

Usamos el tablero de [Tiras con seis exteriores](TIRAS_CON_SEIS_EXTERIORES.md),
TSX, con un centro simple $p$. Un centro simple es aquel
cuyas rectas distintas de $A$ solo tienen dos puntos.
Las edades se miden hasta una marca por pasos arriba o a la
derecha. En la tira de ancho $K$ consideremos capas ordinarias
de altura tres, con anchos $b_i$ y una marca en la esquina
superior derecha de cada rectángulo. Dan por capa
$[3]\sum_i[b_i]$.

**Afirmación asistida.** En el interior de una pila de esas
capas se puede hacer cualquier cambio fijo del retículo
$$
 \left\{v\in\mathbb Z^{B+1}:
       \sum_j v_j=0,\qquad v_j=(j+1)v_0\quad(0\le j<a)\right\}.       \tag{1}
$$
Cada cambio requiere una cantidad acotada de capas.
Se dejan al menos $B+1$ filas ordinarias a cada lado vertical
de la zona modificada.

El [certificado](piezas_tiras_hasta_seis_caidas.txt) y el
[verificador](control_tiras_hasta_seis_caidas.py) usan el método
de TSX, §3. Se modifican solo los primeros $u+b$ lugares de
cada fila. Una línea da $b,u,g$ y las máscaras hexadecimales
de las filas de abajo arriba, con el bit de unidades a la
izquierda. La altura es múltiplo de tres. Encima se da a cada
celda su edad ordinaria de fila inferior, dos más la distancia
horizontal al borde derecho de su intervalo. En la abscisa
contigua a la derecha se usa la edad $g+1-(y\bmod3)$ en la
fila $y$ desde cero. Se calcula cada edad de arriba abajo y
de derecha a izquierda. Es cero en una marca y uno más que
el mínimo de las dos sucesoras en las demás celdas.

Se comprueba que las edades no pasan de $B$ y que se reproduce
la fila inferior ordinaria. Las columnas de la derecha no
pueden ver el cambio y la fila inferior inalterada protege lo
de abajo. Así se pueden sumar libremente los cambios. También
se comprueba su pertenencia a (1).

Se cubren las trece ternas con $b=4,5$, $1\le u\le b$ y
$\max(4,u)\le g\le b$. En las coordenadas libres $0,a,\ldots,B-1$
se verifica en cada terna que los menores de orden máximo
tienen máximo común divisor uno y que al completar cada lista
de dimensión menos uno con un vector más, los determinantes
o bien son todos cero o bien toman ambos signos.
Por el argumento de TSX, §3, lo primero genera todo el grupo
y lo segundo da todo el cono real, por exclusión de un
hiperplano de apoyo. El opuesto de cada generador es combinación
no negativa racional. Al quitar denominadores y sumar copias
del propio generador se obtiene su opuesto en el monoide.
Queda probada la afirmación.

## 3. Fuera de la reserva

Hay a lo sumo $\binom e2$ centros no simples por la unicidad
de la recta de cada pareja exterior. Reservamos $R$ centros
simples de peso tres y otro centro simple $p$.
El tablero tiene una tira de ancho $K$ y altura igual a la
masa de los centros distintos de $p$. Encima queda la escalera
de los exteriores. Por TSX, §2, el histograma requerido es la
suma de
$$
          T(L)=\frac{|L|-1-\sum_{x\in L}z^{a_x}+z^{w_L}}{(1-z)^2}
$$
sobre las rectas que evitan $p$, con $a_x$ el peso del punto.
La suma de las cuentas es el área.

Para $1\le j<a$ el déficit de un histograma $q$ es
$(j+1)q_0-q_j$. Se anula en las piezas cuyos triángulos de
predecesoras de las marcas a distancia menor que $a$ están
dentro y disjuntos. Con triángulos internos los déficits se
suman al juntar piezas aunque se acorten otras edades, como
en TSX. Los triángulos se toman en la cuadrícula completa
antes de pedir que estén dentro.

En el pie de la tira ponemos los centros simples no reservados
salvo $p$ en capas de sus alturas $d$, con el mismo orden
de anchos que en el §2. Encima irá la zona de capas de altura
tres con la misma partición. Las capas del pie mantienen
exactamente sus histogramas $[d]\sum_i[b_i]$, pues el primer
rectángulo de cada ancho sigue usando su esquina superior
derecha sin acortamiento por las capas alineadas de arriba.
Se dejan suficientes capas ordinarias intactas antes de
cualquier cambio.

Por cada recta de un centro no simple distinta de $A$,
o por cada recta sin centro, sean $w$ la masa exterior en ella
y $d$ el peso del centro o cero si no lo tiene.
Para $l=w+d-2$, las cuentas requeridas en $j>B$ y los déficits
de $T(L)$ son, respectivamente,
$$
             \min\{w,(l+1-j)_+\},\qquad
             \begin{cases}(j+1-d)_+&d>0,\\0&d=0.\end{cases}         \tag{2}
$$
La primera cuenta sale al desarrollar desde las potencias
altas, pues $B\ge b-1$, y la segunda desde las bajas porque
todos los exteriores pesan al menos $a$.

Queremos bandas bajo la escalera con esos datos exactos.
El exceso de altura respecto de la suma de los pesos de
los centros no simples será no negativo y acotado según $K$.
La escalera ha de quedar con déficit cero y edad a lo sumo $B$.

Para $a=1$ sirve [Pulsos](PULSOS_EN_LA_TIRA.md), §5, con
toda la escalera marcada. Para $a=2$ usamos el §3 de
[Reservas por configuraciones](RESERVAS_POR_CONFIGURACIONES.md),
RPC, con $B$ de aquí. En ese procedimiento para separación dos
se usa que $B\ge b$ y $B\ge3$, y las columnas del caso
$d=0,1$ se reducen al ancho $\max(2,l-B)$ solo si $l>B$.
El ancho es a lo sumo $K-2$. Los rellenos de lados al menos dos
y edad a lo sumo tres sirven también en la escalera. En ambas
ramas los pesos de los centros pueden ser arbitrarios.

## 4. Separación tres

Queda $a=3$. Todos los pesos exteriores son tres, cuatro o
cinco. Se tiene $K\ge18$ y $B\ge5$.

**Rellenos.** Un rectángulo de ancho tres admite alturas tres
y cuatro con una marca superior derecha. En ancho cuatro
admitimos tres y cinco, y en ancho cinco admitimos cuatro y también tres
si $B=6$. Para el producto de cuatro y cinco usamos
[Dos marcas por bloque](DOS_MARCAS_POR_BLOQUE.md), §2, y para
el producto de tres y cinco solo la esquina. Las edades no
pasan de $B$ y los triángulos iniciales son internos y
disjuntos. En los anchos de los pesos
exteriores los pares de alturas son coprimos, así que en cada
uno se admiten todas las alturas suficientemente grandes.
En ancho cinco para $B=5$ solo usaremos múltiplos de cuatro.
También sirve cualquier ancho de al menos seis porque se
divide en treses y cuatros.

Agregamos una banda completa de altura constante suficiente
justo debajo de la escalera. Así cada columna exterior puede
llenarse por separado hasta su cima, incluida la banda.
La unión conserva los triángulos iniciales y la cota de edad.
En particular no hace falta rellenar un cuadrado aislado de
cuatro por cuatro con edad máxima cinco.

**Centros de peso $d\ge3$.** Reunimos todos sus grupos en
una banda de altura $d+K+20$. Cada grupo ocupa su ancho $w$,
que dividimos en las columnas de sus pesos.
Con coordenadas locales desde cero marcamos en el extremo
derecho $x$ de cada columna la celda $(x,l-x)$.
La menor ordenada es $d-1\ge2$. Dentro de esa columna
rellenamos desde la fila $l-x+1$ hasta el techo de la banda
por la regla anterior. Hay altura suficiente, pues se admiten
todos los enteros desde ocho en los tres anchos.

Los triángulos de las primeras marcas están dentro de sus
columnas y por debajo de los rellenos. Para una celda $(i,j)$
a la altura de su primera marca o debajo, se alcanza la suma
$l$ y la edad propia es $l-i-j$. El relleno sobre cada columna
tiene sumas de marcas mayores que $l$. En efecto se pueden
perder a lo sumo dos posiciones de abscisa frente al extremo
derecho porque la anchura es a lo sumo cinco y cada marca
está al menos dos lugares dentro. Se ganan al menos tres de
ordenada. Al cambiar al grupo siguiente la suma mínima crece
en su ancho, y cualquier banda superior empieza por encima de
$l$. En consecuencia esas edades son exactas. Cualquier
solución de $i+j=l-k$ para $k>B$ dentro del ancho se halla
debajo de su primera marca porque $x-i\le4$. Así se cuentan
exactamente las diagonales de (2).

**Rectas con $0\le d<3$.** Si $l>B$, elegimos un ancho $V$
a la derecha con
$$
             \max(3,l-B)\le V\le l-1,\qquad K-V\ge3 .
$$
En efecto $l\le K$, así que se puede tomar el extremo inferior,
salvo si vale cinco. En ese caso $l=B+5$ y tomamos seis.
Dividimos $V$ en anchos tres y cuatro y aplicamos las mismas
marcas y rellenos con la misma suma $l$ en una banda de altura
$4\lceil(K+20)/4\rceil$. La menor ordenada es $l-V+1\ge2$ y a la izquierda se
usa relleno. Se conservan las cuentas requeridas porque
$l-B\le w$ y $l-B\le V$. Si $l\le B$ no se necesita la banda.

Para $d=1,2$ hacemos además los déficits de (2) en una banda
por recta, como en TSX, §4. Usamos en ancho $3+d$ y alto tres
las marcas $(2,2)$ y $(2+d,2)$, y completamos por arriba y
por la derecha con los rellenos indicados. Para $d=2$ elegimos
una altura adicional múltiplo de cuatro y suficientemente grande.
En la pieza de dos
marcas los déficits no cambian al añadir los rellenos porque
los triángulos son internos. El exceso de altura total es
no negativo y acotado en función de $K$.

## 5. Cierre

Elijamos un entero fijo $\lambda$ suficientemente grande según
$K$ para que las $3\lambda$ filas cubran el exceso del §3 o §4
y dejen suficientes filas para completar el sobrante por relleno
de ancho $K$ y edad a lo sumo $B$ sin déficits.
Entre el pie y las bandas de arriba quedan $U=R-\lambda$
capas de altura tres. Primero las ponemos ordinarias.

La diferencia entre el histograma requerido y el construido
tiene suma cero por el área y satisface las igualdades de (1)
por los déficits. No hay diferencias por encima de $B$ por (2).
En las capas ordinarias de altura tres la esquina propia siempre
da una distancia a lo sumo $B$. Solo se pueden acortar edades
dentro de las últimas $B$ filas por el contacto superior.
Los déficits se mantienen porque los triángulos de esas capas
son internos disjuntos.

El tamaño de la diferencia queda acotado independientemente
de $U$ y de los pesos de los demás centros. En efecto, las capas
del pie se cuentan exactamente. Las $U$ capas ordinarias
coinciden con su objetivo salvo el contacto acotado. Quedan
$\lambda$ copias por índice y la parte excepcional.
Las cuentas hasta $B$ de (2) en el sentido del objetivo $T(L)$
están acotadas por el número de incidencias y por $B$.
Para las bandas construidas en los §§3–4, se tiene la misma
cota cualitativa porque las cuentas mayores son exactas y la
diferencia de área es acotada. En particular la longitud de
una banda de un centro de peso arbitrario no afecta a la cota.

Hay solo una cantidad finita de cambios posibles en (1) dentro
de esta cota. Basta tomar $U$ grande para todos ellos y aplicar
el §2 en el interior de la pila. Esto da el histograma exacto
y prueba TSCX1. $\square$

## 6. Reproducción

El certificado contiene 73 períodos con 10 323 celdas en total.
La búsqueda adaptó a estos parámetros los retornos de filas
de TSX. El control necesario solo usa el certificado y aritmética
entera. El [registro](tiras_hasta_seis_caidas.log) se reproduce
con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_tiras_hasta_seis_caidas.py | diff - tiras_hasta_seis_caidas.log
~~~
