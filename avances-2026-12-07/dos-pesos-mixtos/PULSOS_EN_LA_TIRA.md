# Pulsos de edades en la tira de una recta larga

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Sea $N$ un matroide de rango tres sin lazos. Los pesos de su
simplificación son las multiplicidades de las clases paralelas.
Fijemos una recta $A$. Sus puntos se llaman centros. Los demás
puntos, los exteriores, tienen pesos $b_1,\ldots,b_e$.
Sea $K=\sum_i b_i$ la masa exterior.

**Teorema candidato PET1, a mano.** Supongamos $e\ge2$.
Cada una de las condiciones siguientes basta para que el vector
$h$ del complejo de independencia de $N^*$ sea una O-sucesión pura.

1. Hay al menos $5K^5$ centros de peso uno.
2. Los exteriores tienen peso uno y hay al menos $5K^5$ centros.

No se acotan los demás pesos, ni en el segundo caso se pide
que se repita un peso de centro. Tampoco se limita el número de
caídas del vector. Las potencias del enunciado se toman por
comodidad.

## 2. Dos bandas

Consideremos un tablero de ancho $K$ con columnas numeradas de
izquierda a derecha desde uno. Se avanza hacia arriba o a la derecha.
Cada celda marcada tiene edad cero y las otras tienen edad igual
a la distancia mínima a una marca. Las edades satisfacen la regla
de sumar uno al mínimo de las edades de las sucesoras, tomando
infinito fuera del tablero. Escribimos el histograma como polinomio
en $z$ y $[c]=1+z+\cdots+z^{c-1}$.

En una banda de alto $c$ y ancho $K$ la marcación ordinaria
consiste en marcar toda la fila superior y nada más.
Da $K[c]$, independientemente de las celdas de arriba.

**Lema PET2.** Sean $c,d\ge2$. En dos bandas consecutivas de
altos $c,d$, leídos de arriba abajo, y para
$$
                 1\le j\le\min(K-2,c-1,d-1),
$$
se pueden obtener los dos histogramas
$$
                  K([c]+[d])\pm(z^j-1).                            \tag{1}
$$
Para el signo positivo basta que en las primeras $j$ columnas
haya una marca en la fila inmediatamente superior. Para el
negativo basta que en las primeras $j$ columnas la edad en esa
fila sea al menos $j$, permitiendo la ausencia de esa fila.
La condición del signo negativo también se satisface con una banda
ordinaria de altura al menos $j+1$ inmediatamente encima.

La construcción cambia solo las primeras $j+1$ columnas.
Numeramos las filas de arriba abajo desde cero. Dentro de esas
columnas llamamos columna $i$ a la de índice original $j+1-i$,
para $0\le i\le j$. El índice interno aumenta hacia la izquierda.
Marcamos en la columna cero las filas $c-1,c$.
Sus edades, en orden de lectura, son
$$
                (1,\ldots,c-1,0)\quad (0,1,\ldots,d-1).
$$
En efecto, para las primeras $c-1$ filas sirve la columna ordinaria
de la derecha. La fila superior, si existe, aporta aquí una
distancia de al menos uno en la primera celda.

En el pulso positivo marcamos en cada columna $1\le i\le j$
las filas $c+d-i,c+d-1$, una sola cuando coinciden.
Las edades son
$$
    (1,\ldots,c-1,i)\quad(i,\ldots,d-1,0,\ldots,i-2,0).
$$
El intervalo $0,\ldots,i-2$ es vacío para $i=1$.
Esto da $[c]+[d]+z^i-z^{i-1}$ en esa columna.
Para verificar las edades por la regla de sucesoras, en la primera
banda la fila inicial usa la marca de arriba. Las edades aumentan
de una en una hasta la penúltima fila y en la última se usa la
columna de la derecha. En la segunda banda se comienza con $i$
por la vecina derecha y se sigue el incremento de uno hasta
las marcas indicadas, con reinicio en cada marca.

En el pulso negativo marcamos en cada columna $1\le i\le j$
las filas $c-i-1,c$, y en la columna uno también la fila $c-1$.
Las edades son
$$
        (i+1,\ldots,c-1,0,\ldots,i-1,i-1)\quad(0,\ldots,d-1).
