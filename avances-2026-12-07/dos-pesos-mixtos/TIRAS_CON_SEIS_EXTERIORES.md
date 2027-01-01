# Tiras con seis exteriores y la recta larga para cuatro caídas

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultados

Sea $N$ de rango tres sin lazos, con $m$ puntos en su
simplificación. Los pesos son las multiplicidades de las clases
paralelas. Sean $n$ el peso total, $r=n-3$ y $h$ el vector del
complejo de independencia de $N^*$. Las rectas incluyen las de dos
puntos.

Fijemos una recta $A$. Llamamos centros a sus puntos.
Los $e$ puntos fuera de $A$ forman el conjunto $Q$ de exteriores.
Sus pesos son $b_1,\ldots,b_e$, con suma $K$ y máximo $b_*$.

**Teorema TSX1, candidato asistido por cómputo.**
Fijemos $K$ y una constante $J$. Supongamos $e\ge6$ y que se
cumplen las dos condiciones siguientes.

* Hay un centro $p$ tal que todos los puntos salvo a lo sumo $p$
  tienen peso a lo sumo cinco.
* Entre los centros distintos de $p$ hay a lo sumo $J$ de peso
  $d$ con $d+b_*>6$.

Entonces para $m$ suficientemente grande en función de $K,J$,
el vector $h$ es una O-sucesión pura. Se permite cualquier
peso de $p$.

**Corolario candidato.** Si
$$
              h_{r-5}\le h_{r-4}>h_{r-3},
$$
para $m$ suficientemente grande el vector $h$ es una O-sucesión
pura. Los pesos son arbitrarios. No se da umbral explícito.

Demostremos primero la reducción del corolario. Ante una sucesión
de contraejemplos con $m\to\infty$, elijamos cada vez una recta
$A$ con la mayor cantidad de puntos. El mínimo $e$ queda acotado
por [Borde de tres por tres](BORDE_DE_TRES_POR_TRES.md), en
adelante BT. Si $e\le5$ vale
[Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).
Si hay un punto de peso al menos seis, tomémoslo como $p$.
Por [Contacto](CONTACTO_Y_TRES_CAIDAS.md), CT, §1, toda recta
que lo evita tiene masa a lo sumo seis. Como $A$ tiene más
de seis puntos para $m$ grande, contiene a $p$. Cada otro
punto está en alguna recta que evita a $p$, por rango tres.
Así su peso es a lo sumo cinco. Cada centro distinto de $p$
cumple $d+b_*\le6$ usando la recta con un exterior de peso
máximo.

Si todos los pesos son a lo sumo cinco, usemos cualquier $p$
de $A$. Por [Diferencias](DIFERENCIAS.md), §2, o
[Cuatro caídas con dobles](CUATRO_CAIDAS_CON_DOBLES.md), (1),
$$
                  \sum_L (w_L-6)_+\le n-6 ,
$$
con $w_L$ la masa de la recta $L$. Al quitar el término de
$A$ queda a lo sumo $K$. Las rectas de los centros con un exterior
fijo de peso máximo son distintas entre sí y distintas de $A$.
Así hay a lo sumo $K$ excepciones. Como en ambos casos $K\le5e$,
pasando a una subsucesión resulta aplicable TSX1.

## 2. La tira y las edades

Para probar TSX1 tomemos una sucesión hipotética de contraejemplos.
Pasemos a una subsucesión con los pesos de $Q$ fijos.
Usamos CT, §2, con el punto $p$. Un rayo es una recta por $p$
sin el mismo punto. Ordenemos al final el rayo $A\setminus\{p\}$,
de masa $D$. El tablero de CT usa franjas de anchos las masas de
los rayos, de izquierda a derecha, y alturas las sumas de las
masas posteriores. Es la unión de una tira rectangular de ancho
$K$ y alto $D$ y, encima, la escalera de los demás rayos.
La escalera tiene área acotada. Ninguna celda tiene abscisa
mayor o igual a $K$. Las coordenadas empiezan en cero.

