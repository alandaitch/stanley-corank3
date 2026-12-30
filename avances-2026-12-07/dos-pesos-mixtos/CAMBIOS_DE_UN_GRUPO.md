# Cambios de un grupo y varias escaleras en paralelo

30 de diciembre de 2026. Prueba candidata a mano.
No hay prueba general. Ningún humano revisó este texto.

## 1. Una recta con grupos de masa grande

Usamos las convenciones de [Nivelar escaleras](NIVELAR_ESCALERAS.md),
NDE. En la simplificación de un matroide $N$ de rango tres sin lazos
los pesos son las multiplicidades. Los puntos de una recta $A$
son centros y los demás forman el conjunto exterior $Q$, con
$e\ge2$ elementos de pesos $b_i$. Sean $K=\sum_i b_i$ y
$b_*=\max_i b_i$. Cada centro reparte $Q$ en los grupos que forman
con él las rectas distintas de $A$. El centro es simple si todos
sus grupos son unitarios en cardinalidad.
Para $B\ne\varnothing$ pongamos
$$
 w(B)=\sum_{i\in B} b_i,\qquad \rho(B)=w(B)-\max_{i\in B}b_i .
$$

**Teorema candidato CDUG1.** Sea $c\ge b_*$. En cada centro
no simple elijamos un grupo distinguido de al menos dos elementos.
Se pide que cada uno de los otros grupos $G$ de ese centro
admita una partición en bloques no vacíos
$$
       G=B_0\sqcup B_1\sqcup\cdots\sqcup B_t,\qquad
       \rho(B_0)\le c,\qquad w(B_j)=c\quad(1\le j\le t).             \tag{1}
$$
Se admite $t=0$. Si hay suficientes centros de peso $c$, el
vector $h$ de independientes de $N^*$ es una O-sucesión pura.
La cantidad suficiente solo depende de $e$. Los demás pesos de
centros son arbitrarios. No se acotan las caídas de $h$.

En NDE1 basta que los grupos no distinguidos tengan $\rho\le c$.
La opción $t>0$ permite que varios grupos del mismo centro
superen ese límite. Por ejemplo, para $c=7$ se permiten dos
grupos formados cada uno por cualquier cantidad de parejas
de pesos tres y cuatro. Si hay dos o más parejas en cada grupo,
ambos tienen $\rho>7$. Los centros simples adicionales pueden
tener todos peso siete.

## 2. Cambiar la contribución de un conjunto

Trabajemos en la tira de ancho $K$ de NDE. Sus columnas,
de anchos $b_i$, se pueden ordenar por separado en cada tramo.
La edad de una celda es la distancia mínima a una marca avanzando
arriba o a la derecha. El histograma de una capa ordinaria de
alto $c$ con marcas en las esquinas superiores derechas es
$[c]\sum_i[b_i]$, con $[r]=1+\cdots+z^{r-1}$ y $[0]=0$.
Decimos que un tramo de alto $mc$ da un cambio $V$ si su
histograma es el de $m$ capas ordinarias más $V$.
Los cambios que construiremos empiezan y terminan con una capa
ordinaria protectora. Dos capas ordinarias sucesivas de alto $c$
admiten el cambio de orden por NDE, §2, pues $c\ge b_*$.

Para conjuntos exteriores no vacíos definimos
$$
 T(B)=\frac{\sum_{i\in B}[b_i]-[w(B)]}{1-z},\qquad
 C(B)=T(B)-\sum_{\{i,j\}\subset B}[b_i][b_j].
$$
Para un punto o una pareja $C(B)=0$. Si $x\notin B$,
$$
 C(B\cup\{x\})-C(B)
        =[b_x]\left([w(B)]-\sum_{i\in B}[b_i]\right).               \tag{2}
$$
En efecto $T(B\cup\{x\})=T(B)+[b_x][w(B)]$.

**Lema candidato CDUG2.** Se pueden hacer los siguientes cambios.

* $C(B)$ para todo $B$.
* $-C(B)$ si $\rho(B)\le c$.
* Los dos signos de (2) si $w(B)\le c$.

Para $C(B)$ usamos NDE, §§3–4, con $L=B$, $d=0$ y los demás
exteriores sueltos. El inicio aporta $T(B)$ y el conjunto de
intercambios descuenta los productos de las parejas de $B$.
Se gastan $2+\binom{|B|}{2}$ capas contando ambas protecciones.
Este uso del tramo es una identidad de histogramas. No hace falta
que $B$ sea el conjunto exterior de una recta.

### El opuesto de (2)

Sea $w=w(B)\le c$. Elegimos el orden $x,1,\ldots,s$ seguido
de los exteriores restantes, con $B=\{1,\ldots,s\}$.
Usamos tres capas de alto $c$ con este orden.
Las dos extremas son ordinarias. En la del medio numeramos las filas
$r=0,\ldots,c-1$ de arriba abajo. Marcamos solo en el borde derecho
de cada columna. Escribamos $H_i=\sum_{j=i+1}^s b_j$.
Ponemos las marcas siguientes.