$$
El intervalo inicial es vacío para $i=c-1$.
La primera fila no marcada toma su valor de la columna
de la derecha si es la fila de índice cero. El incremento
de uno se conserva hasta la primera marca. Luego vuelve
a funcionar hasta la penúltima fila de la primera banda.
La última tiene la marca adicional cuando $i=1$ y en otro
caso usa la derecha. La segunda banda es ordinaria.
Esto da $[c]+[d]-z^i+z^{i-1}$.
En ambos signos, al sumar sobre las columnas resulta (1).

Para una sucesión de pulsos positivos basta comenzar bajo una fila
de marcas y usar índices $j$ no crecientes. En efecto, al terminar
un pulso positivo quedan marcadas las primeras $j$ celdas de
la última fila. Para una sucesión de pulsos negativos basta que la
última fila anterior tenga edades suficientes en cada paso, pues
la última fila del pulso tiene todas las edades iguales a $d-1$.

## 3. El tablero y su objetivo

Un centro es simple si toda recta que lo une a un exterior
solo tiene dos puntos. Hay a lo sumo $\binom e2$ centros no
simples. Cada uno determina un par exterior y la recta de ese
par solo puede cortar a $A$ en un punto.
Tomemos como $p$ un centro simple. Usamos el tablero de
[Contacto](CONTACTO_Y_TRES_CAIDAS.md), CT, §2,
como en [Tiras](TIRAS_CON_SEIS_EXTERIORES.md), TSX.
Los rayos desde $p$ son los exteriores, tomados de uno en uno,
y el rayo $A\setminus\{p\}$, de masa $D$, que ponemos al final.

El tablero consiste en una tira rectangular de ancho $K$ y alto
$D$ y, encima, una escalera de área $\sum_{i<j} b_i b_j$.
Esta última tiene, en el orden exterior fijado, una franja
de ancho $b_i$ y altura $\sum_{l>i} b_l$ por cada $i$.
Marcamos todas sus celdas.

Por CT basta obtener el histograma
$$
       q=\sum_{L\not\ni p} T(L),\qquad
       T(L)=\frac{|L|-1-\sum_{x\in L}z^{a_x}+z^{w_L}}{(1-z)^2},       \tag{2}
$$
donde $a_x$ es el peso y $w_L$ la masa de la recta.
Se incluyen todas las rectas de dos puntos. En (2) se usa la
misma fórmula para un conjunto $U$ de exteriores en una recta,
escribiendo $T(U)$, de modo que $T(U)=0$ si es un punto solo.
Si $U$ tiene masa $w$ y $L$ consta de $U$ y un centro de peso $u$,
$$
                    T(L)=[u][w]+T(U).                              \tag{3}
$$
Esto se verifica por los numeradores. En particular un centro
simple de peso $u$, distinto de $p$, aporta $[u]\sum_i[b_i]$.

Cada centro $x\ne p$ reparte los exteriores en grupos $U$
por las rectas diferentes de $A$ que lo contienen. Una recta
que evita todos los centros se llamará libre. Cada par exterior
está en un único grupo de un centro distinto de $p$ o en una
única recta libre. En particular, si hay $E$ centros no simples
y $F$ rectas libres,
$$
                           E+F\le\binom K2 .                        \tag{4}
$$
La suma de los $T(U)$ y de los $T(L)$ de rectas libres tiene
área exactamente la de la escalera, pues el valor en uno es
la suma de los productos de pesos sobre los pares. La identidad
se obtiene también iterando (3) para puntos cualesquiera.
Así $q(1)$ es el área de todo el tablero.

## 4. Cuando abundan los centros simples de peso grande

Aquí todos los exteriores son unitarios. Supongamos que quedan
al menos $4K^2$ centros simples distintos de $p$ con peso
$\ge K-1$. Los llamaremos grandes en esta sección.

En la tira usemos una banda de altura igual al peso por cada
centro distinto de $p$. En una banda de un centro simple
se usa la marcación ordinaria. Para un centro no simple de peso
$u$, dividamos el ancho de su banda según los tamaños $w$ de
sus grupos, marcando la esquina superior derecha de cada
rectángulo. Antes de los pulsos se quieren las edades propias
de estos rectángulos. Dan exactamente las partes $[u][w]$
de (3).

Reservemos una banda ordinaria grande inmediatamente encima de
cada centro no simple. Esto impide el acortamiento de las edades.
Dentro de la banda de un no simple no hay marca más cercana que
la esquina asignada. Para salir por arriba se necesita el número
de pasos hasta la fila superior propia, uno más para salir y
al menos $K-2$ pasos desde allí, suficiente incluso para el
mayor desplazamiento horizontal $w-1$. Los centros simples con
marcación ordinaria no necesitan ninguna protección.