La edad es la menor distancia a una marca avanzando a la derecha
o hacia arriba. Por CT basta marcar el tablero de manera que
todas las edades sean finitas y su histograma sea
$$
        q=\sum_{L\not\ni p} T(L),\qquad
        T(L)=\frac{|L|-1-\sum_{x\in L}z^{a_x}+z^{w_L}}{(1-z)^2},
                                                                    \tag{1}
$$
donde $a_x$ es el peso de $x$. Se usa solo el criterio de CT,
sin imponer ninguna cota de masa a las rectas. Con
$[d]=1+z+\cdots+z^{d-1}$, el término de una recta de dos puntos
es el producto de sus dos factores. En general $T(L)(1)$ es la
suma de los productos de pesos sobre los pares de puntos de $L$.
Esto da $q(1)$ igual al área del tablero, pues los pares
considerados son exactamente los de rayos diferentes.

Llamemos simple a un centro distinto de $p$ cuyas rectas con
los exteriores solo contienen dos puntos. Hay a lo sumo
$\binom e2$ centros distintos de $p$ que no son simples,
pues cada uno de ellos determina algún par exterior y la
recta del par corta a $A$ en a lo sumo un punto.
Cada centro simple de peso $d$ aporta
$$
                            [d]\sum_i[b_i].                       \tag{2}
$$
Tras pasar a una subsucesión, para cada peso la cantidad de
centros simples queda acotada o tiende a infinito.
Sea $c$ el mayor peso para el que tiende a infinito.
Tenemos $c+b_*\le6$. Definamos
$$
          a=\min(c,b_1,\ldots,b_e),\qquad B=c+b_*-2 .
$$
En particular $a\le3$, $2a-2\le B\le4$ y $K\ge6a$.
Denotemos por $q'$ la suma restante en (1) al retirar (2) de
todos los centros simples de peso a lo sumo $c$.
Hay un número acotado de términos restantes, todos de masa
acotada. Escribimos $O(1)$ para cantidades uniformemente
acotadas a lo largo de la subsucesión.

Separaremos los problemas de las edades iniciales, las superiores
a $B$ y las intermedias. Para $1\le j<a$ llamamos déficit a
$$
                    d_j(v)=(j+1)v_0-v_j .
$$
Como en [Dos marcas por bloque](DOS_MARCAS_POR_BLOQUE.md),
DMB, §1, una pieza con marcación será admisible si las edades
no superan $B$ y los triángulos iniciales de radio $a-1$ de las
marcas son internos y disjuntos. Estos triángulos contienen
los desplazamientos hacia abajo e izquierda en menos de $a$
pasos. La condición de los triángulos equivale a la anulación
de todos los déficits. Para $a=1$ esta condición es vacía.
En la unión de piezas con triángulos internos se suman los
déficits, aun si dentro de una pieza se superponen triángulos.
En efecto las celdas alcanzables en menos de $a$ pasos desde
abajo e izquierda se contabilizan por separado en cada pieza.
Las edades pueden disminuir en la unión, pero se conservan las
cuentas hasta el índice $a-1$.

## 3. Cambios de histograma con seis exteriores

En una parte larga de la tira se repiten bandas de alto $c$.
En cada una dividimos el ancho $K$ según los pesos de los
exteriores en algún orden fijo. Marcamos la esquina superior
derecha de cada rectángulo de esa cuadrícula. La distancia
a la esquina propia es mínima porque las divisiones verticales
son comunes y las horizontales también. Se obtiene (2) con
$d=c$. Llamamos a esto la marcación de partida.

**Afirmación.** Podemos realizar, en una cantidad acotada de
bandas por cambio fijo, cualquier cambio en el retículo
$$
 \mathcal L=\left\{v\in\mathbb Z^{B+1}:
        \sum_j v_j=0,\qquad v_j=(j+1)v_0\ \ (1\le j<a)\right\}.
                                                                    \tag{3}
