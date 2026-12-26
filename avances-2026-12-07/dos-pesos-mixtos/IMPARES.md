# Cierre de dos más dos con ambos tamaños impares

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Sean Q y T los dos grupos de pesos enteros positivos w y a de un matroide simple de rango tres, con $w\ge a$. Si cada recta que encuentra ambos grupos contiene a lo sumo dos puntos de cada uno, entonces vale Stanley. Las rectas de un solo grupo pueden tener cualquier longitud.

Queda por probar el caso que excede la capacidad de los [cuadrados disjuntos](CUATRO.md). Usamos su notación. Las cantidades son
$$n=2p+1,\qquad m=2t+1,\qquad C=pt+r,\qquad r\ge1.$$
De las desigualdades $H+2C\le mp$ y $V+2C\le nt$ se sigue
$$H+2r\le p,\qquad V+2r\le t.$$
Vamos a permitir esquinas de grado bajo en el borde de la región central. Cada una tendrá un sucesor en la pieza de T.

## 1. Una unidad persistente en la pila de T

Las C rectas de cuatro dan C pares distintos de T que son rectas de tamaño dos en la restricción a T. Cada punto de T pertenece a lo sumo a p de esos pares, porque las correspondientes parejas de Q son disjuntas. En el grafo de estos pares, la suma de los déficits respecto de p es $mp-2C=p-2r$. En particular, el grado mínimo es al menos $2r$. La restricción a T tiene rango tres.

Elegí una recta máxima de T, de tamaño K, y sea $k=m-K$. Afirmamos $k\ge2r+1$. Para $K=2$ es inmediato. Si $K>2$, los puntos de la recta sólo tienen vecinos fuera de ella en el grafo, de modo que $k\ge2r$. Si hubiera igualdad, cada uno de los K puntos consumiría el déficit entero $p-2r$. Esto fuerza $p=2r$ y todos son vecinos de los k exteriores. Cada exterior tiene entonces grado al menos $K=2t+1-2r>p$, contradicción.

Usamos [D′, secciones 1 a 4](../../continuacion-2026-11-27/informe.md) en T con pesos unitarios y una recta máxima final. Escribimos B para la cantidad de rectas secundarias, J para el máximo de sus longitudes menos dos y $q=J+1$. Si $J=0$, todos los pisos tienen sólo unidades. Supongamos $J\ge1$. Como dos rectas se cortan a lo sumo en un punto,
$$q+1\le K,\quad K+q\le m,\quad q\le t,\quad k\le2t-q.$$
Además $B\ge q^2+1$ por el Lema 1 de D′. La recta máxima y una secundaria tienen al menos tres puntos. Por tanto las C rectas de dos están entre las secundarias y $B\ge pt+r+1$.

**Desperdicio al terminar.** Sea F la longitud total retirada en D′ menos los pagos, contando dos veces el primer nivel. Entonces
$$F\le\lfloor k/2\rfloor+\binom{J+1}{2}.\tag{1}$$
Detallamos el paso del Lema 2 de D′ al final efectivo. En la contabilidad de ese lema los incrementos $u_0-u_1$ suman a lo sumo $\lfloor k/2\rfloor$. Cada otra unidad se carga a una reserva anterior, asociada a una fila estrictamente mayor retirada en esa operación. Para una misma reserva los cargos usan filas distintas. Hay a lo sumo $J+1$ reservas en toda la corrida, incluyendo las dos del primer nivel si sale con resto positivo.

Numerá las reservas desde uno. Para la reserva de índice l considerá la primera ronda posterior en cuyo inicio quedan a lo sumo j filas libres estrictamente mayores que ella, siendo j la cantidad de niveles activos de esa ronda. Antes de esa ronda sólo pueden cargarla las salidas posteriores, también las de su ronda de origen. En efecto, un cargo regular necesita que la oferta de índice j esté por debajo de la reserva. Si había z reservas ya tomadas al comenzar esa ronda, hubo a lo sumo $z-l$ cargos previos. Después hay como máximo j, pues sólo quedan esas filas mayores. Como el primer nivel sigue activo al comenzar la ronda, $z+j\le J$. Si tal ronda nunca existe, sólo hay cargos de reservas posteriores, a lo sumo $J+1-l$. En todos los casos sumamos a lo sumo $\sum_{l=1}^{J+1}(J+1-l)$. Esto prueba (1).

Por la identidad de área, al terminar quedan sin usar filas de longitud total $B-F$. Mostramos
$$B-F>\binom{2r+1}{2}=2r^2+r.\tag{2}$$
De (1) resulta $F\le t-q+q^2/2$. Si $t=2r$, usamos $q\le t$ y $p\ge t$, de donde $F\le t^2/2$ y $B\ge t^2+r+1$. Si $t\ge2r+1$,
$$
B-F\ge 1+\max(pt+r,q^2)-t+q-q^2/2
\ge 1+(pt+r)/2-t+\sqrt{pt+r}.
$$
La última expresión se obtiene minimizando en $q\ge1$ a ambos lados de $\sqrt{pt+r}$. Es al menos $1+(r-1)t+r/2+\sqrt{2rt+r}$. Para $t\ge2r+1$ y $r\ge1$ esto supera $2r^2+r$, pues la raíz supera $2r$. Queda (2).

