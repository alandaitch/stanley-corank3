# Un orden de las parejas sin reserva de centros

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultados

Sea $N$ un matroide de rango tres sin lazos.
En su simplificación, con las multiplicidades como pesos, sea
$A$ una recta. Sus puntos se llaman centros y los otros $e\ge2$
puntos son los exteriores, de pesos $b_i$.
Cada centro agrupa los exteriores según las rectas por él distintas
de $A$. Es simple si todos sus grupos son unitarios en cardinalidad.

**Teorema candidato ODP1, a mano.** Supongamos que toda recta
sin centro tiene dos puntos. Supongamos además que cada centro
tiene a lo sumo un grupo no unitario y que, cuando lo tiene, es
una pareja. Entonces el vector $h$ de independientes de $N^*$ es
una O-sucesión pura. Los pesos son arbitrarios y no se requiere
ningún centro simple.

Como ampliación con reserva usamos las listas de
[Sectores](SECTORES_CON_EXTERIORES_GRANDES.md), SEG.
Son las de los centros no simples y las de las rectas sin centro
de al menos tres puntos. Las de estas últimas usan la recta como
grupo y los demás exteriores sueltos. Las bases de las listas son
los pesos de los centros respectivos, o cero si no hay centro.
Pongamos $P=\binom e2$ y fijemos $c\ge1$. Numeremos los exteriores
por pesos no crecientes. Llamemos grandes a los de peso mayor que
$c$ y pequeños a los demás. Sea $r\ge2$ el número de grandes.

**Teorema candidato ODP2, a mano.** Supongamos que cada lista
que tenga dos grandes juntos en un grupo cumple lo siguiente.

* Uno de los grupos es una pareja de grandes.
* Todos los demás grandes están en grupos unitarios.
  Los grupos de pequeños son arbitrarios.

Si hay al menos
$$
             P+1+P\left(2+P+\sum_{i=2}^e
                            \left\lceil b_i/c\right\rceil\right)       \tag{1}
$$
centros de pesos en el intervalo $[c,b_r]$, el vector $h$ de
independientes de $N^*$ es una O-sucesión pura.
Las listas sin dos grandes juntos en un grupo pueden ser
cualesquiera. En particular se permiten tantas listas con dos
grandes en una pareja como permita la geometría.

## 2. Regla para un perfil de columnas

Seguimos la reducción de
[Transversales acotadas](TRANSVERSALES_ACOTADAS.md), §2, sin
exigir cotas de masa. Fijamos un centro $p$. Cada recta por
$p$ sin el propio $p$ es un rayo. Dejamos el rayo
$A\setminus\{p\}$ al final. Su masa es $D$.
En el tablero, cada rayo anterior da una franja de ancho su
masa y alto la suma de las masas posteriores. El orden de los
rayos es libre. Numeramos las celdas desde uno. La edad es la
menor distancia a una marca avanzando arriba o a la derecha.
Basta obtener como histograma de edades la suma de
$$
        T(L)=\frac{|L|-1-\sum_{x\in L}z^{a_x}+z^{w(L)}}{(1-z)^2}     \tag{2}
$$
sobre las rectas que evitan a $p$, con pesos $a_x$ y masa $w(L)$.
Usamos la misma notación en cualquier conjunto no vacío de puntos.
Escribimos $[u]=1+\cdots+z^{u-1}$, $[0]=0$.
Para una pareja de pesos $u,v$ se tiene $T=[u][v]$.

Tomemos una columna de ancho $b_i$ por exterior, admitiendo
columnas consecutivas en un mismo rayo. Los perfiles de alturas
$H_i$ que usamos cumplirán
$$
                   0\le H_i-H_{i+1}\le b_{i+1}.                   \tag{3}
$$
Al pasar de un perfil a otro añadimos un rectángulo en cada
columna cuya altura aumenta y marcamos la esquina superior
derecha de ese rectángulo. Su contribución al histograma es el
producto de los corchetes de sus lados.