$$
Los cambios se hacen en zonas disjuntas y se suman.
Las edades en ellas siguen acotadas por $B$. En esta afirmación
las bandas por encima y por debajo se mantienen en la marcación
de partida, con espesor al menos $B+1$. Elegiremos una vez el
orden de los exteriores. Cuando $c=1$ usamos antes un reordenamiento
de los rectángulos en una tira de igual área, explicado abajo.

### Períodos de ancho pequeño

Supongamos $c\ge2$ y $a\le2$.
Tomemos seis exteriores que incluyan pesos mínimo y máximo.
De esos seis elegiremos una sublista $U$ y otro peso $g$.
Se empieza el orden por $U$, inmediatamente seguido por $g$.
Solo alteraremos marcas en las primeras $\sum U$ columnas.
El peso $g$ suministra la columna siguiente con sus edades
conocidas. Las columnas más a la derecha no pueden usar las marcas
alteradas.

Sea $o(x)$ la distancia horizontal desde $x$ al extremo derecho
de su intervalo de $U$. Para hacer un cambio elegimos un alto
$h$ múltiplo de $c$. En la fila inmediatamente superior,
que es la inferior de la banda siguiente, las edades son
$$
                          o(x)+c-1 .
$$
Tomamos ordenadas locales desde cero. En la columna inmediatamente
a la derecha las edades en la fila $y$ son $g-1+c-1-(y\bmod c)$.
Con esos datos calculamos cada edad en el rectángulo alterado,
de arriba abajo y de derecha a izquierda. Una marca da cero y
en otra celda se suma uno al mínimo de las edades de las dos
sucesoras. Exigimos que la fila inferior repita exactamente las
edades $o(x)+c-1$. Así ninguna celda inferior cambia su edad.
Esto permite concatenar los cambios.

El [certificado](piezas_tiras_con_seis_exteriores.txt), después
de su primera línea, contiene 206 períodos agrupados en 31 listas
según $(c,U,g)$. Una línea da $c$, los pesos de $U$ como dígitos
consecutivos, $g$ y una máscara hexadecimal por fila, de abajo
arriba. El bit de valor $2^x$ indica una marca en la columna $x$.
Se comprueban los siguientes hechos por aritmética entera.

1. Para cada uno de los 119 multiconjuntos de seis pesos con
   $2\le c\le5$, $c+b_*\le6$, $a\le2$, contando por separado
   los distintos $c$, hay una lista permitida. Se comprueba que
   $\max U=b_*$ y $\min(c,\min U)=a$.
2. Cada período cumple las condiciones de borde indicadas,
   tiene edad máxima a lo sumo $B$ y su cambio está en (3).
3. Para cada lista las sumas con multiplicidades enteras
   **no negativas** de sus cambios llenan todo (3).

Para el último control usamos las coordenadas $0,a,\ldots,B-1$.
La notación significa el índice cero y los índices de $a$ hasta
$B-1$, omitiendo este intervalo si es vacío. Son coordenadas
enteras libres porque la última cuenta se obtiene por el área.
En dimensión $s$ se comprueba que el máximo común divisor de los
menores de orden $s$ es uno. Así el retículo generado es todo
$\mathbb Z^s$. También se comprueba que al fijar cualesquiera
$s-1$ vectores, los determinantes completados con uno más son
todos nulos o tienen ambos signos.