Sea $Z$ la suma de los $T(U)$ y de los términos de rectas libres
del §3. Como todos los exteriores son unitarios, $Z$ tiene grado
a lo sumo $K-2$ y cuenta total $\binom K2$.
La escalera ya aporta esa cantidad de celdas a edad cero.
Por tanto basta un pulso positivo de índice $j$ por cada unidad
del coeficiente de $z^j$ en $Z$ para $1\le j\le K-2$.
Tomemos dos bandas grandes nuevas por pulso y pongámoslas
inmediatamente debajo de la escalera, en orden de índices no
crecientes. La escalera tiene una fila de marcas en las primeras
$K-1$ columnas y sirve para iniciar los pulsos.
La cuenta de bandas grandes empleadas no supera $E+2\binom K2$
por (4). Se mantienen todas las protecciones al colocar las otras
bandas debajo en cualquier orden que respete las reservas.

Así se obtiene (2). No se requirió igualdad de alturas en ninguna
pareja de bandas. Si $K=2$ la lista de pulsos es vacía.

## 5. Una reserva de altura acotada

Damos una segunda construcción, ahora con exteriores de pesos
cualesquiera. Denotemos por $b_*$ el mayor peso exterior.
La hipótesis de esta sección es una de las siguientes,
siempre contando centros simples distintos de $p$.

* Hay al menos $4K^5$ de peso uno. Tomamos $s=b_*$.
* Todos los exteriores son unitarios y hay al menos $4K^4$
  centros simples de un mismo peso $s$ con $1\le s<K-1$.

En ambos casos $1\le s\le K-1$, pues $e\ge2$.
Tendremos una reserva de $R=4K^4$ bandas ordinarias de altura $s$.
En el segundo caso viene directamente de los centros indicados.
En el primero separamos $R$ grupos de $K$ centros simples
unitarios. Por grupo el histograma asignado es $K\sum_i[b_i]$.
Tomamos para él una banda ordinaria de cada altura $b_i$, contando
con repetición. Elegimos de cada grupo una banda de altura $s$
para la reserva. Las demás también se conservarán.

### Las bandas de los centros no simples y de las rectas libres

A cada centro no simple de peso $u$ le damos una banda de
altura $u+K$. Dividimos el ancho según las masas $w$ de
sus grupos. A cada recta libre de masa $w$ le damos una banda
de altura $K$ y empleamos solo sus últimas $w$ columnas para
la misma regla con $u=0$. Las demás celdas de esta banda se marcan.

En cada uno de los rectángulos indicados, con coordenadas locales
$(x,y)$ desde cero y con $y$ creciente hacia arriba, marcamos las
celdas que cumplen
$$
                        x+y\ge l,\qquad l=w+u-2 .
$$
Esta es la regla de TSX, §5, para separación uno.
La edad es $(l-x-y)_+$, pues la diagonal se alcanza subiendo
en la misma columna. Para ver que no se acorta al poner varios
grupos en una misma banda, contemos las sumas de coordenadas desde
el origen de la banda. En un grupo de abscisa inicial $v$ toda
marca tiene suma al menos $v+w+u-2$. La cota para el grupo siguiente
es mayor, porque $v+w$ es su abscisa inicial.
Las marcas más a la izquierda que el grupo no son alcanzables.
Tampoco acortan las edades las marcas superiores, pues
$v+w+u-2<u+K$.

En una recta de este tipo, para $j\ge s$ el coeficiente de
$z^j$ en $T(L)$ es, por (2),
$$
               (w+u-j-1)_+-(u-j-1)_+
               =\min\{w,(l+1-j)_+\}.                               \tag{5}
$$
Se desarrolla desde las potencias altas, usando
$(b_i-j-1)_+=0$. La expresión vale también con $u=0$ en
las rectas libres. Como $s\ge1$, el último miembro es precisamente
la cantidad de celdas de edad $j$ en el rectángulo marcado,
por la longitud de la diagonal $x+y=l-j$.
Quedan correctas todas las edades desde $s$ en esas bandas.
El alto añadido es $K(E+F)$, incluso con pesos $u$ arbitrarios.

### Orden en la tira

Directamente debajo de la escalera colocamos todas las bandas
del apartado anterior. El alto disponible para el resto de la
reserva es
$$
                           L=Rs-K(E+F).
