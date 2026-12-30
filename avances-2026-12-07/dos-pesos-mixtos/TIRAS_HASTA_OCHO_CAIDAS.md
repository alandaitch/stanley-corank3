# Tiras para el caso de hasta ocho caídas

30 de diciembre de 2026. Prueba candidata asistida por cómputo.
No hay prueba general. Ningún humano revisó este texto.

## 1. Resultados

Quitamos los colazos de un matroide de corrango tres y tomamos
el dual $N$ de rango tres sin lazos. La simplificación de $N$
tiene $m$ puntos con pesos dados por sus multiplicidades.
Escribimos $n$ para su masa total y $r=n-3$. Nos interesa el
vector $h$ del complejo de independencia de $N^*$.
Se cuentan también las rectas de dos puntos.

Tomemos una recta $A$ con $e\ge6$ puntos exteriores de pesos
$b_i$ con suma $K$, mínimo $u$ y máximo $b$. Sus centros son
los puntos de $A$.

**Teorema candidato TOCX1.** Para $b\le6$ basta que haya
suficientes centros de peso cuatro para que $h$ sea una
O-sucesión pura. El umbral depende solo de $K$. No se limitan los
pesos de los demás centros ni la cantidad de caídas.

**Teorema candidato TOCX2.** Con a lo sumo ocho caídas estrictas
de $h$ basta que $m$ sea suficientemente grande para que $h$
sea una O-sucesión pura. Todos los pesos son arbitrarios.
No se exige un mínimo de exteriores a cada recta.
No se da un umbral explícito.

El §2 da un criterio a mano con un parámetro de separación
arbitrario. El §3 verifica la parte finita para TOCX1.

## 2. Separación en una tira

Supongamos $c<b$ y pongamos
$$
             a=\min(c,u),\qquad B=b+c-2\ge2a-1.
$$
En un tablero de celdas marcadas la edad es la menor distancia
hasta una marca por pasos arriba o a la derecha.
El histograma $q$ cuenta las celdas por edad.
Una capa ordinaria tiene ancho $K$, con una parte por cada
$b_i$ en un orden fijado, y altura $c$. Se marca cada esquina
superior derecha. Su histograma es $[c]\sum_i[b_i]$ con
$[d]=1+\cdots+z^{d-1}$.

**Lema candidato TOCX3.** Supongamos que en el interior de una
pila suficientemente alta de capas ordinarias se puede hacer
cualquier cambio fijo del retículo
$$
 \left\{v\in\mathbb Z^{B+1}:\ \sum_jv_j=0,\quad
                  v_j=(j+1)v_0\quad(0\le j<a)\right\},             \tag{1}
$$
sin edades mayores que $B$, dejando tantas capas intactas como
se quiera arriba y abajo. Entonces bastan suficientes centros
de peso $c$ para la conclusión de TOCX1, con umbral según
$K$ y $c$.

Seguimos [Tiras hasta seis caídas](TIRAS_HASTA_SEIS_CAIDAS.md),
TSCX, §§3–5. Hay a lo sumo $\binom e2$ centros no simples,
pues cada uno está en una recta con dos exteriores y cada pareja
exterior determina una única recta. Reservamos $R$ centros simples
de peso $c$ y elegimos un centro simple $p$ adicional.
El tablero tiene una tira de ancho $K$ y alto la suma de los
pesos de los centros distintos de $p$. Encima va la escalera de los
pesos exteriores en el orden de las capas. En la columna de
ancho $b_i$ la altura adicional es la masa de todos los exteriores
posteriores. Basta realizar la suma sobre las rectas que evitan
$p$ de los polinomios
$$
 T(L)=\frac{|L|-1-\sum_{x\in L} z^{a_x}+z^{w_L}}{(1-z)^2},
$$
con $a_x$ los pesos y $w_L$ la masa de $L$, por
[Transversales](TRANSVERSALES_ACOTADAS.md), §2.
El valor en uno de la suma es el área del tablero.

### Un relleno para todo ancho desde $a$

Llamemos triángulo inicial de una marca al conjunto de sus
predecesoras a distancia menor que $a$ en la cuadrícula completa.
En todo rectángulo de ancho al menos $a$ y altura suficientemente
grande según $a$ podemos mantener esos triángulos dentro y
disjuntos y tener edad máxima $2a-1$ o menos.

En efecto el ancho se divide en partes entre $a$ y $2a-1$.
Para ancho $a$ usamos alturas $a,a+1$ con marca en la esquina
superior derecha. Para ancho $a+s$ con $0<s<a$ usamos alturas
$$
                            2a-s,\quad 2a-s+1 .
$$
Marcamos $(a-1,a-1)$ y la esquina superior derecha en coordenadas
desde cero. Las marcas están ordenadas y distan al menos $a$,
así que sus triángulos no se cortan. Fuera del cuadrado inicial
de lado $a$ quedan una franja derecha y una superior, cada una
con suma de lados a lo sumo $2a+1$. Ambas alcanzan la esquina.
Es una variante de [Dos marcas](DOS_MARCAS_POR_BLOQUE.md),
DMB1. En cada ancho las alturas son consecutivas.
Se puede elegir un mismo umbral $N_0\ge a$ para todos ellos.
Al unir las piezas las edades pueden acortarse pero los triángulos
iniciales se conservan. Esto prueba el relleno incluso para $a=1$.