Esta segunda prueba dice que el cono positivo es todo el espacio.
En efecto, de haber un funcional de soporte no nulo podríamos
hacer que se anulase en $s-1$ vectores independientes. Mientras
se anule en un espacio generado de dimensión menor, perturbamos
el funcional en una dirección independiente que siga anulando
esos vectores. Elegimos el signo y avanzamos hasta el primer cero
nuevo, manteniendo la no negatividad. El nuevo vector aumenta
la dimensión porque antes tenía valor positivo. Así se
contradiría el control de los signos.
En particular el opuesto de cada generador es combinación
no negativa racional de los generadores, tomando una expresión
con soporte linealmente independiente. Al quitar denominadores
obtenemos el opuesto de un múltiplo positivo. Añadiendo copias
del generador original obtenemos su opuesto. Esto justifica
las multiplicidades no negativas.

### Centros de peso uno

Si $c=1$ y $b_*=1$ no hay cambios que hacer, pues $B=0$.
Para $b_*\ge2$, agrupamos las bandas de partida de $K$ en $K$.
Por grupo podemos usar una capa de alto $b_i$ para cada exterior,
de ancho $K$, dividida en columnas de ancho uno, con toda su
fila superior marcada. Aporta $K[b_i]$, como se requería.
El orden de estas capas puede elegirse libremente, pues la
marca propia está directamente encima en cada columna.
Juntamos todas las capas de alto $b_*$ al pie del reemplazo.
La primera queda intacta con sus $B+1$ filas. Su fila inferior
tiene edad $b_*-1$, así que no acorta ninguna edad de las
bandas de partida situadas abajo. En estas capas usamos el caso
anterior con $c$ reemplazado por $b_*$ y con $K$ anchos iguales
a uno. El retículo y la cota $B$ son los mismos. Sobran a lo
sumo $K-1$ bandas originales, que pueden quedar fuera de la
zona de cambios.

### Tres por tres

Para $a=3$ necesariamente $c=b_i=3$ para todo $i$.
Se tiene $K\ge18$ y $B=4$. Las coordenadas libres son $0,3$.
Las piezas M0 y M3 de BT, §2, de lados 18 y 15 dan cambios
$(1,0)$ y $(0,1)$. La primera línea del certificado da una
pieza X de ancho 18 y alto 84, con las máscaras en el mismo
formato después del nombre. Su histograma es
$$
                         (167,334,501,334,176),
$$
por lo que el cambio es $(-1,-2)$. Estas tres piezas generan
todos los cambios con multiplicidades no negativas.
Se insertan alineadas con los cuadrados de lado tres.
En cada una las edades son al menos dos en los bordes izquierdo
e inferior y a lo sumo tres en los bordes derecho y superior,
como en BT. Lo mismo vale en los cuadrados de lado tres sin
alterar. Por ello las edades no se acortan entre piezas.
Esto completa la afirmación.

## 4. La parte de masa acotada

Queremos realizar los déficits y las cuentas de edades superiores
a $B$ de $q'$ en bandas horizontales de ancho $K$ y altura acotada.
Las demás cuentas las ajustaremos con el §3.

Cada término $T(L)$ de $q'$ proviene de exteriores de masa total
$w\le K$ y de a lo sumo un centro de peso $d$, donde ponemos $d=0$
si no hay centro. Siempre $0\le d\le5$. Pongamos $l=w+d-2$.
Para $j>B$ la cuenta de edad $j$ de este término es
$$
             (l+1-j)_+-(d-1-j)_+
               =\min\{w,(l+1-j)_+\}.                              \tag{4}
$$
En efecto $b_i\le B+1$ implica que $(j+1-b_i)_+=j+1-b_i$
para todos los exteriores de la recta. El desarrollo de (1)
da entonces
$$
             w-(j+1-d)_+ + (j+1-w-d)_+ ,
$$
también para $d=0$. Esta expresión equivale a (4).

Para $1\le j<a$ el déficit de este término es
$$
              \begin{cases}
                  (j+1-d)_+ & \text{si hay centro},\\
                  0 & \text{si no lo hay}.
               \end{cases}                                      \tag{5}
$$
En efecto todos los exteriores pesan al menos $a$, y $w_L\ge a$.
Calcularemos (4) y (5) en bandas separadas.

