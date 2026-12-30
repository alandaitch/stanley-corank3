# Mínimos de uno a tres para centros de peso cuatro

30 de diciembre de 2026. Prueba candidata asistida por cómputo.
No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ un matroide de rango tres sin lazos. Usamos los pesos
de la simplificación dados por multiplicidad. Sobre una recta
$A$ están los centros. Los $e\ge6$ exteriores tienen pesos
$b_i$ con suma $K$, mínimo $a$ y máximo $b$.

**Teorema candidato MUTR1.** Si $a\le3$, basta que haya suficientes
centros de peso cuatro en función de $K$ para que el vector $h$
del complejo de independencia de $N^*$ sea una O-sucesión pura.
Los demás centros tienen pesos arbitrarios y no se restringe
la cantidad de caídas.

Si $b\le6$ usamos [Tiras hasta ocho caídas](TIRAS_HASTA_OCHO_CAIDAS.md),
TOCX1. Si menos de tres pesos superan cuatro basta
[Sectores](SECTORES_CON_EXTERIORES_GRANDES.md), SEG1, pues hay
a lo sumo una lista que junta dos grandes, por unicidad de su
recta. Si hay a lo sumo dos exteriores de peso no divisible por
cuatro, sirve [Excepciones](EXCEPCIONES_EN_UNA_RECTA.md), EXUR1.
En adelante hay al menos tres de cada tipo indicado y $b\ge7$.
En particular
$$
                    K-b\ge10+3a,\qquad K\ge20 .
$$

Usamos [Reserva con muchos exteriores](RESERVA_CON_MUCHOS_EXTERIORES.md),
RMEX, §§1 y 2, con $c=4$ y $B=b+2$. Escribimos $R_t=[4][t]$,
$[s]=1+\dots+z^{s-1}$, $R=\sum_i R_{b_i}$. Una capa ordinaria
de altura cuatro se divide en columnas de anchos $b_i$ con
las esquinas superiores derechas marcadas.
La edad es la distancia mínima hasta una marca subiendo o
avanzando a la derecha. El histograma $q$ cuenta las edades.
Sea $E_{s,D}$ el espacio de vectores reales hasta la edad $D$
con $q_j=(j+1)q_0$ para $j<s$. Para las marcaciones estos
empates equivalen a que los triángulos de predecesoras de
las marcas a distancia menor que $s$ sean internos y disjuntos.
Hablamos de separación $s$.

Tomamos todas las sustituciones de pilas ordinarias de RMEX, §2,
con separación $a$, edad a lo sumo $B$ y más de $B$ capas intactas
en cada extremo. Sea $w$ un funcional no positivo en sus cambios,
normalizado por $w(R)=0$. La regla de inserción de RMEX vale
aquí para todo $K$ indicado. Para completar el alto a múltiplo
de cuatro siempre hay relleno de separación $a$ y edad a lo sumo
$2a-1$ por TOCX3, §2, usando altura suficientemente grande.
Así cualquier tramo de altura creciente con histograma
$nQ+O(1)$ para $n$ arbitrariamente grande implica $w(Q)\le0$.
Solo los contactos en las últimas $B$ filas pueden alterar
las edades al poner piezas encima. La regla vale para cualquier
orden de las columnas en el tramo, pues las capas de los extremos
siguen teniendo el orden original.

Además, cuando podemos elegir alturas por múltiplos comunes,
en cualquier ancho desde $s$ se puede rellenar con separación
$s$ y edad máxima $2s-2$. Para $s=1$ se marca todo.
Para $s\ge2$ se parte en anchos entre $s$ y $2s-1$.
En ancho $s$ sirven cuadrados de lado $s$.
Para $s+r$ con $0<r<s$ se usa altura $2s-r$ y las marcas
$(s,s)$ y esquina superior derecha en coordenadas desde uno,
por [Dos marcas](DOS_MARCAS_POR_BLOQUE.md), §2.
En la unión se mantienen los empates aunque bajen algunas edades.

## 2. Los períodos de ancho ocho

Para $t=2,3$ usamos el [certificado](piezas_minimos_de_uno_a_tres.txt).
Cada línea indica $t$ y las máscaras hexadecimales de las filas
desde abajo en un ancho ocho, con el bit de valor uno a la
izquierda. La altura es múltiplo de $t$.
Comparamos con dos columnas de ancho cuatro con marcas ordinarias
cada $t$ filas. La fila inferior ordinaria tiene edades
$$
                          (t+2,t+1,t,t-1)
