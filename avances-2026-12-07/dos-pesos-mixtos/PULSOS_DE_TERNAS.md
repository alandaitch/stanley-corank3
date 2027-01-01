# Pulsos de ternas con dos alturas disponibles

30 de diciembre de 2026. Prueba candidata asistida por cómputo.
No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

En una tira de ancho $3M$ se marcan celdas. La edad es el mínimo
número de pasos arriba o a la derecha hasta una marca. Se cuentan
las edades con un polinomio en $z$ y escribimos
$[d]=1+\cdots+z^{d-1}$ y $R_d=[3][d]$.
Una banda ordinaria de altura $d$ tiene una marca en la fila
superior de cada tercera columna, numerando desde uno.
Su histograma es $MR_d$.

**Lema candidato PTNA1.** Tomemos enteros $3\le l\le b$ con
$$
                    M\ge\max(5,\lfloor b/3\rfloor+1).
$$
Supongamos que $3\mid l$, o bien que $l\equiv1\bmod 3$ y $M>l$.
Sea $v$ un cambio entero fijo en las edades hasta $b+1$, con
$$
               v_1=2v_0,\quad v_2=3v_0,\quad \sum_jv_j=0 .
$$
En una pila suficientemente alta de parejas de bandas ordinarias
de alturas $l,b$ se puede modificar la marcación para obtener
ese cambio, sin superar la edad $b+1$. Se permite $b=l$.
Se pueden dejar intactas tantas parejas ordinarias como se
quiera en los dos extremos de la pila.

Solo se usa el ancho de la tira. No se da un resultado sobre
contactos con piezas situadas a la derecha.

## 2. Bloques y períodos

Usamos bloques rectangulares de ancho $3M$ y altura arbitraria,
con edad a lo sumo $b+1$, con empates $q_j=(j+1)q_0$ para $j=1,2$
en su histograma $q$ y con edad a lo sumo dos en la fila superior.
Los empates equivalen a que los triángulos formados por las
predecesoras de cada marca a distancia a lo sumo dos estén
completos y sean disjuntos, como en
[Dos marcas](DOS_MARCAS_POR_BLOQUE.md), §1.
En particular no hay marcas en las dos filas inferiores.
Se pueden apilar los bloques sumando los histogramas.
Para salir por arriba desde la fila superior se necesitan al
menos tres pasos hasta una marca exterior.

Tomemos un funcional $w$ no positivo en los histogramas de los
bloques y nulo en $R_l+R_b$. Sean $W_i=w(R_i)$ para $3\le i\le b$.
Por las bandas ordinarias $W_i\le0$ y $W_l=W_b=0$.
Probaremos que $w$ se anula en el espacio de los dos empates.