### Las rectas excepcionales

En la parte superior de la tira reservamos una banda
de altura $N_0$ justo bajo la escalera. Cada columna exterior,
incluida esa banda, admite el relleno hasta su cima.
Consideramos ahora las rectas sin centro y las rectas por centros
no simples distintas de $A$. Una de ellas tiene masa exterior $w$
y peso de centro $d$, que vale cero si no lo hay. Pongamos
$l=w+d-2$. Como en TSCX sus cuentas en las edades $j>B$ son
$$
                   \min\{w,(l+1-j)_+\}.                            \tag{2}
$$
Su déficit $(j+1)q_0-q_j$ en $j<a$ vale $(j+1-d)_+$ si $d>0$
y cero en otro caso. Estas cuentas salen de $T(L)$ porque
$a\le b_i\le B+1$ para cada exterior.

Para cada centro no simple de peso $d\ge a$ usamos una sola banda
de altura $d+K+N_0$. En cada grupo de exteriores de ese centro
usamos el ancho $w$ y coordenadas locales desde cero. Dividimos
$w$ en anchos de $a$ a $2a-1$. En cada extremo derecho $x$ de
esa división marcamos $(x,l-x)$ y rellenamos la parte de la
columna por encima hasta el techo de la banda.
La menor ordenada de estas primeras marcas es $d-1\ge a-1$.
Sus triángulos son internos disjuntos, incluidos los de los
rellenos. Las marcas del relleno tienen suma de coordenadas
mayor que $l$, pues se pierden a lo sumo $a-1$ de abscisa y se
ganan al menos $a$ de ordenada. En el grupo siguiente la suma
mínima, trasladada a las mismas coordenadas, aumenta en el ancho
de ese siguiente grupo. Las bandas de arriba empiezan por encima
de $l$. Por tanto una celda $(i,j)$ hasta su primera marca usa
exactamente $l-i-j$ pasos. Para edad $k>B$ toda solución de
$i+j=l-k$ dentro del ancho y con $i,j\ge0$ está bajo su primera
marca, pues $x-i\le2a-2$. Esto da (2).

Si $0\le d<a$ y $l>B$, tomamos a la derecha de una banda
de altura $K+a+N_0$ el ancho
$$
                           V=\max(a,l-B).
$$
Se tiene $K-V\ge a$ porque $K\ge6a$, $l\le K+a-3$ y
$B\ge2a-1$. La menor ordenada $l-V+1$ es al menos $a-1$.
Usamos el mismo procedimiento en ancho $V$ con la suma $l$
y completamos a la izquierda con relleno. Se cuentan todas
las diagonales de (2) porque $l-B\le w$ y $l-B\le V$.
Si $l\le B$ no hace falta esta banda.

Además, para $0<d<a$ realizamos el déficit en una banda
por recta. Ponemos en ancho $a+d$ y alto $a$ las dos marcas
$(a-1,a-1)$ y $(a+d-1,a-1)$, como en DMB2.
Se rellena por encima de ellas con altura $N_0$ y a la derecha
con altura $N_0+a$. Los triángulos iniciales están dentro de
la pieza incluso cuando se superponen. Por tanto al unir piezas
los déficits se suman, sin cambiar las cuentas altas.
La altura de las bandas excepcionales menos la masa de los
centros no simples es no negativa y está acotada según $K,c$.

### Ajuste

En el pie se ponen los centros simples no reservados salvo $p$
en capas de sus respectivas alturas con los mismos anchos
alineados. Cada capa da el histograma exacto para su centro.
En efecto, antes de los cambios, encima siguen muchas capas
ordinarias con los mismos cortes. Las marcas de esas capas no
acortan ninguna edad del pie. Se dejan intactas suficientes filas
en la pila ordinaria para que ningún cambio de arriba altere
la primera capa ordinaria ni las anteriores.

Elegimos $\lambda$ fijo para que $\lambda c$ cubra el exceso
anterior y deje al menos $N_0$ filas para completar por relleno
de ancho $K$. Entre el pie y la parte de arriba quedan $R-\lambda$
capas ordinarias. Todas sus edades son a lo sumo $B$ y los
triángulos iniciales son internos disjuntos. Solo sus últimas
$B$ filas pueden sufrir acortamientos por el contacto superior.

