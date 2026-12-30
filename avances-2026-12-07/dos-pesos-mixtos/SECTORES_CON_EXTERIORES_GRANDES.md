# Sectores con exteriores grandes y una última lista sin nivelar

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Conservemos la notación de
[Tapas entre grupos](TAPAS_ENTRE_GRUPOS.md), TEG.
En la simplificación ponderada de un matroide $N$ de rango tres
sin lazos se toman una recta $A$ de centros y $e\ge2$ exteriores.
Numeremos éstos según pesos no crecientes $b_1,\ldots,b_e$.
Pongamos $P=\binom e2$. Para $c\ge1$ sea
$$
       h=\#\{i:b_i>c\},\qquad
       R(c)=\sum_{i=2}^e\left\lceil b_i/c\right\rceil,\qquad
       F(c)=P\big(2+P+R(c)\big).
$$
Llamaremos grandes a los primeros $h$ exteriores.
Si $h=0$ se entiende $b_h=+\infty$.

Usamos las listas de TEG, §2. Cada centro no simple da una
lista de base igual a su peso, agrupando a los exteriores según
las rectas distintas de $A$ que usan ese centro. Cada recta sin
centro con al menos tres puntos da una lista de base cero,
con esa recta como grupo y los restantes exteriores como
grupos unitarios.

**Teorema candidato SEG1, a mano.** Supongamos que a lo sumo
una lista tiene algún grupo con dos o más exteriores grandes.
Si hay al menos
$$
                              P+1+F(c)                             \tag{1}
$$
centros de pesos en el intervalo $[c,b_h]$, el vector $h$ de
independientes de $N^*$ es una O-sucesión pura.
Se permiten pesos arbitrarios en los demás centros.

**Corolario SEG2.** Si $e\ge3$, basta que haya al menos
$$
               P+1+F(b_3)+(e+2)P                                   \tag{2}
$$
centros de peso al menos el tercero mayor de los exteriores.
No hay condición sobre sus grupos. Esta cota depende solo
de $e$ y de $\lceil b_2/b_3\rceil$.

En efecto, tras descartar los centros no simples, a lo sumo $P$,
y elegir un centro simple $p$, si quedan $(e+2)P$ centros de
peso al menos $b_2$ se aplica la prueba de TEG1, §5.
En otro caso quedan al menos $F(b_3)$ de pesos entre $b_3$ y
$b_2$, con $b_3<b_2$. Con $c=b_3$ solo hay dos exteriores
grandes y su pareja aparece junta en a lo sumo una lista.
Esto permite aplicar la prueba de SEG1 a esos centros.
Incluso cuando hay más de dos grandes se puede usar SEG1 si
todas las parejas entre ellos que aparecen en listas están
en una sola de ellas.

## 2. Preparación y cambios de orden

Bajo (1) elegimos un centro simple $p$ y reservamos $F(c)$
centros simples más de pesos admisibles.
Usamos el tablero de TEG, §2, formado por una tira rectangular
y una escalera superior de todas las parejas exteriores.
El histograma que hay que construir es el del §2 de TEG en la
tira más los productos $[b_i][b_j]$ de todas esas parejas.

Guardamos para el final la lista excepcional de SEG1 si existe.
Si no, añadimos como última lista una de base cero y todos sus
grupos unitarios, sin aporte requerido en la tira. Mantenemos
el índice uno en primer lugar en los órdenes de entrada y salida
de todos los tramos. Incluso en la lista excepcional se pueden
ordenar por grupos empezando con el índice uno.

Para cambiar de orden antes de pasar de una lista a la siguiente,
incluida la última, usamos
[Rotar por diagonales](ROTAR_POR_DIAGONALES.md), RPDG3.
Dejando fijo el primer elemento se mueven sucesivamente al final
el segundo del orden buscado, el tercero y así hasta el último.
El movimiento de $i$ requiere tantos centros simples como sean
necesarios para que la suma de sus pesos alcance $b_i$ por
primera vez. Como todos tienen peso al menos $c$, alcanzan
$\lceil b_i/c\rceil$. El aporte de las bandas de cambio de orden
coincide con el de los centros empleados en ellas.