En efecto, por (3) se aplica la regla de
[Nivelar escaleras](NIVELAR_ESCALERAS.md), NDE, §2.
La suma del extremo derecho de la columna y su altura es no
decreciente al avanzar a la derecha, así como al cambiar al
perfil siguiente en la misma abscisa. Las marcas anteriores
no pueden servir a celdas nuevas por la monotonía del perfil.
La distancia dentro de cada rectángulo a su marca es por ello
mínima en la unión. Sumar una misma altura a todo el perfil
no afecta (3).

### Un paso por pareja

Primero supongamos que todos los rayos exteriores son unitarios
y que $b_1\ge\cdots\ge b_e$. Para cada pareja $i<j$ tenemos
un número $d_{ij}\ge0$.
El paso de esa pareja añade $d_{ij}$ a todas las alturas y
además $b_j$ a la altura de $i$.

Partimos de un perfil horizontal. Hacemos los pasos en el orden
$$
              j=2,\ldots,e,\qquad i=j-1,j-2,\ldots,1 .              \tag{4}
$$
Sin contar las alturas comunes, al empezar $j$ las alturas
de $i<j$ son $\sum_{i<k<j}b_k$ y las demás son cero.
Al ir añadiendo $b_j$ en (4), las diferencias ya completas
dentro del prefijo valen $b_{i+1}$. La diferencia nueva en la
frontera donde la columna derecha ya recibió el incremento y
la izquierda aún no es $b_{i+1}-b_j\ge0$.
La separación entre $j-1$ y $j$ vale $b_j$ desde el primer paso
de la ronda. Resulta (3) en todo momento, y al terminar la parte
de altura por encima de las alturas comunes es la requerida por
las sumas de pesos posteriores.

Para $d=d_{ij}$ el histograma del paso es
$$
           [d+b_j][b_i]+[d]\sum_{k\ne i}[b_k]
           =[d][b_i+b_j]+[b_i][b_j]+[d]\sum_{k\notin\{i,j\}}[b_k].
                                                                      \tag{5}
$$
Los dos primeros sumandos de la derecha dan $T$ de la terna de
pesos $d,b_i,b_j$ si $d>0$. Con $d=0$ queda solo el producto de
la pareja.

## 3. Prueba de ODP1

Si hay un centro simple lo tomamos como $p$.
Todos los rayos exteriores son unitarios. Ponemos al pie capas
por los otros centros simples, una de altura el peso de cada
centro, con los rectángulos del §2. Para cada pareja tomamos
$d_{ij}$ igual al peso de su centro si lo tiene y cero si no.
Los centros no simples aparecen una sola vez por hipótesis.
Con (4) se obtiene el tablero requerido, pues las alturas comunes
suman $D$. La cuenta de (5) y las capas iniciales dan (2)
para todas las rectas necesarias.

Supongamos ahora que no hay centros simples.
Llamemos usados a los exteriores de las parejas de los centros.
Elegimos un usado de peso máximo entre los usados y tomamos como
$p$ un centro cuya pareja lo contenga. El rayo de esa pareja
irá primero y usaremos dentro de él dos columnas. Numeremos
su pareja como $1,2$, con el usado elegido en segundo lugar.
Los demás exteriores, desde el tercero, van en orden de peso
no creciente. En particular $b_j>b_2$ para $j\ge3$ solo
es posible si $j$ no es usado.

No se cuenta la pareja $1,2$ porque su recta pasa por $p$.
Para cada $j\ge3$ hacemos los pasos de $i=j-1$ hasta $3$ en
orden decreciente. Al final de esa ronda incorporamos los de
$1,j$ y $2,j$ como sigue.

* Si $b_j\le b_2$ hacemos primero $1,j$ y después $2,j$.
* Si $b_j>b_2$ ambas bases son cero y aumentamos simultáneamente
  en $b_j$ las dos primeras alturas. Usamos una esquina en
  cada columna, de modo que se suman los productos de ambas
  parejas.

