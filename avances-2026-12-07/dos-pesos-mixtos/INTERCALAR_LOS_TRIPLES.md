# Intercalar los triples antes de los rayos de pesos uno y dos

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ un matroide de rango tres sin lazos. Los puntos de su
simplificación tienen pesos dados por las multiplicidades de
las clases paralelas. Fijemos un punto $p$ de peso arbitrario.
Los rayos son las rectas por $p$ sin el propio punto.
Las transversales son las rectas que evitan $p$, incluidas
las de dos puntos. La masa es la suma de los pesos.
Llamaremos ligeros a los puntos distintos de $p$ que pesan
uno o dos. En cada rayo $i$ denotamos por $g_i$ su masa ligera
y ponemos
$$
                G=\sum_i g_i,\qquad s=G-\max_i g_i .
$$

**Teorema ITR1, candidato a mano.** Si toda transversal tiene
masa a lo sumo seis y $s\ge85$, el vector $h$ de independientes
de $N^*$ es una O-sucesión pura. La construcción admite
cualquier número de puntos de peso tres y cualquier reparto
de esos puntos entre los rayos.

La hipótesis de masas se cumple, en particular, cuando $p$ pesa
al menos seis y $h_{r-4}\ge h_{r-5}$, con $r$ el rango del dual.
Esto se sigue de [Contacto](CONTACTO_Y_TRES_CAIDAS.md), CT, §1.
Usaremos [Tiras de cuatro filas](TIRAS_DE_CUATRO_FILAS.md), TC,
con una precisión sobre la primera columna.

## 2. Tableros al separar partes de un rayo

Sea $W$ la masa de todos los puntos salvo $p$. Dividamos cada
rayo en partes de masas positivas y ordenemos todas las partes,
permitiendo que partes de un rayo estén separadas por las de otros.
En la posición de una parte de ancho $d$ llamemos $X$ a la masa
total anterior y $\mu$ a la masa todavía pendiente del propio
rayo, incluida esa parte. Pongamos en las $d$ columnas de
abscisas $X,\ldots,X+d-1$ la altura común
$$
                             W-X-\mu .                            \tag{1}
$$
Es la masa de los demás rayos que sigue en la lista.
Supondremos que las alturas no crecen. Se admiten columnas vacías.

Conservamos así el criterio del tablero de CT, §2. En efecto,
en el tablero $E$ resultante la abscisa $x$ y la altura $H_x$
cumplen $x+H_x\le W-1$. Contando también las columnas vacías,
cada parte aporta al multiconjunto de $x+H_x$ los enteros
$$
                   W-\mu,\ldots,W-\mu+d-1 .
$$
Cada rayo de masa total $m_i$ aporta por tanto una vez cada
entero desde $W-m_i$ hasta $W-1$. La serie del tablero es
$$
                  H(E)=\sum_{x=0}^{W-1}
                       \frac{t^x-t^{x+H_x}}{1-t}.
$$
Coincide con la del tablero de rayos de CT por la igualdad de
multiconjuntos. También se mantiene la cota $x+y\le W-2$ en
todas las celdas. Al cerrar hacia abajo las cajas de las marcas
de grado $W+a_p-3$, con $a_p$ el peso de $p$, las alturas son
positivas por esa cota y la serie se calcula como en CT.
Si quitar $p$ deja rango dos ya sirve el producto de CT.

En consecuencia basta marcar $E$ para que las edades, medidas
hasta una marca avanzando arriba o a la derecha, sean finitas
y su histograma sea la suma sobre las transversales de
$$
             T(L)=\frac{|L|-1-\sum_{x\in L}t^{a_x}+t^{w_L}}
                              {(1-t)^2},
$$
con $a_x$ el peso del punto y $w_L$ la masa de la transversal.
Usamos $T=0$ para cero o un punto y $[b]=1+\dots+t^{b-1}$
para $b\ge1$. Al quitar de una transversal un punto de peso $d$
que deja masa $b>0$ se resta del objetivo $[d][b]$.

## 3. Sacar todos los pesos de tres en adelante