$$
en cada columna de ancho cuatro. El
[control](control_minimos_de_uno_a_tres.py) comienza con esa
fila inmediatamente encima del período, sin vecina a la derecha.
Para cada celda no marcada suma uno al mínimo de las edades de las
sucesoras. Verifica que se vuelve a la misma fila inferior, que la
edad máxima es a lo sumo $t+2$, que no hay marcas en las primeras
$t-1$ filas de abajo y que hay separación $t$ por los empates.
Para este último paso, la fila superior externa tiene todas las
edades al menos $t-1$, así que no interviene por debajo de $t$.

En las coordenadas $0,t,t+1$ de los cambios de área cero en
$E_{t,t+2}$ se obtienen seis vectores para cada $t$.
El programa verifica que los determinantes de tres tienen máximo
común divisor uno y que, al completar dos de los vectores con
un tercero, los determinantes o son todos cero o tienen ambos
signos. Como las coordenadas omitidas se recuperan por los
empates y el área, los cambios generan el retículo y su cono
es el espacio entero de cambios reales. Es el criterio de
[Tiras hasta seis caídas](TIRAS_HASTA_SEIS_CAIDAS.md), §2.

Para $t=1$ en el mismo ancho ocho usamos PET2 de
[Pulsos](PULSOS_EN_LA_TIRA.md) con alturas cuatro y cuatro.
Se obtienen ambos signos de $z^j-1$ para $j=1,2,3$.
La referencia son dos columnas de ancho cuatro y altura uno,
reemplazadas en todo el tramo por ocho de ancho uno y altura
cuatro con el mismo histograma en alturas múltiplos de cuatro.
Los pulsos de un mismo signo e índice pueden repetirse dejando
una preparación de altura acotada.

## 3. Una primera separación

Tomamos seis índices que contengan un mínimo, al menos tres
pesos mayores que cuatro y al menos tres no divisibles por cuatro.
Es posible pues el mínimo ya está entre los no divisibles y se
pueden completar ambas ternas hasta obtener seis índices distintos.
Reemplazamos cada peso mayor que cuatro por su representante
en $5,6,7,8$ módulo cuatro. El control recorre las 815 listas
no decrecientes con esas condiciones. Para 782 de ellas hay
una sublista de suma $W$ múltiplo de cuatro de al menos ocho
que contiene un peso $t\le3$. En las otras 33 la suma de los seis
es al menos 21 y hay una sublista de al menos tres índices, todos
de pesos al menos cuatro, de suma múltiplo de cuatro, con un
múltiplo de cuatro o con todos sus pesos pares. Estas condiciones
persisten al volver a los pesos originales. No importa el resto
de los exteriores si $e>6$.

En la segunda opción [Cilindros de ancho corto](CILINDROS_DE_ANCHO_CORTO.md),
CACR1, da
$$
             w|_{E_{t,t+2}}=0,\qquad w(R_{b_i})=0\quad\text{para todo }i       \tag{1}
$$
con $t=4$, usando el orden de CACR1.

En la primera opción llamemos $I$ a la sublista y $W=4M$
a su suma original. Usamos los índices elegidos a la derecha.
En su ancho, por cada índice de peso $s$ se pueden poner bandas
de altura $s$ con $M$ intervalos de ancho cuatro. Por cada $M$
capas iniciales damos una banda a cada elegido. Se mantiene
el área y el histograma. El ancho restante mantiene las columnas
de las capas originales. Su borde derecho alcanza una marca
en a lo sumo tres pasos verticales y para llegar a una marca
del ancho elegido se necesitan al menos cuatro horizontales.

Agrupamos juntas todas las bandas de una misma altura y separamos
el tramo del índice elegido de peso $t$. Se puede hacer cada
tramo en un orden propio con errores acotados en los contactos
horizontales. En el tramo de ese índice, en sus últimas ocho
columnas, se puede repetir cualquiera de los períodos del §2.
Si $W\ge12$, hay a la izquierda de esas ocho columnas al menos
un intervalo de ancho cuatro y altura $t$. En su borde necesita
a lo sumo $t-1$ pasos verticales y las marcas del período distan
al menos $t$ pasos desde dicho borde. Por tanto se conserva ese
intervalo y protege a los anteriores.

Si $W=8$, en ese tramo ponemos el ancho elegido a la izquierda.
Lo sigue una columna ordinaria de ancho al menos cinco.
Hay una disponible porque $I$ contiene a lo sumo un peso mayor
que cuatro y fuera de él quedan al menos dos de esos pesos.
Las edades del período son a lo sumo cinco y el contacto no
las acorta. En todos los casos para $t=2,3$ añadimos por arriba
suficientes bandas ordinarias de altura $t$ para dar la fila
de inicio. Para $t=1$ se usa la preparación de PET2. Los altos
totales pueden pedirse múltiplos comunes y las preparaciones
ocupan un espacio acotado.

