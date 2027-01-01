# Prefijos impares para cuatro caídas y una cantidad par de unitarios

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ de rango tres sin lazos con pesos uno y dos en su
simplificación. Sean $u$ la cantidad de puntos de peso uno,
$n$ el peso total, $\rho=n-3$ y $\mathbf h$ el vector del
complejo de independencia de $N^*$. Suponemos
$$
          \mathbf h_{\rho-5}\le\mathbf h_{\rho-4}>
          \mathbf h_{\rho-3}.
$$

**Teorema PIMC1, candidato asistido por cómputo.**
Si $u$ es par, entonces $\mathbf h$ es una O-sucesión pura.

Basta $u=4,6$ por [Tres colas](TRES_COLAS.md) y
[Coeficientes](COEFICIENTES_DE_CORTES.md), CFCT1.
Usamos la notación de CFCT y [Cortes](CORTES_DE_MASA_SEIS.md),
CMSX. Como en CFCT podemos suponer que las rectas de masa mayor
que seis son al menos dos y no tienen un punto común a todas.
Así $s\ge8$ por CFCT, §1.

Recordemos $W=n-6$ par y los cortes $c_F=(w_F-6)_+$ de las
rectas $F$ de masa $w_F$, con máximo $r=W-s$.
Hay $p$ cortes positivos, $k$ impares y
$\delta=W-\sum c_F=2\lambda+\Delta\ge0$, con $\Delta=0,1$.
El tablero de CMSX, §2, tiene columnas de alturas $W-x-P_x$
para $0\le x<W$. Conservamos el multiconjunto de entradas de $P$.
En los cambios de orden permitimos que $P_0$ sea cualquier
entrada no negativa. Siguen siendo necesarios $P_{W-1}\le1$
y descensos de a lo sumo uno. La fórmula del área $A$ y el
criterio del histograma (4) de CMSX siguen siendo los mismos,
pues solo usan el multiconjunto. La altura inicial ahora puede
ser mayor que $s$.

Consideramos parejas sucesivas de columnas, de alturas
$a_i\ge b_i$ con $\delta_i=a_i-b_i\in\{0,1\}$. Usamos
$$
 h=\sum\delta_i,\quad N_o=2\#\{i:b_i\ \text{impar}\},\quad
 J=S+2M,\quad B=J+2\beta,\quad D=h+N_o-B .
$$
Con el orden de CFCT para $W$ par se tiene $h=\lfloor k/2\rfloor$.
Por CMSX, (3), $S-h=\Lambda-u/2\ge0$.
El área da $J\equiv h+N_o\bmod4$ y $S-h$ es par.

Si $D\le0$ se aplica el §5 de CFCT desde $W=25$, pues solo
se necesitaron $J,S\ge h$. Para $W\le24$ repetimos el barrido
de CFCT con $J_*=h$ y estas dos modificaciones.

* Por CMSX, (1), (3), basta recorrer
  $\alpha\ge\max(\lambda+1,p-1-\lambda-\Delta)$.
* Para cada $\alpha$ se permite permutar los bloques completos
  de CFCT hasta obtener su criterio de capacidad. Hay un bloque
  por corte positivo par, por pareja de cortes impares, por el
  camino hasta cero cuando existe y por cada paquete $0,-1$.
  Todos tienen longitud par y acaban en una entrada a lo sumo
  uno. Los paquetes comienzan en cero, de modo que cualquier
  orden es válido. Se conservan $h,N_o$ ya que solo se
  trasladan bloques por distancias pares.

El control verifica 187 837 valores de $\alpha$ en este caso.
En adelante usamos $D>0$.

## 2. La recta de mayor corte impar

Hay cortes impares, pues si no $N_o=0$.
Escribámoslos como $v_1,w_1,\dots,v_h,w_h$ seguidos de
$v_*$ si $\Delta=1$, todos en orden no creciente.
Pondremos $v=v_1$ cuando haya al menos dos y $v=v_*$ en
caso de uno solo. Como en CFCT
$$
 N_o=\sum_i(v_i-w_i)+\Delta(v_*+1)\le v-1+2\Delta ,