Las filas de largo a lo sumo $2r$ suman exactamente $\binom{2r+1}2$ porque $k>2r$. Queda libre alguna fila de largo al menos $2r+1$. Por la asignación de etiquetas de D′, en los primeros $2r+1$ pisos los ladrillos ocupan en total al menos una unidad menos que la masa del piso. Poné una unidad en el extremo que limita la altura en y. Se puede mantener allí en esos pisos. En una transición con pérdidas la unidad queda intacta y, sin pérdidas, se elimina otra porque todavía debe quedar una.

Poné los pisos en z, con el piso s en $z=s-1$. Al tener una unidad extrema, la escalera del piso contiene el punto de coordenadas $(x,y)=(0,m-s-2)$. Así el ideal unitario construido en T contiene
$$(0,m-3-i,i),\qquad 1\le i\le 2r.\tag{3}$$

## 2. Cambios en la cuadrícula

Usamos la [altura inicial de dos pesos](RESULTADO.md) con índices desde cero. En la primera columna $j=0$ ponemos V flechas verticales en filas alternadas empezando por cero. Caben por $V\le t$. Agrupamos las columnas $1,\ldots,2p$ en p pares consecutivos. En la fila cero ponemos $H+2r$ flechas horizontales en pares distintos. En las filas $1,\ldots,2t$ de cada par ponemos t cuadrados completos. En términos de rebajas, las filas impares de cada par tienen $(w+a,a)$ y las pares positivas $(w,0)$.

Sólo en el último par, en las filas $2,4,\ldots,2r$, sustituimos
$$(w,0)\quad\longrightarrow\quad(w+a,a).$$
En total las rebajas $w+a$, w y a aparecen $pt+r$, $pt-r+H+2r$ y $pt+r+V$ veces. Son exactamente $C,C+H,C+V$. Esto conserva la serie calculada para H ternas horizontales, V verticales y C cuadrados. En efecto, una rebaja de tamaño l pierde siempre la serie $u^{nw+ma-w-a-l}[w]_u[a]_u[l]_u$ cualquiera sea su ubicación.

En el borde inferior siguen las parejas $(w,0)$, porque $2r\le t<2t$. En la última columna sólo aparecen ceros y a. Se mantienen las inclusiones de las dos piezas exteriores. Cada rebaja $w+a$ tiene a su derecha una a y cada w un cero, con igual altura final en la vecina. La única rebaja mayor que w está cubierta así en x. En z, una izquierda de pareja pasa de w a $w+a$, de $w+a$ a w, o conserva la rebaja. El descenso inicial de a cubre los tres casos. En la derecha y en la columna cero toda rebaja es a lo sumo a. Esto prueba cierre y no negatividad.

## 3. Las esquinas del borde

Una rebaja a seguida de cero en z tiene vecina de igual altura. Las únicas excepciones están en la última columna, en las filas $i=1,\ldots,2r$, donde hay dos rebajas a consecutivas. Si queda altura positiva, el único posible maximal de la celda tiene coordenadas
$$(nw-1,(m-2-i)a-1,(i+1)a-1).$$
Al aumentar x en uno entramos en el traslado del ideal dilatado de T, exactamente en el bloque de (3). Por tanto tampoco es maximal. Las celdas intactas y las piezas exteriores tienen el grado requerido como en la prueba de ternas. Se conservan las caras de la cuadrícula inicial porque las alturas sólo bajaron. Esto completa el caso impar. $\square$

## 4. Control

La [revisión independiente](REVISION_IMPARES.md) comprueba la carga de cada reserva y da otro argumento para la cantidad de pisos. El [control cíclico](control_impares.py) construye ejemplos con 5, 9 y 13 puntos de cada peso. Tienen 5, 18 y 39 cuadrados, respectivamente. Los excesos r son 1, 2 y 3. Hay 0, 3 y 9 ternas internas en T. Se prueban los pesos (2,1), (3,2) y (5,1). Se verifican las esquinas de la unidad persistente, el ideal unitario de T y los nueve ideales finales completos. Los **145.344 monomios finales** pasan el cálculo por incidencias, la prueba de divisores y la de sucesores inmediatos.

Desde la raíz, con un proceso y tope interno de 35 segundos, se reproduce con

```sh
python3 ~/skills-compartidos/compartido/cola.py --gb 1 --nombre stanley-impares -- python3 -B avances-2026-12-07/dos-pesos-mixtos/control_impares.py
```