Frente al histograma original de valor cero, la regla de inserción
da valor no positivo en cada cambio del §2. Por el cono,
$w$ es múltiplo del área en $E_{t,t+2}$. Todos los índices de
$I$ tienen ese mismo valor por celda. En efecto en un tramo
que abarque uno de los índices de peso $s$ podemos poner solo
bandas de altura $t$ en el ancho $W$ en vez de las de altura
$s$. Y en otro ensayo podemos reemplazar las bandas de altura
$t$ por las de $s$. La cuenta por celda tiene que coincidir por
las dos desigualdades. Para estos ensayos las bandas ordinarias
se usan a la derecha.

Aplicamos RMEX, §4 con $S=W$ y $t$ en el papel de $u$.
El ancho de relleno $L$ puede tomarse entre $t$ y $t+3$ con
$4\mid K-L$ por el §1, de modo que $L<W$.
El argumento da (1).

## 4. Retomar el mínimo

Se tiene $a\le t$. Cuando $a<t$ queremos obtener también
$w|_{E_{a,a+2}}=0$. Para eso ponemos a la derecha un período
del §2 con parámetro $a$, precedido horizontalmente por una
columna de ancho cuatro que conserva las marcas cada $a$ filas.
Por (1) esta columna tiene valor cero. Las marcas del período
están a distancia al menos $a$ de su borde y por tanto no alteran
sus edades. En el resto de ancho $K-12\ge8$ a la izquierda
ponemos relleno de separación $t$ y edad máxima $2t-2$ por el
§1 en alturas múltiplos comunes. Las marcas a su derecha distan
horizontalmente al menos cuatro de su borde. El relleno mantiene
los empates de separación $t$ y por (1) sigue con valor cero.
Al usar el período la cuenta de referencia también tiene valor
cero por $w(R_a)=0$. Con las dos direcciones del §2 y la regla
de inserción resulta la anulación pedida. Ya para todo $a$
obtenemos
$$
                     w|_{E_{a,a+2}}=0,\qquad w(R_b)=0 .             \tag{2}
$$

En adelante podemos repetir un bloque en el extremo derecho con
separación $a$, dejando al menos ancho $a$ para el relleno a la
izquierda. Si las copias mantienen las cuentas y la edad no supera
$B$, el valor del bloque es no positivo. En efecto las marcas
derechas distan al menos $a$ desde el borde del relleno.
Este tiene valor cero por el §1 y (2). Para las copias sirven
en particular bloques con edad a lo sumo $a-1$ en su fila
superior, o rectángulos iguales con la esquina marcada que
se apilan en una columna.

### Los mínimos uno y dos

Para $a=1,2$ se tiene
$$
          R_b=[a][b+4-a]+[4-a][b]-[4-a][a] .
$$
Los dos productos sumados son de valor no positivo en $w$,
pues admiten los rectángulos anteriores con los anchos del
primer factor. El último producto es de valor cero por (2).
Se deduce $w([a][b+4-a])=0$.

Si $a=1$, PET2 aplicado en todo el ancho $K$ con dos alturas
$b+3$ y repeticiones de ambos signos anula $w$ en $E_{1,B}$,
pues $K\ge b+4$ y $w([b+3])=0$.
Para $a=2$ usamos la prueba por funcionales de
[Reservas por configuraciones](RESERVAS_POR_CONFIGURACIONES.md),
RPC2, §2, con alturas $4,b+2$ y ancho $A$ el mayor par que
deja al menos dos columnas para el relleno a la izquierda.
Se tiene $A\ge\max(8,b+4)$, $w([2][4])=w([2][b+2])=0$ y
los bloques de ese argumento tienen valor no positivo según
acabamos de ver. Resulta la anulación en $E_{2,B}$.

### El mínimo tres

Para conseguir $w([3][b])=0$ adaptamos RMEX, §5, al ancho
disponible. En el extremo derecho usamos ancho once y altura
$H+15$ con $H=b+3$. Las cuatro marcas principales son
$$
                     (4,3),\quad (7,4),\quad (11,3),\quad(11,H)
$$
en coordenadas desde uno. En ancho seis desde la fila cinco
hasta $H$ usamos alturas tres y cuatro que suman $b-1\ge6$.
En cada tramo de altura $s$ ponemos en coordenadas locales
$(3,3),(6,s)$. Encima de $H$ se usan anchos cuatro, tres y
cuatro. En los anchos cuatro se ponen cinco bandas de altura
tres. En el ancho tres se ponen alturas cuatro, cuatro, cuatro
y tres. Se marca cada esquina superior derecha.