$$
omitiendo siempre los términos de $v_*$ si $\Delta=0$.
Definamos
$$
 D_0=D+v-1+2\Delta-N_o,\qquad K=W-v .
$$
Probaremos
$$
 D\le D_0\le2k-8,\qquad
 K\ge2D_0+9,\qquad K\ge2D_0+13\text{ si }k\le9.                    \tag{1}
$$

En efecto, tomemos una recta de corte $v$ con $t$ unitarios
y $d$ dobles. Quedan $z=u-t$ unitarios y $y$ dobles exteriores.
Tanto $t$ como $z$ son impares. Sea $l=d-M-N_5$, donde
$M=N_3$ y $N_j$ cuenta las rectas de masa $j$. Por (3) de CMSX
$$
       2l=D_0+7-t+S-h .
$$
Si $z=1$, la recta elegida aporta $\lfloor t/2\rfloor$ a
$\Lambda$ y las $t$ rectas entre unitarios de dentro y fuera
aportan una unidad cada una. Así $S-h\ge t-1$.
En los casos no colineales usamos también $S-h\ge u-3$ de
CMSX, §4, que por paridad da al menos $u-2$.
Con unitarios colineales necesariamente $t=1$.
En particular $l\ge D_0/2+3$ en todos los casos.

Cada doble de la recta elegida ve los $z$ unitarios exteriores
en sus otras rectas. Al menos una tiene masa impar. En total
hay a lo sumo $k-1+M+N_5$ de esas rectas de masa impar y
no se repiten entre dobles. Así $l\le k-1$, lo que prueba
la primera desigualdad de (1).

Fijado un unitario exterior, sus $d$ rectas con los dobles de
dentro son distintas. A lo sumo $z-1$ contienen otro
unitario y las que quedan, salvo a lo sumo $M+N_5$, tienen
que contener dos o más dobles exteriores. Con unitarios
colineales se omite la resta de $z-1$, pues la recta de
unitarios ya contiene el de dentro.
Así $K=z+2y\ge z+4(l-z+1)$, con mejora a $z+4l$ si
hay colinealidad. Para $z=1$ esto da $K\ge2D_0+13$.

Si $z\ge3$, podemos contar las $dz$ incidencias entre dobles
de dentro y unitarios de fuera. Al sustituir la cantidad de
unitarios de cada recta por su paridad, la pérdida es a lo sumo
dos veces su cantidad de parejas de unitarios. Por tanto
$$
                k-1\ge zl-z(z-1),
$$
con mejora a $zl$ si los unitarios son colineales.
Así $k\ge10$ para $z\ge3$. En efecto en el caso colineal
$l\ge4$, y en el no colineal $2l\ge D_0+z+5$ por
$S-h\ge u-2$. Con $z=3,5$ estas cotas dan también
$K\ge2D_0+9$, completando (1).

## 3. Reunir las alturas impares

Ahora $k\ge5$. Ordenamos las entradas de $P$ de esta forma.
Los caminos bajan de uno en uno, admitiendo el camino vacío.

1. Si $\Delta=1$ ponemos el camino de $v_*$ a cero.
2. Para $i=h,h-1,\ldots,1$ ponemos el camino de $v_i$
   a $w_i+1$.
3. Para $i=1,\ldots,h$ ponemos dos entradas $w_i$ y dos
   copias del camino de $w_i-1$ a uno.
4. Ponemos los caminos de los cortes positivos pares a uno
   y los paquetes $0,-1$ de CMSX.

En el segundo paso, después de cada prefijo, la entrada
siguiente es al menos el $w_i$ que se acaba de dejar para
después. Esto vale incluso si se pasa al tercer paso.
Así se respetan los descensos permitidos.
Los dos primeros pasos dan exactamente las primeras $N_o$
columnas y todas sus parejas tienen altura común impar.
En el resto las alturas comunes son pares, con desniveles
solo en las dos entradas $w_i$ de cada grupo del paso 3.
Así $h$ y $N_o$ siguen iguales.

La menor altura común impar es al menos
$$
   W-N_o-w_1\ \ge\
   \max\{w_1+2h-2,\ K-w_1-1\}.