### Rellenos disponibles

Necesitamos las siguientes marcaciones admisibles.

* Para $a=1$ podemos marcar todas las celdas.
* Para $a=2$ cualquier rectángulo de lados al menos cinco admite
  máximo dos por DMB1. También sirve uno de lados pares con los
  cuadrados de lado dos. Si $B\ge3$, basta que los dos lados
  sean al menos dos. Se dividen en sumandos dos y tres.
  Para $2\times3$ y su traspuesto sirve una sola marca, y en
  $3\times3$ sirven $(1,1),(2,2)$.
* Para $a=3$ podemos llenar cualquier rectángulo de lados al
  menos doce por las piezas R de BT, §2, y uno de lados múltiplos
  de tres con cuadrados de lado tres. También se puede usar
  ancho nueve y alto arbitrario suficientemente grande.
  En efecto $9\times20$ se divide en anchos cuatro y cinco,
  con los bloques $4\times5$ y $5\times4$ de DMB1.
  También se llena $9\times3$. Todo entero suficientemente
  grande es suma de treses y veintes.

En particular podemos llenar la escalera sobre la tira.
Si $a=2$ y $B=2$ todos los pesos exteriores son dos, luego
las masas de los rayos son pares. Para $a=2$ y $B\ge3$ los
rayos tienen masa al menos dos. Para $a=3$ sus masas son
múltiplos de tres. En cada caso se particiona la escalera
en los rectángulos correspondientes a los pares de rayos.

### Déficits

Para realizar (5) cuando $1\le d<a$ usamos DMB2.
En un rectángulo de ancho $a+d$ y alto $a$ marcamos
$(a-1,a-1)$ y $(a+d-1,a-1)$. Los triángulos iniciales
quedan dentro. El histograma es $[a]^2+[a][d]$, con los
déficits indicados y edad máxima a lo sumo $B$.
Ponemos encima de este rectángulo uno o más bloques
de DMB1 de igual ancho y alto $2a-d$ hasta alcanzar
una altura suficientemente grande. Al costado queda un
rectángulo de ancho $K-a-d$, al menos nueve para $a=2$
y al menos trece para $a=3$. Los rellenos del párrafo
anterior completan la banda. El número de bandas y
sus alturas son $O(1)$.

## 5. Triángulos truncados en el borde derecho

Supongamos $l>B$ en (4).
Construiremos una banda de altura $P$ suficientemente grande
con esos valores a partir de $B+1$, sin déficits.
Lo haremos junto al borde derecho del tablero, prolongando
la idea de [Islas de cola convexa](ISLAS_DE_COLA_CONVEXA.md).
Queremos que las cuentas superiores a $B$ se mantengan al
poner más bandas arriba y abajo.

Para $a=1$ usemos las últimas $w$ columnas. En coordenadas
locales $0\le x<w$, $0\le y<P$ marcamos todas las celdas
con $x+y\ge l$. Marquemos también las demás columnas de la
banda por completo. Tomamos $P>l$. En las últimas columnas
las edades son $(l-x-y)_+$, pues se puede subir en la
misma columna hasta la diagonal $l$. No se puede salir
por la derecha. Esto da (4).

Para $a=2,3$ elegiremos un ancho $W\le K$ y lo colocaremos
también contra el borde derecho. Usaremos abscisas de marcas
$$
                x_0,\ x_0+a,\ \ldots,\ W-1
$$
y dentro de cada una de esas columnas pondremos las marcas
$$
           (x,l-x+ia),\qquad 0\le i\le(x-x_0)/a .                 \tag{6}
$$
El rectángulo ocupado tiene alto $H=l-x_0+1$.
Las condiciones que usaremos son
$$
\begin{gathered}
  a-1\le x_0\le\min(a,B-a+1),\qquad W\le l-a+2,\\
  W=w\ \text{si }d>B+2,\qquad W\ge l-B\ \text{si }d\le B+2.