Al empezar y terminar cada ronda las dos primeras alturas son
iguales. Durante ella la única diferencia posible entre ellas
es $b_j$ en el primer caso, permitida por $b_j\le b_2$.
Para las columnas desde la segunda vale el mismo cálculo de (4)
porque solo se usa el orden no creciente desde el índice tres.
Se conserva por tanto (3).
Al final, en las dos columnas del primer rayo la altura común es
$D+\sum_{j\ge3} b_j$, como requiere el tablero. Todos los demás
rayos exteriores son unitarios. Las cuentas son las de (5)
y se han incluido exactamente las rectas que evitan a $p$.
Esto prueba ODP1. $\square$

## 4. Prueba de ODP2

Retomemos el orden no creciente de todos los exteriores.
La reserva de (1) permite elegir un centro simple $p$ y ejecutar
la construcción inicial de SEG1. Ponemos primero las capas por
centros simples sobrantes, luego los tramos por sectores de
SEG, §3, para las listas que no tienen dos grandes juntos en
un grupo. Se mantiene el índice uno primero y se usan los
cambios de orden de SEG, §2.

Quedan las listas con una pareja de grandes.
En la parte que sigue usamos en las primeras $r$ posiciones
los grandes en orden de peso no creciente. Para llegar a ese
orden y al primer orden deseado de los pequeños hacemos un
último cambio de los de SEG, §2, si hace falta. Ejecutaremos
(4) entre los grandes. Usamos $d_{ij}$ igual a la base de la
lista de la pareja si la hay y cero si no la hay.
Cada lista restante tiene base positiva, pues una lista de
recta libre de al menos tres puntos no puede tener una pareja
como grupo.

### Construcción de los pasos

Llamaremos sector derecho al intervalo formado por el último
grande y los pequeños. El último grande, de índice $r$, no
recibe nunca incremento de pareja en (4), solo alturas comunes
con los pequeños.

Si no hay lista hacemos el paso de base cero, aumentando en
$b_j$ la altura de la columna $i$ y marcando su esquina.
Si hay lista operamos de la siguiente manera.

* En el sector derecho hacemos un tramo de
  [Tapas entre grupos](TAPAS_ENTRE_GRUPOS.md), TEG,
  de base $d=d_{ij}$. Se consideran los grupos de pequeños y
  se trata el exterior $r$ como unitario, incluso si $j=r$.
  Se usa todo el sector como conjunto $S$, empezando por $r$
  y siguiendo por los grupos de pequeños en orden consecutivo.
  Los pesos de los centros simples de protección e intercambios
  están entre $c$ y $b_r$. El sector puede consistir solo
  en $r$, caso en que no hay intercambios.
* A la izquierda del sector derecho, cada capa de protección o
  de intercambio de ese tramo da una capa ordinaria, de la
  misma altura en todas las columnas. Concretamente, luego
  de la protección al pie se añaden los rectángulos de alturas
  $d$ y, para $i$, $d+b_j$. Encima se añaden las capas
  ordinarias correspondientes a los intercambios y al cierre.

### Contactos

Las primeras $r-1$ columnas cumplen (3), incluidos los pasos
de altura común. En el sector derecho se aplica TEG, cambiando
el orden de los pequeños entre el cierre de un tramo y la
protección del siguiente si se necesita. Esto es válido porque
se conserva el primer ancho $b_r$ y los restantes no exceden $c$.
El orden de los pequeños en la primera protección es el elegido
para entrar a esta parte de la construcción.

Para el contacto entre ambas zonas, midamos las alturas de las
columnas en relación con el nivel común alcanzado en el sector
derecho. En la columna $r-1$ la diferencia de nivel antes y
después de cada paso está entre cero y $b_r$ por (3).