Al pie se ponen las capas de todos los centros simples sobrantes
y distintos de $p$ en el orden escogido para el primer tramo,
una por centro con su propia altura. Los cambios de orden
y los demás consumos pueden determinarse antes de poner esas
capas. No se necesita cambiar de orden al entrar al primer tramo.

## 3. Sectores para las listas anteriores a la última

Para cada una de esas listas formamos sectores, es decir,
intervalos del ancho total que agrupan columnas enteras.
Si hay grandes, damos un sector a cada uno. Ponemos primero
el sector del índice uno. Cada grupo queda en un solo sector,
lo que es posible porque no contiene dos grandes.
En cada sector ordenamos los exteriores por grupos consecutivos,
empezando por el grande de ese sector y su grupo.
Si no hay grandes usamos un solo sector y empezamos por el
índice uno.

Tomamos una capa ordinaria protectora con ese orden y altura
el peso de un centro reservado. Medimos desde el borde superior
de esa capa. Sea $d$ la base de la lista.
En cada sector de $m$ exteriores aplicamos TEG, §§3–4, a todas
sus columnas como un conjunto $S$ de tamaño $m$, incluso si hay
grupos unitarios. Se empieza con la escalera de base $d$ con
tapas y se hacen $\binom m2$ intercambios para nivelarla.
Si $m=1$ la escalera es solo la altura $d$ y no hay intercambios.

En paralelo hacemos $n$ pasos, donde $n$ es el máximo de
$\binom m2$ entre los sectores de la lista. El paso $j$ usa un
centro reservado de peso $c_j$ común a todos los sectores.
En cada uno hacemos su intercambio $j$ o bien, si ya se
terminaron, agregamos una capa ordinaria de altura $c_j$.
En los sectores terminados se usa el orden original. El cierre
del tramo lleva en todos ellos otra capa ordinaria de ese orden,
con el peso de otro centro reservado.

En cada sector se aplica la prueba de TEG1. En efecto todos
los pesos exteriores salvo tal vez el primero del sector son
a lo sumo $c\le c_j$, y lo mismo vale con el peso de la capa
de cierre en lugar de $c_j$. El uso de $S$ completo en cada
sector es válido porque en TEG el requisito para dejar un
exterior fuera de $S$ es que su grupo sea unitario. Un exterior
de grupo unitario también puede quedar dentro. Entonces
contribuye en la primera altura con $[b_i][d]$, y los productos
de sus parejas en el sector se pagan mediante tapas.
Si se empieza a poner capas ordinarias antes del cierre, la
primera de ellas restablece el orden exactamente como lo
hacía el cierre en TEG.

### Contacto entre sectores

Consideremos el extremo derecho de un sector.
A partir de la altura inicial hay allí una marca exactamente
en cada nivel de referencia
$$
                   d,\quad d+c_1,\quad d+c_1+c_2,\quad\ldots ,
$$
omitiendo la altura cero y contando también el cierre con el
correspondiente peso adicional. En efecto en la primera
escalera esa columna no tiene tapas ni alturas adicionales.
En los intercambios el extremo derecho es una esquina marcada
incluso si la pareja del paso lo contiene. Cada celda del
sector puede alcanzar la marca de ese extremo en el primer
nivel de referencia a su altura o por encima de ella.

Si hay un sector posterior, las abscisas de todas sus marcas
están al menos $b_h$ columnas más a la derecha que el extremo
que examinamos. En la parte inicial se debe a que se empieza
por un grande. En los intercambios el primero solo cambia su
posición en el último intercambio del recorrido de cada pivote,
donde queda en una pareja con marca en su extremo derecho.
Luego se restablece el orden original. Por tanto tampoco se
marca a menor distancia en ese proceso.