$$
Ponemos debajo de esas bandas $f$ filas enteras marcadas, con
$1\le f\le s$ y $f\equiv L\pmod s$.
Siguen $H=(L-f)/s$ bandas ordinarias de alto $s$.
Por (4),
$$
                        H\ge 4K^4-K^3-1>2K^4+2 .                   \tag{6}
$$

Bajo las $H$ bandas van los centros simples no usados para
formar la reserva ni sus grupos. Para cada uno de peso $u$
usamos altura $u$ y dividimos el ancho según los $b_i$ en
un mismo orden en todas estas bandas. Marcamos cada esquina
superior derecha. Al coincidir las divisiones verticales,
las edades en todos esos rectángulos se calculan con su
propia esquina. Para evitar acortamientos por arriba,
la última de las $H$ bandas se mantendrá ordinaria. Por tanto
salir por arriba tras alcanzar la fila superior del conjunto
cuesta otros $s$ pasos hasta una marca, suficientes frente al
avance horizontal máximo de $b_*-1$ en esa fila.
Más abajo todavía se colocan las bandas ordinarias
de los grupos de unitarios que no se eligieron para la reserva
si las hay. Estas no requieren protección.

### Correcciones exactas

Llamemos $v$ al histograma completo antes de los pulsos.
Ya tenemos $v_j=q_j$ para $j\ge s$.
Así lo dan (5) y la elección de la reserva, cuyas celdas no
llegaban a esas edades.
Para $1\le j<s$, la diferencia exacta es
$$
      q_j-v_j=K(R-H)-
      \sum_L\sum_{i\in U_L}(b_i-j-1)_+,                             \tag{7}
$$
donde $L$ recorre las rectas diferentes de $A$ de los centros
no simples y las libres, con exteriores $U_L$. En efecto,
la misma expansión de (5) tiene ahora las restas adicionales
de los exteriores en la recta. Se cambian $R$ bandas ordinarias
por $H$ y no hay contribuciones positivas de edad desde las
marcas de la escalera o de las $f$ filas.

Cada centro no simple reparte una masa $K$ y cada recta libre
tiene masa a lo sumo $K$. Así la suma doble de (7) es como
máximo $K(E+F)$, mientras
$$
              K(R-H)=K\frac{K(E+F)+f}{s}\ge K(E+F).
$$
Bastan entonces pulsos positivos. La cantidad requerida es
$$
                \sum_{j=1}^{s-1}(q_j-v_j)
              \le sK(R-H)=K(K(E+F)+f)\le K^4 .
$$
La última desigualdad usa (4), $f\le K-1$ y $K\ge2$.

Hagamos los pulsos en las primeras bandas de las $H$,
bajo las $f$ filas de marcas, en orden de índices no crecientes.
Por (6) hay suficientes bandas y la última sigue ordinaria.
Se aplica PET2 pues $s\le K-1$. Para $s=1$ no hay pulsos que hacer.
Hemos ajustado todas las edades positivas y por el área coincide
la cuenta de marcas. Se obtiene (2).

## 6. Conclusión

En la primera hipótesis de PET1, al omitir $p$ y los centros
no simples quedan al menos $5K^5-1-\binom K2\ge4K^5$
centros simples unitarios, por lo que se aplica el §5.

En la segunda hipótesis, si no se aplica el §4 quedan al menos
$$
                  5K^5-1-\binom K2-4K^2\ge4K^5
$$
centros simples de peso menor que $K-1$. Como hay a lo sumo $K$
posibles pesos, alguno se repite al menos $4K^4$ veces.
Se aplica nuevamente el §5 y termina la prueba. $\square$

El signo negativo de PET2 se incluye como propiedad adicional de
las tiras. Para PET1 solo se usó el positivo.

## 7. Controles auxiliares

El [programa](control_pulsos_en_la_tira.py) comprueba PET2 con
ambos signos en 4218 ejemplos, incluyendo pares de alturas
distintas. Después arma 160 tableros de las tres construcciones
de los §§4 y 5. Para mantener pequeños los ejemplos se dan solo
las bandas necesarias según las frecuencias de cada tablero.
Se calculan las edades por vecindad, se comparan los histogramas
completos con (2) y se verifica (7) en los casos correspondientes.
En total se recorrieron 4 533 850 celdas.

El [registro](pulsos_en_la_tira.log) se reproduce con Python
3.12 y aserciones activas.

~~~sh
python3 -B control_pulsos_en_la_tira.py | diff - pulsos_en_la_tira.log
~~~
