# Pulsos de pares en tiras de ancho fijo

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $c\ge2$ entero. En un tablero rectangular se marcan celdas
y se mide la edad por la menor distancia hasta una marca, avanzando
arriba o a la derecha. Escribimos $q$ para el histograma como
polinomio en $z$ y $[d]=1+\cdots+z^{d-1}$. Tomamos ancho $2M$,
numerando las columnas desde cero.

Una banda de altura $d\ge2$ ordinaria tiene una marca en cada
columna impar de la fila superior y ninguna otra. El aporte es
$MR_d$ con $R_d=[2][d]$. Por el canto superior no se pueden
acortar las edades, pues en esa fila son a lo sumo uno.

**Teorema candidato PDP1, a mano.** Supongamos
$$
  M\ge4,\qquad
  M\ge\begin{cases}
       c/2+1&\text{si }c\text{ es par},\\
       c+1&\text{si }c\text{ es impar}.
      \end{cases}                                                   \tag{1}
$$
En una pila suficientemente larga de bandas ordinarias de altura
$c$ podemos realizar cualquier cambio fijo del histograma en
$$
       \mathcal L=\{v\in\mathbb Z^{c+1}:v_1=2v_0,\ \sum v_j=0\}.
$$
La pila final conserva sus dimensiones y tiene edad máxima
a lo sumo $c$. Cada celda de la fila superior conserva su edad.
Podemos exigir cualquier número fijo de bandas ordinarias
de altura $c$ intactas por arriba y por abajo.

La conclusión permite aplicar cambios sucesivos porque la fila
superior con edades a lo sumo uno protege el resto de la pila.
Nos referimos aquí a pilas de ancho completo, sin vecinas por
la derecha.

## 2. Reducción a funcionales

Usaremos bloques rectangulares de ancho $2M$ variable en altura,
con edad máxima a lo sumo $c$ y $q_1=2q_0$. La última condición
equivale a que los triángulos de cada marca y sus dos vecinas
inmediatas abajo e izquierda sean internos y disjuntos.
Pedimos que la fila superior tenga edad a lo sumo uno.
Los bloques así definidos se pueden apilar sumando exactamente
sus histogramas. En efecto al entrar por arriba desde cualquier
celda se pasa por la fila superior, y la salida cuesta al menos
uno a partir de allí. Una pila de bloques vuelve a ser un bloque.

Demostraremos que cualquier funcional $w$ que cumple
$$
                  w(q)\le0\quad\text{en todos los bloques},
                  \qquad w(R_c)=0                                  \tag{2}
$$
se anula en el espacio $E=\{q\in\mathbb R^{c+1}:q_1=2q_0\}$.
Escribimos $W_d=w(R_d)$ para $2\le d\le c$, de modo que
$W_c=0$ y $W_d\le0$. Para demostrar (2) en un período vertical
bastará exhibir bloques con histogramas iguales a un múltiplo
arbitrariamente grande del histograma periódico más un error
acotado. Dividimos por el múltiplo y tomamos el límite.

## 3. Pulsos