Suponemos $s\ge2$ en esta sección. Todos los pesos distintos
del de $p$ son a lo sumo cinco pues cada punto tiene una
transversal con algún punto de otro rayo.

Hagamos una parte por cada punto no ligero distinto de $p$.
Pongamos esas partes al principio, agrupadas por rayo en orden
creciente de $g_i$, incluidos los ceros. El resto de cada rayo
se pondrá como una parte única de ancho $g_i$ cuando sea positivo.
Para esas partes ligeras elegiremos un orden que empiece por
una de masa máxima.

Las alturas de (1) son constantes dentro de cada grupo de
puntos no ligeros. Para el grupo del rayo $i$ se tiene altura
$$
                   G-g_i+\sum_{j\text{ posterior}}(m_j-g_j).
$$
Así las alturas no crecen entre grupos. La última es al menos
$s$, que es la primera altura del tablero de las partes ligeras.
En este último tablero las alturas decrecen.

Para cada punto inicial de peso $d$ miremos las transversales
que pasan por él y tomemos como partes verticales de su columna
de ancho $d$ las masas positivas $b$ que quedan después del
punto en esas transversales. Suman la altura de la columna
porque cada punto posterior de otro rayo pertenece exactamente
a una transversal de la lista. Marquemos la esquina superior
derecha de cada rectángulo de lados $d,b$. Si se conservan sus
edades, los histogramas retirados del objetivo son justo los
de esos rectángulos. Queda el objetivo de las transversales
restringidas a puntos ligeros.

Todas las partes verticales miden a lo sumo tres. Entre columnas
de ancho al menos tres no se acortan edades. En efecto la celda
del borde derecho de un rectángulo usa a lo sumo dos pasos
verticales y llegar a cualquier marca en la columna siguiente
cuesta al menos tres. Las marcas en columnas posteriores
quedan todavía más lejos. El mismo argumento protege todo el
rectángulo descontando el avance horizontal hasta el borde.

### Contacto con el tablero ligero

Si la última columna retirada tiene ancho cuatro o cinco,
sus partes verticales son de tamaño a lo sumo dos. Las edades
quedan protegidas aunque se marque todo a la derecha.
Si es de ancho tres, cada parte de tamaño tres proviene
de un conjunto de puntos ligeros de tipo $12$ o $111$.
En efecto ya no hay puntos posteriores de peso tres o más.
El conjunto sigue siendo una transversal de masa tres en la
restricción ligera con $p$, y conjuntos correspondientes a
partes distintas dan transversales distintas. Sea $M$ el número
total de transversales ligeras de masa tres. El número $f$
de partes de tamaño tres de la última columna es a lo sumo $M$.

Pongamos esas $f$ partes primero desde abajo. Solo debemos evitar
marcas en la primera columna del tablero ligero en las filas
$$
                             0,3,\ldots,3f-3                      \tag{2}
$$
si esas celdas existen. En efecto la esquina inferior derecha
de cada rectángulo de alto tres tiene edad dos. Basta que su
vecina a la derecha, cuando exista, tenga edad al menos uno.
Las celdas del borde con edades menores no requieren protección.

Esto reduce el problema a un tablero de pesos uno y dos con a
lo sumo $M$ sitios que deben quedar sin marcar en la primera
columna. Si faltan los pesos no ligeros, la lista de sitios es
vacía. La reducción hasta aquí no usa el umbral 85.

## 4. Reservar los dominós

Volvemos a $s\ge85$. Si hay a lo sumo un punto de peso uno
fuera de $p$, sirve [Un unitario](UN_UNITARIO_ENTRE_TRIPLES.md).
Supongamos al menos dos.

### Orden de las masas ligeras

Apliquemos TC, §§1–5, a la restricción ligera, omitiendo los
rayos de masa ligera nula. Empezamos por una masa $g_i$ máxima.
Para dos o más masas impares o para ninguna, TC permite ese
inicio. En caso de una sola masa impar, TC coloca la impar
al final y propone trasponer el tablero si se pide que vaya al
principio. Necesitamos conservar las parejas de columnas de
esa construcción. Justificaremos que si la única impar es
máxima podemos empezar por ella sin trasponer.