Para nuestras marcaciones periódicas verticales usamos únicamente
el extremo derecho de cada terna de columnas. En cada fila las
edades de esa terna de izquierda a derecha son $v+2,v+1,v$.
Leyendo las filas $t$ hacia abajo, si no hay marca propia se tiene
$$
           v(t)=\min\{1+v(t-1),3+v'(t)\},                          \tag{1}
$$
donde $v'$ es el valor de la terna contigua a la derecha.
Se omite ese término si la terna es la última.
Las marcas de cada terna están a distancia vertical al menos tres.

Todo período usado abajo tiene por lo menos una marca por terna
y cumple $v\le b-1$. Si $b\ge4$, su histograma tiene valor no
positivo en $w$. Para verlo, empecemos con una fila de marcas
ordinarias y hagamos entrar las ternas en el período de derecha a
izquierda. En cada terna elijamos una primera marca periódica
después del inicio de la vecina derecha. Podemos tomarla lo bastante
tarde para que la distancia desde la primera fila sea suma de treses
y cuatros. Usemos esos saltos antes de dicha marca.
Hasta entrar, la edad de borde es a lo sumo tres por la vía vertical.
Una vez puesta la primera marca periódica las edades de esa terna
son las prescritas por (1). Tras tantas repeticiones como se quiera
se sale en orden inverso. Se elige una última marca periódica
antes de que salga la vecina derecha y se llega por saltos de tres
y cuatro a una fila común de marcas, terminando dos filas después.
La preparación y la salida pueden fijarse salvo traslación por
períodos completos. El resultado se sigue dividiendo por la cantidad
de repeticiones y pasando al límite.

## 3. Dos pulsos y una pérdida por terna

Para $1\le j\le\lfloor b/3\rfloor-1$ se obtienen períodos de alto
$2b$ con histogramas
$$
                   2MR_b\ \pm(z^{3j}-1)R_3.                       \tag{2}
$$
Es la construcción de [Pulsos de pares](PULSOS_DE_PARES.md),
PDP, §3, con saltos de tres. Damos los detalles.
En las $j+1$ ternas de la izquierda usamos índices $h=0,\ldots,j$
de derecha a izquierda. Queda a su derecha al menos una terna.
En las demás ternas ponemos marcas en $t=0,b$.

En la terna cero marcamos $t=b-3,b$. Las dos listas de edades de
borde, de longitud $b$ cada una, son
$$
                     (3,\ldots,b-1,0,1,2),\qquad (0,\ldots,b-1).
$$
Para el signo positivo en $1\le h\le j$ marcamos $2b-3h,2b-3$,
sin duplicación. Las listas son
$$
 (3,\ldots,b-1,3h,3h+1,3h+2),\quad
 (3h,\ldots,b-1,0,\ldots,3h-4,0,1,2).
$$
Para el negativo marcamos $b-3h-3,b$, y también $b-3$ si $h=1$.
Se obtiene
$$
 (3h+3,\ldots,b-1,0,\ldots,3h-1,3h-3,3h-2,3h-1),\quad
 (0,\ldots,b-1).
$$
Los intervalos invertidos son vacíos. Las listas se comprueban
por (1) de derecha a izquierda. En el signo positivo se empieza
con tres por la última entrada anterior y en $b-3$ y $b$ se usa
la derecha. En el negativo se empieza con la derecha o una marca
y en $b-3$ se usa la derecha o la marca adicional. Entre esos
reinicios y las marcas propias la derecha permite aumentar de uno
en uno. Los saltos entre marcas de una terna son al menos tres.
El cambio en cada terna $h\ge1$ es
$\pm(z^{3h}-z^{3h-3})R_3$, lo que da (2). Por ambos signos
$$
                      W_{3i}=iW_3\qquad(3i\le b,\ i\ge1).         \tag{3}
$$

Si $3\mid l$, se sigue $W_3=0$. Si $l\equiv1\bmod3$, hagamos
un período de alto $3l-3$. En la terna más a la derecha marcamos
cada $l-1$ filas, empezando en cero. En la siguiente terna a la
izquierda usamos la lista
$$
                  (3,\ldots,l-1,\ 0,\ldots,l-1,\ 0,\ldots,l-1).
$$
Las marcas son exactamente los dos ceros. La fila inicial toma
tres de la derecha. En las otras dos marcas de la vecina derecha
la lista vale dos y uno respectivamente, así que (1) da la lista.
En cada terna siguiente a la izquierda retrasamos la lista anterior
en $l-3$ posiciones cíclicas. En la nueva posición de inicio la
derecha vale cero. Donde la derecha reinicia en tres, la nueva
lista vale tres, y en el otro reinicio de la derecha en cero
la nueva lista vale tres. En los demás pasos la derecha aumenta
en uno, por lo que (1) se cumple. Los saltos entre los dos ceros
son $l$ y $2l-3$.

El histograma del período es
$3R_{l-1}+(M-1)(3R_l-R_3)$.
Por (3) y $W_l=0$ resulta $(l-M)W_3\le0$.
Como $M>l$ y $W_3\le0$, también aquí $W_3=0$.

## 4. Piezas pequeñas

El [certificado](piezas_pulsos_de_ternas.txt) consta de diez
líneas. En cada una se leen la edad máxima permitida $J$,
el ancho y las máscaras hexadecimales de abajo arriba, con el
bit de valor uno a la izquierda. Se añade por arriba una banda
ordinaria de altura tres. El [control](control_pulsos_de_ternas.py)
verifica las edades por recurrencia y los dos empates.
Si la pieza no ocupa el ancho entero se completan a la izquierda
ternas con bandas ordinarias de altura tres. No se acortan sus
edades porque su borde derecho tiene edad a lo sumo dos y
las marcas de la pieza distan horizontalmente al menos tres.

Para las seis piezas de $J=4$, el cambio en las coordenadas
$0,3$ respecto del relleno ordinario de altura tres es
$$
             (-5,21),\ (-5,11),\ (1,11),\ (-3,5),\ (3,-5),\ (0,-1).
$$
Los determinantes de pares tienen máximo común divisor uno.
Frente a cada vector se obtienen determinantes de ambos signos.
Por tanto generan todo el grupo entero y su cono es el plano,
como en [Tiras hasta seis caídas](TIRAS_HASTA_SEIS_CAIDAS.md), §2.
Como $W_3=0$, se anula $w$ en los cambios y en todo el espacio
de los empates hasta cuatro. Las dos coordenadas dadas determinan
el cambio de área cero y $R_3$ tiene área positiva.

Para las otras cuatro piezas, las cuentas desde el índice cinco
hasta $J$ son
$$
\begin{array}{c|l}
 J& q_5,\ldots,q_J\\\hline
 5&16\\
 6&5,3\\
 7&21,16,10\\
 8&7,2,2,2
\end{array}
$$
Usamos cada pieza solo cuando $J\le b+1$.

## 5. Piezas largas y anulación

Para cada $9\le J\le b+1$ hay una pieza con edad máxima $J$
y cuentas finales $4,3,2$ en $J-2,J-1,J$.
Usamos ancho nueve en el extremo derecho y coordenadas locales
desde uno. Tomamos $H=J+2$ y ponemos las marcas
$$
                 (3,4),\ (6,4),\ (9,3),\ (9,H).
$$
En las primeras cinco columnas, filas desde cinco hasta $H$,
se divide $H-4=J-2$ en treses y cuatros. En los rectángulos
de altura tres se marca la esquina superior derecha. En los de
cuatro se marcan las posiciones locales $(3,3),(5,4)$ por
[Dos marcas](DOS_MARCAS_POR_BLOQUE.md), §2.
Sobre todo el ancho nueve se agrega una banda ordinaria de
altura cuatro. En el ancho que sobra a la izquierda se usan
ternas ordinarias de alturas tres y cuatro con el mismo alto total.

Los triángulos de las cuatro marcas explícitas son internos
y disjuntos. Los de las otras partes están contenidos en sus
propios rectángulos. La separación de las cuatro marcas se sigue
también de que cada pareja difiere en al menos tres en alguna
coordenada o en la suma de las coordenadas.
Fuera de $[6,9]\times[4,H]$ las edades son a lo sumo seis
por las marcas propias. Dentro de este rectángulo, salvo en
$(6,4)$, se usa la marca $(9,H)$. La última banda no puede
acortar esas edades porque sus marcas alcanzables tienen suma
al menos $6+H+4$. Así se cuenta un rectángulo de ancho cuatro
y alto $J-1$ con la primera edad $J+1$ cambiada a cero.
Esto da las tres cuentas anunciadas.

Escribamos $w_j$ para el coeficiente del funcional en la edad $j$.
Anularemos los índices pendientes por ternas.
Supongamos $J=3i+1\le b+1$, $i\ge2$, y que $w$ ya se anula
en el espacio de empates hasta $J-3$. Pongamos
$$
             A=w_{J-2},\qquad U=2A+w_{J-1}.
$$
Como $W_{3i-2},W_{3i-1}\le0$ y $W_{3i}=0$, se tiene
$A,U\le0$ y $w_J=A-2U$. El valor en cualquier pieza con
edad a lo sumo $J$ y los dos empates es
$$
           A(q_{J-2}-2q_{J-1}+q_J)+U(q_{J-1}-2q_J).               \tag{4}
$$

Para $J=7$ los dos factores de $A,U$ en la pieza del §4
son $-1,-4$. Por tanto $A=U=0$.
Para $J\ge10$ la pieza larga da $0,-1$ y obliga a $U=0$.
La de índice $J-1$ da $3-2\cdot2=-1$ en el factor de $A$,
así que también $A=0$. Esto demuestra el paso.

Si queda un índice basta $W_b=0$. Si quedan dos, con
$J=b+1$, escribimos $a'=w_{J-1}$. Resulta $a'\le0$ por
$W_{b-1}\le0$ y $w_J=-2a'$ por $W_b=0$. Para $J=6$ se
tiene $q_5-2q_6=-1$ y para $J\ge9$ vale también
$q_{J-1}-2q_J=-1$, luego $a'=0$.
Queda probada la anulación de $w$ en todo el espacio de empates.

## 6. Retículo y conclusión

Tomemos cambios de bloques de altura múltiplo de $l+b$ frente
a pilas de las parejas ordinarias de igual altura.
Su cono es todo el espacio real de cambios. En efecto, un
funcional no positivo en los cambios se prolonga y se le resta
un múltiplo del área para anularlo en $R_l+R_b$.
Repitiendo cada bloque $l+b$ veces se cumplen las condiciones
del §2 y vale la anulación probada.
Basta una familia finita por compacidad en la esfera de los
funcionales de norma uno sobre el espacio de cambios.

El grupo generado es todo el retículo del §1.
Si $b\ge4$, toda diferencia de dos bloques de igual altura
pertenece al grupo al añadir las mismas bandas de alturas tres
y cuatro hasta completar un múltiplo de $l+b$.
Para $b=3$ las piezas del §4 con $J=4$ tienen altura múltiplo de
tres y se pueden completar con bandas de altura tres.

Las seis piezas del §4 dan por tanto todo el grupo hasta cuatro.
Para la edad cinco, cuando se necesita, la pieza respectiva da
dieciséis frente a un relleno de altura tres. Podemos obtener
también tres en la coordenada cinco con cero en las superiores.
En la última terna comparamos tres bandas de altura cuatro con
cuatro de altura tres. En las demás ternas se dejan bandas de
altura tres, que no sufren acortamiento. El borde superior es
el ordinario de las ternas y todo salto entre marcas es al menos
tres, lo que da los empates. Se obtiene uno por Bézout.
Para cada $6\le J\le b+1$ se procede igual en la última terna
con una altura $J-1$ y algunas de tres y cuatro para completar
un múltiplo de tres, frente a un relleno de alturas tres.
Se obtiene uno en la edad $J$ y cero por encima. Por eliminación
descendente esto prueba la afirmación sobre el grupo.

Completamos la familia finita del cono con los cambios usados
para el grupo. El opuesto de cada generador es una combinación
racional no negativa de los generadores porque el cono es todo
el espacio. Al quitar denominadores y agregar copias del propio
generador se obtiene su opuesto en el monoide. Se realiza así
cada cambio entero fijo mediante una pila finita de bloques.
El resto de la pila se completa con parejas ordinarias, lo que
demuestra PTNA1. $\square$

## 7. Comprobación

El [programa](control_pulsos_de_ternas.py) verifica la parte
asistida del §4 y los determinantes. Las piezas se buscaron
mediante retornos de filas como en Tiras hasta seis caídas.
Además, como control auxiliar, se comprueban las piezas largas
para $9\le J\le200$, los dos signos de (2) para $6\le b\le80$
y el período de resto uno para $4\le l\le100$ con $M=l+1$.
El [registro](pulsos_de_ternas.log) se reproduce con Python
3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_pulsos_de_ternas.py | diff - pulsos_de_ternas.log
~~~