$$
Para la primera cota si el último prefijo es vacío se usa
que su $w_i$ no supera $w_1$, y si solo hay camino hasta
cero la altura es $W-N_o+1$.
Para la segunda se cuenta $W-N_o\ge2\sum_i w_i$ y se usa
$N_o\le v+1$.
Resulta una altura mínima de nueve. Si $k\ge10$ basta el
primer término del máximo. Si $k\le9$ se tiene $K\ge17$,
y para $w_1\le7$ sirve el segundo término.
Las dos primeras parejas del paso 3 tienen alturas comunes
al menos ocho y seis, pues la primera vale $W-N_o-w_1-1$
y la segunda es igual salvo si $w_1=1$, cuando baja dos.

Si $D\ge4$ estas tres cotas mínimas mejoran a once, diez
y diez. Para $k\le9$ usamos $K\ge21$. Para $k\ge10$,
si $w_1\ge3$ usamos el primer término y si $w_1=1$ el
segundo con $K\ge17$, suficiente aun con la baja de dos.

## 4. Piezas y rectángulos de altura tres

Seguimos [Parejas de altura impar](PAREJAS_IMPARES.md),
PIQ, §§4–5. Sea $Y=D-2\beta$, múltiplo de cuatro.
Tomemos $g=\max(0,\lceil Y/8\rceil)$.
Usamos $g$ piezas de ancho ocho. Salvo en el caso indicado
serán las ordinarias de altura nueve de PIQ.
Cuando $Y>0$, $Y\equiv4\bmod8$ y $B-h\le4$ reemplazamos
una de ellas por la pieza mixta de la tabla siguiente.
Tiene cuatro columnas de alto once seguidas de cuatro de alto
diez. Las marcas se leen por filas de abajo arriba, desde cero.

| Fila | I | II |
|---|---|---|
| 0 | — | — |
| 1 | 37 | 147 |
| 2 | 4 | 25 |
| 3 | 57 | 37 |
| 4 | 3 | 15 |
| 5 | 7 | 37 |
| 6 | 3 | 15 |
| 7 | 7 | 37 |
| 8 | 3 | 14 |
| 9 | 57 | 57 |
| 10 | 13 | 13 |

La primera opción da $7([2][4]+[2]^2)$ y la segunda
$21[2]^2$. La primera columna está sin marcas.
En el borde superior y en las celdas expuestas a la derecha
las edades son a lo sumo uno, por lo que añadir vecinas no
acorta las distancias. En ambas piezas, ordinarias y mixtas,
la celda inferior izquierda tiene edad al menos dos.

Sea $\mu=1$ si usamos pieza mixta y cero si no.
La superficie ocupada es $U=72g+12\mu$.
Las $g-\mu$ ordinarias van al pie desde la primera columna.
La mixta, si existe, va al pie en las últimas cuatro columnas
de altura común impar y las cuatro siguientes.
Estas piezas caben por el §3, pues si $\mu=1$ entonces
$D\ge4$, y las columnas de altura común impar no usadas
por ellas son en cantidad
$$
      N'=N_o-8g+4\mu\ge2\beta .
$$
En efecto $N_o-Y=J-h+4\beta$. Si $g=0$ basta $D>0$.
Si $g>0$ la cantidad que se resta de $N_o$ es $Y$, salvo
cuando se resta $Y+4$ y entonces $B-h>4$.
Esto da incluso $N'>2\beta$ cuando $\beta>0$.

Si $g>0$, los §§6–7 darán
$$
                   12\alpha+4\gamma\ge72g+92 .                     \tag{2}
$$
Ponemos la opción I de cada pieza si quedan suficientes
copias de $\alpha$ y en caso contrario la II de $\gamma$.
La opción I consume seis o siete copias según la pieza y la
II consume dieciocho o veintiuna. Como $U\le72g+12$,
si no alcanza para I, las a lo sumo seis copias restantes
de $\alpha$ representan a lo sumo 72 unidades de área.
Por (2) alcanza incluso con dos cuadrados más.
Sean $\alpha',\gamma'$ las cantidades restantes.
Si $\alpha'=0$ tenemos $\gamma'\ge2$.