1. En las columnas posteriores a $B$ y en la columna $s$ marcamos
   la fila cero.
2. En la columna $i<s$ de $B$ marcamos la fila $c-H_i$.
3. En la columna de $x$ marcamos las filas
   $c-w+\sum_{j<i} b_j$ para $i=1,\ldots,s$.

Basta calcular la edad $v$ en el borde derecho de cada columna.
Las demás celdas de esa columna en la misma fila tienen edad $v$
más su distancia horizontal a ese borde. En efecto, cualquier
marca alcanzable está al menos tan a la derecha como el borde.
En él, si no hay marca, tomamos el menor entre la edad de la fila
anterior más uno y la de la columna siguiente más su ancho,
omitiendo la segunda posibilidad si no existe.
La capa superior deja $v=c-1$ en su última fila.

En $B$ las edades de borde, leídas de arriba abajo, son
$$
             H_i,\ldots,c-1,\quad 0,\ldots,H_i-1 .
$$
La última columna de $B$ es ordinaria. En las anteriores la
fórmula se verifica de derecha a izquierda usando
$H_i=H_{i+1}+b_{i+1}$. Antes de la marca propia la columna
siguiente permite la primera rampa y después nunca la acorta
en el segundo tramo. En $x$ obtenemos
$$
             w,\ldots,c-1,\quad
             0,\ldots,b_1-1,\quad \cdots,\quad 0,\ldots,b_s-1 .
$$
El primer tramo es vacío si $w=c$. Para comprobarlo, la misma
cuenta que en $B$ daría una segunda rampa $0,\ldots,w-1$ si
solo usáramos la marca en $c-w$. Las marcas adicionales solo
pueden disminuir la edad vertical, así que la derecha sigue
sin acortarla. La capa inferior empieza con marcas en todos
los bordes derechos, de modo que recupera el patrón ordinario.
Solo $x$ cambia su histograma y da exactamente el opuesto de (2).

Ahora obtenemos $-C(B)$ dejando un punto de peso máximo para
el final y formando $B$ por adiciones sucesivas. Antes de cada
adición la masa es a lo sumo $\rho(B)$. Usamos el opuesto de
(2) en cada adición a un conjunto no vacío. Por último, para
obtener (2) con su propio signo si $w(B)\le c$ basta sumar
$C(B\cup\{x\})$ y $-C(B)$. Esto prueba CDUG2. $\square$

## 3. Tramos simultáneos

Sea $p$ un centro simple y sea $D$ la masa de los centros distintos
de $p$. El tablero de NDE tiene la tira de ancho $K$ y alto $D$,
más una escalera superior que en la construcción de NDE, §5,
aporta la suma de productos de todas las parejas exteriores.
Las rectas con al menos dos exteriores reparten esas parejas.
Por tanto, además del histograma de los centros simples distintos
de $p$, en la tira debemos realizar lo siguiente.

* Por cada centro no simple de peso $d$, la suma sobre sus grupos
  $G$ de $[d][w(G)]+C(G)$.
* Por cada recta sin centro, $C(G)$ para su conjunto exterior $G$.

En efecto la aportación requerida de cada recta que evita $p$
es la de su conjunto exterior $T(G)$ más $[d][w(G)]$ si tiene
centro de peso $d$. Los términos $C$ descuentan exactamente
las parejas ya contadas arriba. Los tramos de cambio consumen
capas de centros simples de peso $c$, cuyo aporte ordinario se
incluye siempre al contabilizar el cambio.

Fijemos un centro no simple. Primero ponemos una capa ordinaria
protectora de altura $c$. A la izquierda situamos el grupo
distinguido, y después cada grupo restante en su propio intervalo.
Dentro de cada uno de estos últimos ordenamos los bloques de (1)
por índice creciente y ponemos primero en cada bloque un exterior
de peso máximo de ese bloque.

En el grupo distinguido hacemos la escalera de NDE, §§3–4,
con base $d$ y un paso de alto nominal $c$ por cada pareja.
En cada otro grupo hacemos la escalera de los **bloques**.
Midiendo desde la capa protectora, la altura inicial del bloque
$B_i$ es $d+(t-i)c$. Ponemos una sola marca en su esquina
superior derecha. El aporte de esas primeras alturas es
$$
               [d][w(G)]+T\big(w(B_0),\ldots,w(B_t)\big),             \tag{3}