El histograma objetivo menos el de esa marcación pertenece a (1).
En efecto tiene área cero, los déficits correctos y diferencia
cero sobre $B$ por (2) y la cuenta exacta del pie.
La diferencia está acotada en función de $K,c$. Tras descontar
el pie y las capas ordinarias salvo el contacto acotado quedan
$\lambda$ capas y las rectas excepcionales. Sus cuentas objetivo
hasta $B$ son acotadas por el numerador y el número de incidencias.
Las otras cuentas hasta $B$ de las bandas excepcionales están
acotadas por la igualdad de las cuentas altas y la diferencia
acotada de áreas. Esto vale aunque un centro no reservado tenga
peso arbitrariamente grande. Quedan finitos cambios posibles
y basta tomar $R$ grande para todos ellos. Al aplicarlos en el
interior dejamos más de $B$ filas intactas en ambos extremos de
la pila. El contacto superior no altera los cambios. Esto
prueba TOCX3. $\square$

## 3. Las dieciséis configuraciones para peso cuatro

Si el segundo mayor peso exterior es a lo sumo cuatro usamos
[Tapas entre grupos](TAPAS_ENTRE_GRUPOS.md), TEG1.
Para TOCX1 quedan por tanto $b=5,6$ con segundo mayor $g\ge5$.
Tomemos tres índices distintos de pesos $u,b,g$, incluso si
algunos pesos coinciden, y empecemos la lista en ese orden.

Usamos el [certificado](piezas_tiras_hasta_ocho_caidas.txt) y
el [verificador](control_tiras_hasta_ocho_caidas.py).
Es el método del §2 de TSCX con $c=4$, $B=b+2$, $a=\min(4,u)$.
Una línea del certificado contiene $b,u,g$ y las máscaras
hexadecimales de las filas de abajo arriba sobre las primeras
$u+b$ posiciones, con el bit de valor uno a la izquierda.
La altura es múltiplo de cuatro. La fila contigua de arriba
tiene edad tres más la distancia al borde derecho de su
intervalo. La celda contigua a la derecha en la fila $y$ desde
cero tiene edad $g+2-(y\bmod4)$.

Por recurrencia de arriba abajo y de derecha a izquierda se
verifica que las edades no superan $B$, que la fila inferior
recupera las edades ordinarias y que los cambios están en (1).
Así se pueden concatenar los cambios. La parte derecha no ve
las alteraciones y la restauración de la fila inferior protege
todas las de abajo.

Se usan las coordenadas libres $0,a,\ldots,B-1$.
Para cada terna se comprueba en enteros que los determinantes
máximos tienen máximo común divisor uno. Al completar cualquier
lista de dimensión menos uno con otro vector los determinantes
o bien son todos cero o bien toman ambos signos.
Por el argumento de TSCX, §2, se generan el grupo entero y
el cono real completo, luego todo el retículo como monoide.
El certificado cubre todas las ternas
$5\le b\le6$, $1\le u\le b$, $\max(5,u)\le g\le b$.
Se aplica TOCX3 y queda probado TOCX1. $\square$

## 4. Deducción de TOCX2

Repetimos la reducción de TSCX, §1, explicitando los parámetros.
Si hubiera contraejemplos con $m$ arbitrariamente grande,
por [Exteriores y caídas](EXTERIORES_Y_CAIDAS.md), EXCF1, una recta
$A$ de máxima cardinalidad tendría una cantidad acotada de
exteriores. Se puede suponer que su cantidad $e$ es fija y al
menos seis por [Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).
Para $m$ grande se cumple $h_{r-8}\ge h_{r-9}$ porque las caídas
estrictas forman un segmento final por [Diferencias](DIFERENCIAS.md).

Si un punto tiene peso al menos diez, toda recta que lo evita
pesa a lo sumo diez por Transversales, §2. El punto está en $A$
para $m$ grande y cada otro punto pertenece a una recta que
lo evita por rango tres. Así $b\le9$ y cada centro de peso $d$
salvo aquel cumple $d+b\le10$.
Si todos los pesos son a lo sumo nueve entonces
$$
                      \sum_L(w_L-10)_+\le n-10
$$
por la fórmula de diferencias. Al descontar $A$ queda a lo
sumo $K\le9e$. Un exterior de peso máximo determina rectas
distintas con los diferentes centros, así que a lo sumo $K$
centros incumplen $d+b\le10$.

Por subsucesión fijamos la lista exterior y obtenemos un peso
$d\le10-b$ cuya cantidad de centros tiende a infinito.
Con $d=1,2,3$ bastan [Pulsos](PULSOS_EN_LA_TIRA.md), PET1,
[Centros de peso dos](CENTROS_DE_PESO_DOS.md), CPDO1, y
[Centros de peso tres](CENTROS_DE_PESO_TRES.md), CPTRE1,
respectivamente. Para $d\ge b$ sirve TEG1.
Con $4\le d<b$ solo quedan $(4,5),(4,6)$, cubiertos por TOCX1.
Esto demuestra TOCX2. $\square$

## 5. Reproducción

El certificado se obtuvo buscando retornos de filas y eliminando
períodos redundantes. Consta de 109 períodos con 31 532 celdas
en total. No se requiere reproducir la búsqueda. El programa de
control usa determinantes por eliminación con divisiones exactas
y verifica las dieciséis listas. El [registro](tiras_hasta_ocho_caidas.log)
se reproduce con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_tiras_hasta_ocho_caidas.py | diff - tiras_hasta_ocho_caidas.log
~~~