\end{gathered}                                                     \tag{7}
$$
La ordenada inicial de la última columna es $l-W+1\ge a-1$.
Los triángulos son por tanto internos y disjuntos, por separación
de las abscisas y de las ordenadas en cada columna.
Desde una celda se toma la primera columna de (6) a su derecha
o en la propia abscisa. El avance horizontal es a lo sumo $x_0$.
Si la celda está a la altura de la primera marca de la columna
o más arriba, el avance vertical es a lo sumo $a-1$, pues todas
las columnas acaban en la misma fila superior. La edad es a
lo sumo $B$. Por debajo de la primera marca de su columna de
destino la edad es $l-x-y$ en las coordenadas locales de la
celda, ya que las sumas de coordenadas de las marcas son
al menos $l$ y se alcanza esa diagonal.

Así las celdas de edad mayor que $B$ son exactamente las de
$x+y<l-B$. Todas las ordenadas necesarias están presentes,
pues $H\ge l-B$. Al contar cada diagonal se obtiene
$\min\{W,(l+1-j)_+\}$. Por (7) coincide con (4) en $j>B$.
Completamos la banda con un rectángulo admisible encima de
ancho $W$ y alto $P-H$, y otro a la izquierda de ancho
$K-W$ y alto $P$, salvo si es vacío.
Ninguna marca de la izquierda es alcanzable desde (6).
Arriba las marcas tienen ordenada local al menos
$H+a-1=l+a-x_0\ge l$. Elegimos $P>l$.
Así ni las otras partes de la banda ni los añadidos
exteriores pueden acortar las edades superiores a $B$.
En las demás partes no aparecen nuevas edades altas.

### Elección de los tamaños

Para $a=2$, $B=2$ tenemos $K,w$ pares.
Si $d>B+2$ tomemos $W=w$ y en otro caso el menor entero par
al menos $l-2$. En el segundo caso $0<l-2\le w$, por lo que
$W\le w$. Se cumple $W\le l$ en ambos casos.
Se toma $x_0=1$.

Para $a=2$, $B\ge3$ siempre $d\le B+2$.
Si $l\ge K$ tomemos $W=K$ porque $l-B\le w\le K$.
Si $l<K$ elijamos
$$
         \max(2,l-B)\le W\le l,\qquad
                      W\notin\{3,K-1,K-3\}.
$$
Para $l-B\le2$ sirve dos, pues $K\ge12$.
En otro caso el intervalo tiene al menos cuatro enteros.
Si $W$ es par tomemos $x_0=1$, y si es impar $x_0=2$.
En ambos casos se tiene (7).
Para $a=2$ en cualquiera de estas elecciones los dos
anchos $W$ y $K-W$, si son positivos, son pares o al menos
cinco. A lo sumo uno es menor que cinco.
Elegimos la paridad de $P$ para que la altura de ese
rectángulo pequeño sea par si existe. Así se aplican los
rellenos del §4.

Para $a=3$ se tiene $B=4$, $d\le5$ y $w$ múltiplo de tres.
Tomemos $x_0=2$ y $W$ el menor múltiplo de tres al menos
$l-4$. Entonces $W\le w$, $W\le l-2$ y vale (7).
Los dos anchos suman $K\ge18$ y son múltiplos de tres.
Si uno mide tres o seis, el otro mide al menos doce.
Elijamos $P$ para que la altura del más angosto sea
múltiplo de tres en ese caso. Para los anchos de al menos
nueve sirven todas las alturas suficientemente grandes por
el §4. Quedan cubiertas todas las posibilidades.
Las alturas de las bandas pueden elegirse $O(1)$ porque
$K$ es fijo y $l\le K+3$.

## 6. Ensamblaje y verificación