En las primeras $\beta$ parejas de altura común impar libres
de piezas ponemos arriba los rectángulos de altura tres y
ancho dos, uno por pareja. Por la desigualdad estricta recién
probada, a su derecha inmediata hay otra pareja de altura
común impar. No tienen por tanto a su derecha inmediata
ningún desnivel. Los desniveles se llenan con sueltas.
Denotemos por $e_i$ el alto ocupado al pie de cada pareja,
cero, nueve, diez u once, y por $r_i$ el indicador de haber
puesto en ella un rectángulo de altura tres.
Restan alturas $n_i=b_i-e_i-3r_i$ con bases $e_i$.

## 5. Posiciones de altura cuatro

De derecha a izquierda contamos posiciones disponibles
para las copias de $[2][4]$. En la pareja $i$ se consideran
las bases
$$
                 y=e_i,e_i+4,\ldots,\quad y+4\le e_i+n_i .
$$
Están disponibles en cualquiera de los casos que siguen.

1. No hay pareja a la derecha o $y\ge a_{i+1}$.
2. Se cumple $e_i=e_{i+1}$ y $y+2\le e_{i+1}+n_{i+1}$.
3. Los $e$ son distintos, $y=0$ y $e_{i+1}\ge2$.
4. Los $e$ son distintos, $y\ge e_{i+1}$, y en la pareja
   siguiente hay posición disponible con base $y-j$ para
   algún $j=0,1,2$.

Sea $T$ el total. Los §§6–7 probarán $T\ge\alpha'$.
Elegimos $\alpha'$ posiciones desde la derecha, por parejas
y de abajo arriba dentro de cada una, con una salvedad.
Si hay piezas ordinarias, la fila dos a la derecha de la
última de ellas debe quedar sin marca en la columna vecina.
Se cumple si sigue la pieza mixta. Si no, la pareja siguiente
sin pieza tiene disponible la base cero, que usamos primero
si $\alpha'>0$. En efecto, tiene al menos cuatro filas libres
y la que sigue al menos dos o bien el pie de la pieza mixta,
por las cotas del §3. Así se usa el caso 2 o 3.
Si $\alpha'=0$ ponemos en cambio dos cuadrados de lado dos
al pie. Se cumple el contacto de PIQ entre piezas consecutivas.

Cada posición elegida lleva el rectángulo de altura cuatro.
Como en PIQ, basta que las vecinas a la derecha de sus dos
primeras filas, si existen, tengan edades al menos dos
y uno, respectivamente. Para el caso 2 ponemos un cuadrado
de lado dos en esa base a la derecha si no hay otro rectángulo
de altura cuatro allí. No hay interferencia porque se usa
la misma progresión de bases. En el caso 3 protege el pie
de la pieza contigua. En el caso 4 la posición que permite
la elección a su izquierda ya está elegida, por el orden.
Su primera columna tiene edades $4,3,2,1$ desde la base.
Esto verifica los contactos y pide a lo sumo $\alpha'$
cuadrados de protección si $\alpha'>0$.