Recordemos las cantidades de TC.
Sea $\beta$ el número de transversales ligeras de masa cinco,
$S$ la suma sobre las transversales ligeras de la parte entera
de la mitad de su cantidad de unitarios, y $L$ la pérdida
al emparejar columnas para cuadrados de lado dos. Con una
única masa impar $g_*$ sigue valiendo $L=G-g_*$ en cualquier
posición por TC, (2). En TC, §4, basta
$$
                            B=2M+S+2\beta\ge L .                  \tag{3}
$$
En efecto no se usa entonces la cota de $O$ que necesitaba
la posición final de la impar. Las estimaciones previas de
capacidad y protección de TC, §§3–4, valen con el nuevo orden,
pues solo usan las cotas de masa, área, desniveles y pérdida.

Por TC, §5, con dos o más unitarios se tiene (3) excepto
posiblemente cuando hay dos unitarios en un rayo y uno en
otro, sin más unitarios. En este caso el segundo rayo es el
único impar. Supongamos que su masa $g_*=1+2d_1$ es máxima.
Denotemos por $d_0$ la cantidad de dobles del primer rayo
mencionado y por $e$ la de dobles de los demás rayos fuera
de esos dos. La cota del caso $z=1$ de TC, §5, da
$$
 B\ge2d_0+2(d_1+e-1),\qquad L=2+2d_0+2e.
$$
Basta si $d_1\ge2$. Si $d_1\le1$, la maximalidad implica
$d_0=0$ y $2+2e\ge85$. Los pares de unitarios entre rayos
son dos y los de unitario con doble entre rayos son
$2d_1+3e$. Por TC, (7), se tiene $B\ge2d_1+3e-6\ge L$.
Queda justificado el orden pedido.

### La primera pareja de columnas

En TC se toman parejas de columnas consecutivas desde la
izquierda. Dentro de la altura común de cada pareja se apilan
rectángulos de ancho dos y alturas cuatro, tres y dos, y
dominós horizontales. En los rectángulos solo está marcada
la esquina superior derecha. En un dominó horizontal se marca
el extremo derecho. En los desniveles se usan dominós verticales
y eventualmente celdas sueltas.

Los sitios (2) que están en el tablero ligero pertenecen
a la altura común de la primera pareja de columnas.
Si el primer rayo ligero tiene masa al menos dos, esto es
inmediato. Si tiene masa uno, todos tienen masa uno y la
altura común es $G-2$. Las ordenadas de (2) son a lo sumo
$G-3$, porque $3f$ no supera la altura de la última columna
retirada, a lo sumo $G$.

Antes de partir dominós en celdas sueltas, cada uno de esos
sitios está sin marcar. Para conservarlo basta reservar
el dominó horizontal que lo cubra, si es el caso.
Esto pide a lo sumo $f\le M$ reservas adicionales.
En TC, al final del reparto del §4, ya se reservan a lo sumo
$\beta$ dominós para proteger los rectángulos de altura tres.
Se mantienen exactamente $M+\beta$ dominós. Por tanto entran
las dos listas y se puede proceder con el reparto de TC.
La primera columna cumple la protección de (2) sin alterar
el histograma ligero. El §3 completa el histograma y el §2
da el ideal puro. $\square$

## 5. Control auxiliar

La prueba es a mano. El [programa](control_intercalar_los_triples.py)
construye 48 ejemplos con varios rayos de triples, a lo sumo
un doble y transversales de masa seis que pasan por el último
triple. Comprueba la igualdad del multiconjunto de sumas
$x+H_x$, el orden de alturas y todas las edades frente a las
cuentas de las transversales. En esos ejemplos el tablero ligero
se llena solo con dominós y sueltas. Se comprueban 2 000 sitios
reservados, incluidos casos en que la mayor masa ligera es uno.
El [registro](intercalar_los_triples.log) se reproduce con
Python 3.12 y aserciones activas.

~~~sh
python3 -B control_intercalar_los_triples.py | diff - intercalar_los_triples.log
~~~