Hay una cantidad que tiende a infinito de centros simples
de peso $c$. Denotémosla por $t$. En la parte inferior de la
tira dispongamos bandas de alto $d$ para todos los centros
simples de peso $d<c$. Usamos una banda por centro y la misma
división del ancho $K$ en intervalos $b_i$ que en el §3.
Cada rectángulo lleva su esquina superior derecha.
Pondremos encima muchas bandas de alto $c$ con esa división
antes de hacer cualquier cambio.

Del alto que queda tras las bandas de $d<c$, la parte
correspondiente a los centros simples de peso $c$ es $ct$.
Queda además un alto $E=O(1)$ procedente de los demás centros.
Reservemos en la parte superior de la tira las bandas de los
§§4 y 5 para todos los términos de $q'$. Su alto total $L$
es $O(1)$. Añadamos allí una banda admisible de alto $F$
suficientemente grande pero acotado, elegida con
$$
                       F\equiv E-L\pmod c .
$$
Es posible por los rellenos del §4. Queda en medio una altura
$ct+E-L-F$ múltiplo de $c$ que tiende a infinito.
La llenamos con la marcación de partida del §3.
Si $c=1$ y $b_*\ge2$, hacemos allí también el reordenamiento
indicado. El número de capas de alto $b_*$ disponibles
para los cambios sigue tendiendo a infinito.

Antes de los cambios, el histograma $v$ del tablero satisface
$$
   v(1)=q(1),\qquad v_j=q_j\ (j>B),\qquad
   d_j(v)=d_j(q)\ (1\le j<a),\qquad
   \|q-v\|_\infty=O(1).                                          \tag{8}
$$
En efecto, la primera igualdad es el área y la segunda sale
del §5. Para los déficits, las bandas inferiores de $d<c$
mantienen exactamente sus edades de (2). Los cortes entre
intervalos están alineados y los cambios más arriba quedan
a distancia mayor que $B$. Las demás piezas tienen triángulos
iniciales internos y dan juntos los déficits de $q'$ por
el §4. El caso $a=1$ no requiere comprobar déficits.
Por último la diferencia de altura respecto de $ct$ es
acotada. En las bandas centrales de partida solo pueden
cambiar edades en una vecindad de ancho $B$ de su extremo
superior. Las capas enteras de columnas de ancho uno en el
reordenamiento mantienen sus edades propias y las pocas
bandas sobrantes tienen área acotada. Las bandas de los
§§4 y 5, el relleno adicional y la escalera también tienen
área acotada. Como las cuentas de $q'$ son acotadas, esto
prueba la última cota de (8).

Por (8) la diferencia $q-v$ restringida a los índices de cero
a $B$ pertenece a (3) y toma solo una cantidad finita de valores.
El §3 permite corregirla con una cantidad acotada de períodos
o piezas. Los situamos lejos de los extremos de la zona
de bandas iguales, con separaciones de al menos $B+1$ si
se necesitan. Las edades de borde requeridas son entonces
las de partida. En los períodos se repite la fila inferior
y en el caso de tres por tres se conservan las edades de las
piezas vecinas. No cambian otras cuentas. El histograma final
es $q$, por lo que CT demuestra TSX1. $\square$

### Componente computacional de TSX1

La búsqueda de períodos usó como estado la fila de edades y
la posición de esa fila módulo $c$. Entre las transiciones
permitidas se buscaron retornos que cambiaran el histograma
en las direcciones necesarias. La pieza X se obtuvo también
por retornos de filas, con separación tres.
La prueba depende solo de las máscaras y de las verificaciones
descritas en el §3, además de los resultados citados.

El [programa](control_tiras_con_seis_exteriores.py) comprueba
los 206 períodos con 21 087 celdas y la pieza X con 1 512
celdas. El [registro](tiras_con_seis_exteriores.log)
se reproduce en Python 3.10 o posterior con aserciones activas.

~~~sh
python3 -B control_tiras_con_seis_exteriores.py | diff - tiras_con_seis_exteriores.log
~~~