En esta sección y la siguiente usamos solo marcas en las columnas
impares. Cada pareja de columnas sucesivas, par e impar, tiene
edades $v+1,v$ en cada fila, por la posición de todas las marcas.
Dentro de cada pareja solo necesitamos las edades $v$.
Numeramos las filas por $t$ de arriba abajo. Si la pareja de la
derecha aporta $v'$ y no hay marca propia, la regla de edades da
$$
                  v(t)=\min\{1+v(t-1),2+v'(t)\},                     \tag{3}
$$
omitiendo los términos sin vecina.

Para
$$
             1\le j\le \left\lfloor(c-2)/2\right\rfloor
$$
se pueden usar los dos períodos de alto $2c$ con histogramas
$$
                    2MR_c\ \pm (z^{2j}-1)R_2 .                    \tag{4}
$$
Adaptamos [Pulsos](PULSOS_EN_LA_TIRA.md), §2.
En las primeras $j+1$ parejas, las de la izquierda, damos
índices $h=0,\ldots,j$ desde la derecha hacia la izquierda.
Por (1) queda al menos una pareja ordinaria a su derecha.
En las parejas no numeradas repetimos bandas de altura $c$.

En la pareja cero marcamos $t=c-2,c$ en ambos signos.
La lista de sus edades $v$ es
$$
           (2,\ldots,c-1,0,1)\qquad(0,\ldots,c-1).
$$
La primera entrada usa la pareja ordinaria de la derecha.
En una repetición anterior la última entrada vale $c-1$.

En $1\le h\le j$ para el signo positivo marcamos
$t=2c-2h,2c-2$, una sola marca si coinciden.
Las listas son
$$
 (2,\ldots,c-1,2h,2h+1)\qquad
 (2h,\ldots,c-1,0,\ldots,2h-3,0,1).                              \tag{5}
$$
Para el signo negativo marcamos $t=c-2h-2,c$ y además $c-2$
si $h=1$. Las listas son
$$
 (2h+2,\ldots,c-1,0,\ldots,2h-1,2h-2,2h-1)\qquad
 (0,\ldots,c-1).                                                 \tag{6}
$$
Un intervalo con extremo superior menor que el inferior es vacío.
Las listas se comprueban en orden de $h$ por (3).
En (5) comenzamos con dos porque la entrada anterior vale uno.
En las filas $c-2,c-1,c$ tomamos las entradas de la derecha
más dos. Desde allí aumentamos de uno en uno hasta la primera
marca y volvemos a empezar en cada marca. En (6) comenzamos con
la entrada de la derecha más dos, salvo si ya hay una marca.
Tras la primera marca volvemos a aumentar hasta $t=c-3$.
En $c-2,c-1$ usamos la derecha más dos si $h>1$, y si $h=1$
reiniciamos en $c-2$. La segunda parte es ordinaria.

Las listas de $v$ dan, frente a dos bandas ordinarias, un cambio
en la pareja $h$ de
$$
          \pm(z^{2h}-z^{2h-2})[2]
$$
antes de multiplicar por $[2]$ para incluir la columna par.
La pareja cero no cambia su histograma. Sumando resulta (4).
Para empezar un número arbitrario de períodos se puede poner
encima una banda de altura dos para el signo positivo y de altura
$c$ para el negativo. Las parejas ordinarias y la pareja cero
admiten ambas entradas. Debajo puede colocarse una banda
ordinaria de altura dos. No hay marcas en la última fila
del período y las marcas de cada pareja tienen distancia al
menos dos entre sí, luego se respetan los triángulos.
Todas las edades $v$ son a lo sumo $c-1$.

Por (2) y (4), $w(z^{2j}R_2)=W_2$. Sumando, ya que
$R_{2i}=(1+z^2+\cdots+z^{2i-2})R_2$, tenemos
$$
                       W_{2i}=iW_2\qquad(2i\le c).               \tag{7}
$$
Para $c$ par resulta $W_2=0$, incluido el caso $c=2$.

## 4. El período de altura $2c-2$

Sea $c$ impar. Numeramos ahora todas las parejas desde la derecha
por $h=0,\ldots,M-1$. Ponemos $T=2c-2$.
En la pareja cero colocamos marcas en todas las filas múltiplos de
$c-1$. En cada pareja $h\ge1$ marcamos solo una clase por período,
en las filas
$$
                      t\equiv a_h=(h-1)(c-2)-1\pmod T .
$$
A partir de su marca, la lista de $v$ en cada una de estas parejas es
$$
                 (0,\ldots,c-1,\ 2,\ldots,c-1).                   \tag{8}
$$
Para verlo, la pareja anterior tiene marca en la fila $a_h+c$.
En $h=1$ tiene también marca en $a_h+1$, que no acorta la
distancia. En $h\ge2$ la marca anterior de la pareja derecha
está en $a_h-(c-2)$. Para $0\le l\le c-1$ el valor allí a
desplazamiento $l$ desde $a_h$ es, por inducción, $c-2+l$ si
$l<2$ y $l$ si $l\ge2$. No acorta el avance hasta $c-1$ en
la pareja propia. La fila $a_h+c$ reinicia el valor propio en
dos, y a partir de ella la derecha permite los incrementos
hasta $c-1$. Esto prueba (8) por (3).

Explicamos cómo tomar muchas repeticiones en una pila finita.
Empezamos con una banda ordinaria de altura dos.
En la fila siguiente $t=0$ marcamos todas las parejas y omitimos
las marcas periódicas de $t=1$. En $t=2$ marcamos las parejas
que tendrían marca en $t=1$ o en $t=2$. Si hay una marca en
$t=2$ y corresponde otra en $t=3$, omitimos la de $t=3$.
En el caso presente esta última situación solo podría ocurrir
para $c=3$ en la pareja cero, y allí las marcas periódicas
están en las filas pares, luego no ocurre.
Desde $t=3$ respetamos el período. En $t=0,1$ tenemos $v=0,1$
respectivamente y desde $t=2$ no superamos las edades periódicas.
Esto último se ve en $t=2$ por (3) de derecha a izquierda.
Si faltaba la marca de $t=1$ la sustituye la de $t=2$.
En los otros casos la entrada vertical a $t=2$ no es mayor
que la periódica. A partir de ahí se conserva la desigualdad.
Transcurrido un período más, las edades son las periódicas,
pues cada pareja ha tenido una marca y las marcas iniciales
ya distan más que la cota de edad.

Al cortar después de muchos períodos añadimos una fila donde
marcamos las parejas sin marca en la última fila conservada.
En la siguiente fila marcamos las demás. Después de una fila sin
marcas terminamos con una banda ordinaria de altura dos.
Durante el cierre $v\le2\le c-1$ y no se usan marcas consecutivas
en una pareja. Por tanto el período cumple la desigualdad de (2).

Por (8) su histograma es
$$
                   2R_{c-1}+(M-1)(2R_c-R_2).
$$
Aplicando (7) se obtiene $(c-M)W_2\le0$.
Como $M>c$ y $W_2\le0$, también en el caso impar vale $W_2=0$.

## 5. Las coordenadas restantes

Podemos suponer $w_1=0$ restando un múltiplo de la ecuación de $E$.
Por $W_2=0$ tenemos $w_0=-w_2$.
Describimos algunos bloques a los que siempre se agrega por arriba
y por abajo una banda ordinaria de altura dos. Esas bandas tienen
valor cero en $w$. En las piezas de este apartado usamos coordenadas
$(x,y)$ desde cero, $y$ creciente **hacia arriba**.
Ponemos las piezas en el extremo derecho. A la izquierda se rellena
el ancho restante con cuadrados de lado dos y marca en su esquina
superior derecha. Los cuadrados conservan sus edades aunque se
pueda salir por la derecha, pues antes del primer avance que sale
su última columna tiene edad a lo sumo uno.

En ancho seis y altura seis caben cuatro cuadrados de lado tres,
cada uno con marcas en $(1,1),(2,2)$ locales. Se tienen ocho
marcas, con triángulos internos disjuntos y edad máxima dos.
En ancho ocho y altura ocho usamos otra pieza, descrita por
abscisas marcadas en cada fila de abajo arriba.
$$
 \varnothing,\ \{1,4,7\},\ \{2,5\},\ \{3,6\},\
      \{1,4,7\},\ \{2,5\},\ \{3,6\},\ \{1,4,7\}.                    \tag{9}
$$
Tiene 17 marcas e igualmente se verifica edad máxima dos.
En ambos casos, mirando solo las edades hasta dos, la diferencia
respecto de un relleno regular es un múltiplo de $(1,2,-3)$.
La primera pieza da el opuesto de ese vector y la segunda lo da
con signo positivo. Se concluye $w_0-3w_2=0$, luego $w_0=w_2=0$.

Supongamos por inducción que las coordenadas hasta $D-2$ son
nulas, para un $D$ par entre cuatro y $c$. De $W_D=W_{D-2}=0$
por (7) y $W_{D-1}\le0$ se obtiene
$$
                        w_D=-2w_{D-1},\qquad w_{D-1}\le0.
$$
Basta encontrar un bloque de edad máxima $D$ con
$q_{D-1}<2q_D$.

Para $D=4$ repetimos dos veces verticalmente en ancho cuatro
la pieza de altura cinco con marcas en
$$
                      (1,1),(2,2),(1,4),(3,4).
$$
Las edades de cada copia, en filas de abajo arriba, son
$$
                    2124,\quad1013,\quad2102,\quad2121,\quad1010.
$$
Se verifican los triángulos y hay una sola edad tres y una sola
cuatro en cada copia.

Para $D\ge6$ usamos ancho seis, altura $D+2$ y las marcas
$$
       (1,y)\quad(y\text{ impar},\ y\ne3),\qquad
       (2,3),(3,1),(5,2),(5,D+1).                                 \tag{10}
$$
Cada marca tiene los dos vecinos requeridos y los triángulos
son disjuntos. En $x\ge2,\ y\ge3$, salvo $(2,3)$, se usa la
esquina superior derecha. La banda de arriba no acorta caminos,
ya que en la última fila de estas cuatro columnas se obtienen
las edades $3,2,1,0$ y los costes de salir por arriba son
$3,2,3,2$ respectivamente. En el rectángulo indicado la única
edad $D+1$ se ha eliminado mediante la marca de $(2,3)$.
Quedan dos edades $D$ y tres de valor $D-1$.
Fuera de ese rectángulo basta llegar en tres pasos.
En las dos primeras columnas se usan las marcas de abscisa uno,
salvo en las filas dos y tres donde sirve $(2,3)$. En las tres
primeras filas de las otras cuatro columnas usamos $(3,1)$ o
$(5,2)$, y para $(2,2)$ sirve $(2,3)$.
Esto termina la inducción. Si $c$ es impar queda $w_c=0$ por
$W_c=0$. Se demostró la anulación en $E$.

## 6. Retículo y realización

Tomemos, para cada bloque de altura $h$ múltiplo de $c$, el
cambio respecto de $h/c$ bandas ordinarias de altura $c$.
Los cambios tienen cono positivo igual al espacio real
$$
                         E\cap\{\text{suma cero}\}.
$$
En efecto, un funcional no positivo en ellos se prolonga
al espacio de histogramas y se le resta un múltiplo del área
para anularlo en $R_c$. Repitiendo cualquier bloque $c$ veces
resulta (2), de modo que el funcional era cero en los cambios.
Podemos quedarnos con una familia finita cuyo cono sea todo
el espacio. De lo contrario los conjuntos cerrados de funcionales
de norma uno no positivos sobre cada familia finita tendrían la
propiedad de intersección finita en la esfera compacta.
Usamos aquí la separación para conos finitamente generados.

Comprobamos que el grupo entero es todo $\mathcal L$.
En dos bloques de una misma altura cualquiera podemos añadir
las mismas bandas ordinarias de altura dos o tres para completar
un múltiplo de $c$ cuando $c\ge3$, ya que todos los enteros
desde dos son sumas de doses y treses. Así la diferencia de
sus histogramas pertenece al grupo. Para $c=2$ solo necesitamos
alturas pares.

La pieza (9) frente al relleno regular da $(1,2,-3)$.
Basta a continuación obtener, para cada $3\le D\le c$,
diferencias con todas las entradas de índice mayor que $D$
nulas y con entrada $D$ igual a uno, por eliminación descendente.
Para $D=3$ obtenemos dos en esa coordenada apilando en la
última pareja dos rectángulos de altura tres, con una marca
en la esquina superior derecha de cada uno, y comparando con
el relleno regular. En ancho seis y alto seis también podemos
usar la pieza con marcas
$$
              (1,1),(4,1),(2,2),(5,3),(1,4),(3,4),(5,5).
$$
Con la banda ordinaria de altura dos encima, sus edades son
$$
        212213,\quad101102,\quad210221,\quad212110,\quad101021,\quad323210.
$$
Da tres en esa coordenada, de modo que por resta se tiene uno.
En estos ejemplos se completan las piezas y protecciones como
en el §5. Para $D\ge4$ en la última pareja usamos un solo
rectángulo de altura $D$ y otro de altura tres si $D$ es impar,
con las marcas de esquina. El alto total es par y la comparación
con el relleno regular da lo pedido.

Finalmente, en una familia finita de cambios que genera el cono
y el grupo, el negativo de cada cambio es una combinación racional
no negativa de los demás. Basta reducir una combinación real a
una con vectores linealmente independientes y resolver el sistema
racional. Eliminando denominadores y reponiendo, si hace falta,
copias del cambio original, también su opuesto es una combinación
entera no negativa. Apilamos entonces los bloques necesarios y
completamos con bandas ordinarias de altura $c$. Esto prueba
PDP1. $\square$

## 7. Control auxiliar

El [programa](control_pulsos_de_pares.py) recorre los tableros
por la regla de sucesoras y comprueba edades máximas, triángulos
y las cuentas utilizadas en la prueba. Ensaya 412 piezas de los
§§5–6, 1 088 pilas con pulsos y 2 448 pilas con el período del
§4. En estas últimas compara pilas de alturas separadas por un
período completo para cada posible fila de corte.
Se contaron 36 557 552 celdas.

El [registro](pulsos_de_pares.log) se reproduce con Python 3.12
y aserciones activas.

~~~sh
python3 -B control_pulsos_de_pares.py | diff - pulsos_de_pares.log
~~~