Consideremos las celdas añadidas en el borde derecho de esa
columna. En las capas ordinarias suben a lo sumo $b_r-1$ pasos
hasta su marca. En el sector siguiente toda abscisa de marca
dista al menos $b_r$ del borde, por la observación sobre el
primer elemento del sector en SEG, §3.
Para el rectángulo del paso de base $d$, sea $Y$ la altura
común al terminar la protección al pie. Las nuevas celdas
están estrictamente encima de $Y$ y su esquina tiene altura
a lo sumo $Y+d+b_r$. Cualquier marca del sector derecho que
puedan alcanzar tiene altura al menos $Y+d$ y además exige
un avance horizontal de al menos $b_r$. Esto también sirve
en un paso sin lista con $d=0$, midiendo $Y$ justo antes
del paso. De este modo ninguna marca del sector derecho acorta
las edades en el borde. Siempre que una marca del sector derecho sea alcanzable
desde una columna anterior, la misma fila llega al borde de
la columna $r-1$. Desde la celda de partida es alcanzable
también el destino ya verificado para esa celda del borde.

### Cierre y cuenta

Al terminar las rondas la parte de las alturas por encima de
la masa $D$ de los centros distintos de $p$ es
$\sum_{i<j\le r} b_j$ en cada columna de índice $i\le r$
y cero en las columnas de los pequeños. Falta agregar la
escalera de las parejas cuyo segundo índice es pequeño,
usando el último orden de ese sector. Lo hacemos como en
NDE, §5, desde el último pequeño al primero.
En el paso del pequeño $j$ se agrega un rectángulo de altura
$b_j$ en cada columna anterior. Esta construcción mantiene
(3) en el perfil completo. Sus marcas tampoco acortan las
edades de la parte anterior. En efecto, al terminar las rondas
hay una marca en la esquina superior derecha de cada columna.
Desde cualquier celda, toda marca alcanzable del cierre está a
la altura de una de esas esquinas o por encima. Si su columna
ya tenía esa fila, basta comparar con su esquina. Si no, la
suma de coordenadas del nuevo destino es al menos la de la
esquina de la columna propia, por (3) en el perfil inicial
del cierre.

En cada paso con lista, por (5) y TEG la contribución de la
base y los intercambios, descontadas las capas de centros
simples, es
$$
           \sum_G \big([d][w(G)]+C(G)\big)+[b_i][b_j] ,
$$
con la notación de TEG. En efecto el sector derecho cuenta a
$r$ como unitario y el incremento en $i$ lo incorpora si es
el otro integrante de la pareja. Se usa $C(\{i,j\})=0$.
Los pasos sin lista dan solo el producto de la pareja.
Así se cubren todas las parejas de grandes y con el cierre
se añaden las restantes. Se obtiene el histograma del §2 de
SEG con los productos de todas las parejas.

Finalmente el total de listas reales no supera $P$. Cada una usa
a lo sumo $2+P$ centros reservados, sea en los tramos iniciales
o en los de este apartado. Los cambios de orden de SEG se hacen
solo entre los tramos iniciales y al pasar a las rondas,
a lo sumo $P$ veces. No se usa ningún centro reservado en
los pasos sin lista. Esto comprueba el presupuesto (1) y
termina la prueba de ODP2. $\square$

## 5. Control auxiliar

El [programa](control_orden_de_parejas.py) usa la generación de
sectores del [control de SEG](control_sectores_con_exteriores_grandes.py).
Verifica ODP1 en 24 tableros con centro simple y 108 con rayo
doble. Se ejecutaron 252 pasos que actualizan simultáneamente
las dos primeras columnas. En ODP2 se recorrieron 75 tableros
con dos a seis grandes y hasta cuatro pequeños, incluidos
408 tramos de sector derecho.
Las edades calculadas por la regla de sucesoras en 4 207 305
celdas dieron en todos los casos el numerador que se obtiene
directamente de las rectas que evitan a $p$.

El [registro](orden_de_parejas.log) se reproduce con Python 3.12
y aserciones activas.

~~~sh
python3 -B control_orden_de_parejas.py | diff - orden_de_parejas.log
~~~