Para una fila positiva de altura a lo sumo $d$ basta observar
que toda marca posterior sobre la protección inicial tiene
ordenada al menos $d$. En una fila más alta faltan a lo sumo
$b_h-1$ pasos verticales para el primer nivel de referencia
disponible, porque todos los pesos de los pasos y del cierre son
a lo sumo $b_h$. La ventaja vertical de una marca alcanzable de
un sector posterior no compensa por tanto el avance horizontal.
Dentro de la protección inicial también valen los contactos,
pues los sectores son intervalos enteros y las marcas de esa
capa se encuentran por debajo de las otras que podrían intervenir.

Así se suman las contribuciones de los sectores. Se obtiene
exactamente la contribución (2) de TEG de la lista, además de
los centros simples que intervienen en los pasos y las dos
protecciones. El alto total usado en el tramo es la base $d$
más la suma de los pesos de esos centros.

## 4. La última lista

En el orden de sus grupos, empezando por el índice uno,
ponemos únicamente la escalera inicial de TEG sobre $S=Q$,
con base $d$ de esta última lista y con las tapas de TEG, §4.
En esta etapa se usa todo el ancho junto. Las alturas son
$$
                        d+\sum_{j\text{ posterior a }i} b_j
$$
en cada columna $i$. Es exactamente la parte que falta al
tablero, incluida su escalera superior.
Como no hay nivelación, la cuenta de TEG da
$$
       \sum_G \big([d][w(G)]+T(G)\big)
        +\sum_{\substack{\{i,j\}\subset Q\\\text{de grupos distintos}}}
             [b_i][b_j]
       =\sum_G \big([d][w(G)]+C(G)\big)+\sum_{i<j}[b_i][b_j].
$$
De este modo se obtienen a la vez el aporte de la última lista
y todos los productos de las parejas exteriores.
Si $d=0$ y todos los grupos son unitarios se recupera el
relleno de la escalera exclusivamente por parejas.

Las uniones verticales entre tramos satisfacen la regla de
RPDG, §2. En los tramos del §3, con su base local en cero y
altura total $H$, en la fila inferior la suma de coordenadas
del destino es al menos el extremo de columna de entrada, y en
la superior es $H$ más el extremo de salida. Para la última lista
solo se pide la desigualdad de entrada en cada columna no vacía.
Se cumple porque las marcas se hallan en los extremos de sus
columnas y tienen ordenada positiva. Estos mismos contactos
valen si no se necesitó una banda para cambiar el orden.

Hay a lo sumo $P$ listas reales. Antes de la última se necesitan
a lo sumo $P$ tramos con dos protecciones y a lo sumo $P$
pasos por tramo, así como a lo sumo $P$ cambios de orden de
coste a lo sumo $R(c)$ cada uno. Se respeta la reserva $F(c)$.
El alto rectangular coincide con la masa de los centros
distintos de $p$ porque cada base positiva se cuenta una sola vez
y se han usado todos los centros simples correspondientes.
Se obtiene el histograma requerido, lo que prueba SEG1 y
completa el corolario. $\square$

## 5. Control auxiliar

El [programa](control_sectores_con_exteriores_grandes.py) utiliza
la generación de listas y las cuentas por rectas del
[control de TEG](control_tapas_entre_grupos.py). Comprueba
100 tableros de tres a nueve exteriores con dos a cinco grandes.
En 75 se usa una lista excepcional y en los otros 25 se deja
el cierre para una lista de grupos unitarios.
Se ensayan 2 533 rotaciones, 970 sectores en 324 listas previas
a la última y 3 392 tapas en total. El programa compara las
edades calculadas por recurrencia en 1 741 429 celdas con las
cuentas pedidas por las rectas que evitan a $p$.

El [registro](sectores_con_exteriores_grandes.log) se reproduce
con Python 3.12 y aserciones activas.

~~~sh
python3 -B control_sectores_con_exteriores_grandes.py | diff - sectores_con_exteriores_grandes.log
~~~