La capacidad de cuadrados, contando los ya puestos, es
$$
           \frac{A-U-h-N'}4-2\alpha'-\beta .
$$
En efecto cada rectángulo de altura tres consume una sola
plaza por estar en altura impar, y todos los restantes huecos
bajo o entre los rectángulos de altura cuatro tienen altura
par. La capacidad alcanza para $\gamma'+\alpha'$ porque
$N'\le J-h+4\beta$, como se ve al restar las áreas.
Terminamos con cuadrados y dominós como en PIQ, §5.
Conservamos enteros $M+\beta$ dominós, incluidos los que
deban proteger las bases de los rectángulos de altura tres,
y partimos los $(S-h)/2$ restantes en sueltas marcadas.
Se obtiene el histograma de CMSX.

## 6. Cotas para la capacidad

Escribamos $P_0'=3W+8(k+13)$.
Tenemos
$$
           8T\ge A-U-h-6\beta-P_0'.                               \tag{3}
$$
Antes de imponer la disponibilidad se pierde a lo sumo
$3W$ al redondear cada $n_i$ hacia abajo a múltiplo de cuatro.
Contemos las posiciones que se descartan.

### Cuando coinciden los dos valores de $e$

Falla una base solo si
$$
                 b_{i+1}-3r_{i+1}-1\le y<a_{i+1}.
$$
Si $r_{i+1}=1$ entonces $\delta_{i+1}=0$.
Por tanto hay a lo sumo una base por pareja que falle.
Si $b_{i+1}-e_{i+1}$ es par y $r_{i+1}=\delta_{i+1}=0$,
no falla ninguna, por paridad de las bases.
En el tramo de altura común par quedan así a lo sumo $h$
pérdidas. En el de altura común impar tampoco se pierde
si $b_i=b_{i+1}$, pues con pies iguales se tiene entonces
$r_i\ge r_{i+1}$ por el orden usado para las alturas tres.
Los cambios de altura dentro de ese tramo son a lo sumo
$h+1$, por el número de caminos. Contamos en total a lo
sumo $2h+1\le k+1$ pérdidas con pies iguales.

### Cuando cambian los valores de $e$

En cada cambio sea $j=(e_i-e_{i+1})\bmod4$, de valor uno
o dos en todos los cambios posibles. Para $y\ge e_{i+1}$
usamos la base $y-j$ a la derecha. Si $y<a_{i+1}$ y
$y-j+4>b_{i+1}-3r_{i+1}$, esa base no cabe.
Si cabe pero fue descartada, se cobra a lo sumo una pérdida
por cada descarte en la pareja siguiente, pues la
correspondencia es inyectiva.

* Al pasar de cero o nueve a once, se pierden a lo sumo
  dos bases por debajo de once, ya que cero está permitida,
  y a lo sumo una arriba por no caber. La pareja siguiente
  tiene otra con el mismo pie y altura común impar, sin
  rectángulo de altura tres. No pierde posiciones por
  disponibilidad, según el cálculo anterior. Total a lo sumo
  tres.
* En los cambios de once a diez y de diez a cero, no se
  pierde ninguna por abajo. Arriba se pierde a lo sumo una
  por no caber, pues $r_{i+1}=0$. La pareja siguiente tiene
  a su derecha otra del mismo pie o es la última, de modo
  que se agrega a lo sumo una pérdida. Total dos por cambio.
* Al pasar de nueve a cero, no se pierde por abajo. Arriba
  se pierden a lo sumo dos por no caber y se agregan a lo
  sumo tres por descartes de la siguiente pareja, donde
  el único cambio posible sería a once. Total cinco.

Cada uno de estos cambios aparece a lo sumo una vez, con la
primera alternativa de la lista contada también una sola vez.
Son a lo sumo doce pérdidas, lo que prueba (3).

### Una cota suficiente

Sea $V=\max(W,9D+48)$. Para asegurar (2) y $T\ge\alpha'$
basta
$$
        A\ge h+V+\min\{3P_0',P_0'+s(s-1)\}.                        \tag{4}
$$
Si $g>0$ tenemos $72g\le9D-18\beta+36$ y
$J=h+N_o-D-2\beta$. Así (4) da (2), pues
$P_0'\ge W+128$ para $k\ge5$.
Para $T$ usamos las dos cotas
$$
 12\alpha'\le A-U-h-N_o+D-6\beta,\qquad
 8\alpha'\le s(s-1)-4\beta ,
$$
la segunda por CMSX, (6). Al aplicar (3) en el primer caso
se necesita añadir a $h+3P_0'$ la cantidad
$U+6\beta-2N_o+2D$, y en el segundo a $h+P_0'+s(s-1)$
la cantidad $U+2\beta$. Ambas son a lo sumo $V$, pues
$N_o\ge D+2\beta$ y para $g>0$ se tiene
$U\le9D-18\beta+48$.

Usamos $s\ge k-1$, así como
$$
 \begin{aligned}
 A&\ge\max\left(Ws/2,\ s(W-s)+(k-2)(2s-k+1)/2\right),\\
 D&\le\min\left(2k-8,\ (W-1-f)/3,\ W-s-1,\
                    \max((s-f)/2,s-k)\right),\\
 f&=\begin{cases}13& k\le9,\\9& k\ge10.\end{cases}
 \end{aligned}                                                     \tag{5}
$$
La primera cota de área es de CMSX, §5. Para la segunda,
fuera de un corte máximo hay al menos $k-1$ positivos de
suma a lo sumo $s$. La suma de cuadrados es a lo sumo
$(s-k+2)^2+k-2$ para esos cortes, concentrando toda la
suma salvo $k-2$ unidades en una parte. Se usa CMSX, (2).
Para $D$ usamos (1), $v\ge D+1$ y $r\ge v$. Si $r=v$
tenemos $K=s$. Si $r>v$ entonces $s\ge v+k-1\ge D+k$.

Para $78\le W<400$ par, $8\le s<W$, $5\le k\le s+1$,
el control verifica (4) directamente con los extremos de
(5), omitiendo las cotas superiores de $D$ menores que dos.
Para $W\ge400$ y $s\ge76$, tenemos $A\ge38W$,
$P_0'\le11W+104$ y $V\le3W+48$, lo que basta por
$h\le W/2$. Para $8\le s\le75$ y $W\ge400$ tenemos
$P_0'\le3W+712$, $V\le W+323$ y $h\le38$.
Basta $s(W-s)\ge 4W+1073+s(s-1)$, cierto en los
extremos y por concavidad.

## 7. Anchos hasta 76

En este caso de $D>0$ solo hace falta recorrer los cortes
impares. Para cada $W\le76$ par tomamos todas las particiones
en $k\ge5$ partes impares de suma a lo sumo $W$.
Se conocen $N_o,h,v,\Delta,K$ y el tramo de los tres
primeros pasos del §3. Queda una cola de ancho $R$ igual a
$W$ menos la suma de esas partes y menos $\Delta$.
Recorremos todos los enteros pares $2\le D\le N_o-2\Delta$
que satisfacen (1), con $D_0=D+v-1+2\Delta-N_o$.
Tomamos todas las posibilidades
$$
 \beta\ge\Delta,\qquad 2\beta\le N_o-D,\qquad
 D\equiv2\beta\bmod4 .
$$
Se calculan $J=h+N_o-D-2\beta$ y las prescripciones de
los §§4–5.

Sean $A_1,T_1$ el área y la cantidad de posiciones del
tramo conocido, sin la cola.
Al calcular $T_1$ omitimos la vecina a la derecha de la
última pareja del tramo. Esto es válido incluso al agregar
la cola. En efecto en esa unión, así como en toda la cola,
$e_i=0$ y la pareja de la derecha tiene $a_{i+1}=b_{i+1}$
par y $r_{i+1}=0$. Las reglas 1 y 2 del §5 permiten todas
las bases de la pareja izquierda.

El control verifica
$$
       A_1-J-8\beta\ge72g+92\quad(g>0),\qquad
       T_1\ge\left\lfloor\frac{A_1+2R-J-8\beta-U}{12}\right\rfloor.
$$
La primera da (2). Para la segunda, sea $A_2$ el área de
la cola. Sus alturas son pares, de modo que al redondear
hacia abajo a múltiplos de cuatro se pierden a lo sumo
$2R$ celdas. Por tanto la cola agrega al menos
$\max(0,\lceil(A_2-2R)/8\rceil)$ posiciones, suficientes
para compensar el aumento de la cota entera al sustituir
$2R$ por $A_2$ en el numerador. Resulta
$T\ge\lfloor(A-J-8\beta-U)/12\rfloor\ge\alpha'$.
El §5 y el criterio de CMSX terminan la prueba. $\square$

## 8. Reproducción

El [control](control_prefijos_impares.cpp) ensaya 187 937
órdenes de bloques en el §1. Usa permutaciones en orden
lexicográfico descendente de las listas de entradas de cada
bloque y se detiene al alcanzar las capacidades de CFCT.
Comprueba las 168 celdas de las dos marcaciones mixtas.
El [registro](prefijos_impares.log) incluye 5 043 003
comparaciones de (4) con (5). Para el §7 hubo 2 289 649
listas de impares con ancho y 20 673 309 ensayos con $D$
y $\beta$. Se reproduce con aserciones activas.

~~~sh
c++ -O3 -std=c++17 control_prefijos_impares.cpp -o control_prefijos_impares
./control_prefijos_impares | diff - prefijos_impares.log
~~~