Los triángulos hasta distancia dos son internos y disjuntos
por los anchos y alturas indicados. En las filas hasta la cuarta
las celdas hasta la abscisa siete tienen edad a lo sumo cinco.
Para $(1,4)$ sirve la marca $(3,7)$ y para las demás bastan
las dos primeras marcas principales. En las columnas desde
la octava, filas una a tres, basta la marca $(11,3)$.
Las partes añadidas de ancho seis y la parte superior tienen
cota cinco por sus propias marcas.

En el rectángulo de abscisas siete a once, filas cuatro a $H$,
se usa la última marca principal excepto en $(7,4)$.
En efecto la primera marca alcanzable por encima en abscisa
siete tiene suma $7+H+4$. La lectura se mantiene al apilar copias,
incluso si se acortan distancias en las bandas de arriba.
La región alta sin esa celda tiene histograma
$$
            [5][b]-z^{b+3}=2R_b-[3][b]-z^3 .
$$
El valor del bloque repetido es por tanto el de
$2R_b-[3][b]$ por copia, pues ambos tienen separación tres
en el sentido de los empates y coinciden sobre la edad cinco.
El contacto con otras copias conserva también esos empates.
Dado que el valor es no positivo y $w(R_b)=0$, resulta
$w([3][b])\ge0$. El rectángulo de ancho tres da la otra
desigualdad.

Usamos ahora la prueba por funcionales de
[Pulsos de ternas](PULSOS_DE_TERNAS.md), PTNA1, con $l=4$,
altura mayor $b$ y $M=\lfloor(K-3)/3\rfloor$. Se tiene
$M\ge\max(5,\lfloor b/3\rfloor+1)$ y $M>4$.
Sus bloques admiten el relleno izquierdo y por tanto tienen
valor no positivo. Se anulan $[3][4]$ y $[3][b]$ por (2) y el
recorte. Resulta la anulación en $E_{3,b+1}$. Solo falta una
coordenada y $R_b$ tiene en ella coeficiente uno y valor total
cero en $w$. Queda probado $w|_{E_{a,B}}=0$ para todo $a$.

## 5. El retículo

Para $a=1$ se obtienen las diferencias elementales como en
RMEX, §7, marcando todas las celdas salvo una franja de ancho
uno a la derecha con solo la marca superior.
Para $a=2,3$ obtenemos las diferencias del §2 en ancho ocho
a la izquierda. En el resto de la franja conservamos a la
derecha un rectángulo contiguo de ancho cinco y altura $a$
repetido, y en el ancho $K-13$ relleno de separación $a$
como en el §1, en alturas múltiplos comunes. Las marcas
derechas no acortan las edades en el período porque distan
al menos cinco del borde. En el ancho ocho ponemos suficientes
bandas ordinarias de altura $a$ por arriba y por abajo del
período. Así se fija la fila inicial y al volver a la misma fila
se mantienen las edades de abajo. En el mismo espacio se puede
poner en su lugar el relleno ordinario de las dos columnas de
ancho cuatro. El resto de la franja no cambia. Aumentando los
altos de las protecciones se toma una altura total múltiplo
común de cuatro y de las necesarias a la derecha. Las edades
de todo el tramo son a lo sumo $B$, pues $5+a-2\le6$.
El período queda a más de $B$ filas de ambos extremos.
Esto prueba la generación entera hasta $a+2$.

Para cada $a+3\le j\le B$ se obtiene uno en la edad $j$ y
cero por encima como en RMEX, §7. En el extremo derecho de
ancho $a$ usamos altura $j-a+2$ y otras de $a,a+1$ hasta un
alto común múltiplo de $a$, frente a bandas de altura $a$.
El resto de la franja y las protecciones superior e inferior
se eligen de separación $a$ con edad máxima $2a-2$ por el §1
en alturas múltiplos comunes, dejando más de $B$ filas de
protección. Se puede pedir también altura total múltiplo de
cuatro. Las partes de edad baja no afectan las diferencias por
encima de $a+2$ y los rectángulos de ancho $a$ conservan las
edades por el costo de salida. En cada comparación las opciones
se insertan con los mismos extremos ordinarios, de modo que su
diferencia pertenece al grupo generado por las sustituciones.

Eliminando desde la última edad se obtiene todo el retículo
de suma cero en $E_{a,B}$. Junto con la anulación del funcional,
por RMEX, §7, se genera todo el retículo como monoide.
TOCX3 termina la prueba de MUTR1. $\square$

## 6. Reproducción

El [programa](control_minimos_de_uno_a_tres.py) comprueba
las 2 336 celdas del certificado, los determinantes y el barrido
de 815 listas. También comprueba como control auxiliar el
recorte apilado dos veces para $7\le b\le200$.
El [registro](minimos_de_uno_a_tres.log) se reproduce con
Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_minimos_de_uno_a_tres.py | diff - minimos_de_uno_a_tres.log
~~~