$$
donde $T$ de una lista usa sus entradas como pesos.
En el paso $j$ de referencia $d+jc$, con $j$ desde uno, agregamos
una capa de altura $c$ de columnas individuales en cada bloque
con $t-i<j$. Los demás quedan intactos.
Al grupo distinguido le agregamos capas individuales de alto $c$
si ya acabó sus intercambios. Usamos tantos pasos como el máximo
entre los números $t$ y la cantidad de intercambios.
Al final todas las alturas coinciden. Cerramos con una capa
ordinaria de altura $c$.

### Contacto entre grupos

Dentro de un grupo de bloques se aplica la regla de NDE, §2.
El perfil es no creciente. En los bloques aún sin separar las
sumas de coordenadas de los destinos son constantes de un bloque
a otro, porque cada descenso vale el ancho del bloque al que
se entra. En la transición al primer bloque ya separado no hay
descenso de altura, pues el último bloque sin separar, cuando
coexisten ambos tipos, está a la altura de referencia.
En las columnas separadas las alturas son iguales.
Al separar $B_i$ el extremo de un intervalo retrocede a lo sumo
$\rho(B_i)\le c$ y la altura aumenta en $c$. En los demás
pasos el extremo se mantiene. El contacto con la capa protectora
inicial vale porque los bloques agrupan intervalos enteros.
Así en cada grupo se obtienen las edades indicadas.
En el grupo distinguido se aplica directamente NDE.

El perfil conjunto puede subir al cambiar de grupo. Para verificar
la unión consideremos la última celda a la derecha de un grupo
en una fila. En esa abscisa las marcas a partir de la primera
escalera quedan exactamente en las alturas $d+jc$ para $j\ge0$
hasta el cierre, incluido el grupo distinguido. Su destino
es la primera de esas marcas que alcanza la fila. Cualquier
marca alcanzable de un grupo posterior en esa fila o más arriba
tiene altura $d+lc$ al menos igual a la de ese destino, pues
ningún grupo posterior es el distinguido. Además está más a la
derecha. Esto prueba el contacto en cada frontera. En la
protección inicial los destinos propios están debajo de las
escaleras, cuyos extremos de bloque son extremos de columna
o quedan a su derecha. Las protecciones permiten apilar tramos
como en el §2.

### Corrección del histograma

Frente a las capas ordinarias del grupo $G$ de (1), se dejaron
de usar $t-i$ copias de $[c][b_x]$ para cada $x\in B_i$.
Por otra parte
$$
 T(G)=T\big(w(B_0),\ldots,w(B_t)\big)+\sum_{i=0}^t T(B_i).
$$
Por tanto, descontando (3) y teniendo en cuenta las capas
omitidas, el cambio que falta para el objetivo es
$$
 \sum_i C(B_i)
 +\sum_{i<j}\sum_{x\in B_i}
       [b_x]\left([c]-\sum_{y\in B_j}[b_y]\right).                  \tag{4}
$$
Cada sumando doblemente indexado por $i<j$ y $x\in B_i$
es (2) con $B=B_j$ y $w(B_j)=c$. Todo (4) se hace por CDUG2.
El grupo distinguido ya dio el resultado requerido en su tramo.
Para las rectas sin centro se aplica CDUG2 con su primer signo.

Como cota suficiente tomemos $P=\binom e2$ y
$$
               P+1+P\left((e+1)(2+P)+e^2(2+P+3e)\right).           \tag{5}
$$
Los $P+1$ permiten descartar los centros no simples y elegir $p$.
El número de centros no simples más el de rectas sin centro
es a lo sumo $P$. Por cada uno bastan $2+P$ capas de protección
y pasos, o bien ese número para hacer su cambio si no tiene centro.
En (4) hay a lo sumo $e$ términos del primer tipo entre los grupos
de un centro y a lo sumo $e^2$ del segundo tipo. En estos últimos
el coste de $-C(B_j)$ es a lo sumo $3e$. Esto da (5).
Las capas de centros simples sobrantes se ponen al principio con
un orden fijo y después se inicia el primer tramo con su protección,
igual que en NDE. Se obtiene el histograma requerido y se concluye
CDUG1 por el criterio de NDE, §5. $\square$

## 4. Control auxiliar

El [programa](control_cambios_de_un_grupo.py) comprueba el
opuesto de (2) en 3 550 piezas aisladas por distancia a todas
las marcas alcanzables. Después crea 73 geometrías con
113 grupos no distinguidos de $\rho>c$, 887 cambios de tipo
$C$ con al menos tres puntos y 594 aplicaciones del opuesto
de (2). Usa los centros requeridos por los pasos efectivos,
sin completar hasta la cota de (5). La verificación compara
el numerador obtenido de las rectas con el de los divisores
de 219 175 monomios maximales en total. Recorre 3 659 031
celdas de los tableros. La mayor masa total ensayada fue 3 304.

El [registro](cambios_de_un_grupo.log) se reproduce con Python
3.12 y aserciones activas.

~~~sh
python3 -B control_cambios_de_un_grupo.py | diff - cambios_de_un_grupo.log
~~~
