# Borde de tres por tres en corrango tres

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. El caso límite

Quitamos los colazos de la matroide de corrango tres y tomamos su
dual $N$ de rango tres sin lazos. En la simplificación los $m$
puntos tienen pesos $a_x$, los tamaños de las clases paralelas.
Las rectas incluyen las de dos puntos. Sean $w_L$ la masa de cada
recta, $f_x$ el número de rectas por punto, $e$ el menor número de
puntos fuera de una recta, $n$ la suma de pesos y $r=n-3$.
Usamos el vector $h$ del complejo de independencia de $N^*$.

**Teorema candidato asistido por cómputo.** Si
$$
                 h_{r-5}\le h_{r-4}>h_{r-3},
$$
entonces para $e$ suficientemente grande el vector $h$ es una
O-sucesión pura. Los pesos son arbitrarios. No se da umbral explícito.

Usamos [Cuatro caídas con dobles](CUATRO_CAIDAS_CON_DOBLES.md),
en adelante CD4. Allí, §7, quedó por resolver un límite en el
tablero ordinario. Llamemos $[a]=1+t+\cdots+t^{a-1}$ e
identifiquemos cada vector de cuentas con su polinomio.
El límite de la distribución de edades que nos interesa es
$$
                         [3]^2/9=(1,2,3,2,1)/9 .
$$
Las dos primeras frecuencias después de la de marcas son el doble
y el triple de ésta. Prepararemos tableros que respetan ambos
empates salvo una región de tamaño acotado, incluso si las rectas
de masa siete u ocho son numerosas. Las únicas comprobaciones
nuevas por computadora necesarias para la prueba son 93 piezas
explícitas que suman 67 910 celdas. También trataremos el tablero
de un punto del §2 de [Contacto](CONTACTO_Y_TRES_CAIDAS.md), CT.

## 2. El certificado finito

Trabajamos sobre celdas de coordenadas enteras desde cero. Se avanza
arriba o a la derecha. En una pieza la edad es la distancia mínima
a una marca de la misma pieza. Para un histograma $v$ usamos
$$
           d_1(v)=2v_0-v_1,\qquad d_2(v)=3v_0-v_2 .
$$
Ambos son no negativos porque cada celda de edad $j$ tiene
una marca a distancia $j$ y cada marca tiene a lo sumo $j+1$
predecesoras a esa distancia. Estas cantidades se suman al reunir
piezas que conservan sus edades.

### Formato y comprobación

Los [datos](piezas_borde_de_tres_por_tres.txt) contienen una línea
por pieza. Se indican nombre, ancho, alto y una máscara hexadecimal
por fila, de abajo arriba. El bit de valor $2^x$ señala una marca
en la columna $x$. Las piezas T se recortan como se explica abajo.
Las demás son rectángulos completos.

El [verificador](control_borde_de_tres_por_tres.py) solo requiere
Python 3.10 o posterior con aserciones activas. Lee las máscaras
y calcula las edades desde las columnas y filas mayores.
Una marca da cero. En otra celda se suma uno al mínimo de las
edades sucesoras. Se exige que esa distancia no supere seis.
El [registro](borde_de_tres_por_tres.log) se reproduce con

~~~sh
python3 -B control_borde_de_tres_por_tres.py | diff - borde_de_tres_por_tres.log
~~~

Todas las piezas tienen edades de al menos dos en los bordes
izquierdo e inferior. Las rectangulares tienen además edades a
lo sumo tres en los bordes superior y derecho. Por tanto, al
yuxtaponerlas, ninguna sucesora exterior acorta las edades. En
el caso de las T se exige que arriba y a la derecha de cada escalón
no haya celdas del tablero. En la misma clase de piezas que los
rectángulos certificados está el cuadrado de tres por tres con
una marca en su esquina superior derecha.

### Piezas de contorno y de ajuste

Las piezas R son los 78 rectángulos con lados de 12 a 23,
hasta trasposición. Las piezas T corresponden a la escalera de
$k$ cortes de longitud $c$ sin huecos. Es un cuadrado de lado
$c(k-1)$ recortado para que la fila $y$ tenga longitud
$$
                         c(k-1)-c\lfloor y/c\rfloor .
$$
Se usan los seis pares
$$
               (c,k)=(4,3),(5,5),(7,3),(8,3),(10,3),(11,2).
$$
Todas las R y T tienen déficit cero en ambos índices y máximo
cuatro. Permiten en particular llenar un rectángulo de lados al
menos doce, partiendo ambas dimensiones en enteros de 12 a 23.

Para las piezas siguientes damos las cuatro cuentas que importan.
Las entradas no indicadas en edades superiores a seis son cero.

| Nombre | Lado | $d_1$ | $d_2$ | $v_5$ | $v_6$ |
|---|---:|---:|---:|---:|---:|
| D1 | 13 | 1 | 2 | 0 | 0 |
| D2 | 13 | 0 | 1 | 0 | 0 |
| D4 | 14 | 4 | 7 | 0 | 0 |
| P5 | 13 | 0 | 0 | 1 | 0 |
| P6 | 13 | 0 | 0 | 2 | 1 |

Las últimas cuatro piezas tienen máximo cuatro y los dos déficits
nulos. Damos los cambios en las cuentas de marcas y treses respecto
de llenar el cuadrado de lado $s$ con piezas de tres por tres.

| Nombre | $s$ | $v_0-s^2/9$ | $v_3-2s^2/9$ |
|---|---:|---:|---:|
| M0 | 18 | 1 | 0 |
| M3 | 15 | 0 | 1 |
| A | 144 | 517 | $-1244$ |
| B | 144 | $-242$ | 532 |

Así cuatro A y nueve B juntas dan $(-110,-188)$. Completando con
M0 y M3 se obtienen por separado $(-1,0)$ y $(0,-1)$.
Por tanto se pueden variar en una unidad en ambos sentidos las
cuentas de marcas y de treses utilizando un número acotado de
piezas por unidad.

La búsqueda usó variables booleanas de marcas. Para una pieza
con ambos déficits nulos se impuso una marca a distancia a lo sumo
cuatro y a lo sumo una a distancia a lo sumo dos por celda, con
las condiciones de contorno. Las piezas mayores surgieron al
fijar en el interior dos patrones de [Períodos con triples](PERIODOS_CON_TRIPLES.md).
La pieza A usa el patrón de clases $3x+y=0$ módulo siete
del tipo $A_2$ y B usa el patrón de siete marcas del §3.
Se dejaron seis celdas libres por lado para hallar una unión con
el borde. El certificado solo depende de las máscaras verificadas.

## 3. Familias de escaleras

Consideremos una lista de índices de tamaños enteros positivos
de suma $W$. Los anchos de los índices se leen de izquierda a
derecha y sus alturas desde arriba, en el mismo orden.
El tablero contiene los cruces del ancho de $i$ y la altura de
$j$ para $i<j$. Algunos índices, llamados grupos de huecos, incluyen
también su cruce consigo mismos. Ancho y altura de cada índice son
iguales a su tamaño. Podemos admitir, si no hay grupos de huecos,
una unidad adicional en el ancho de un índice y en la altura del
inmediatamente siguiente. En ese caso incluimos la unidad en $W$.

Suponemos lo siguiente en una sucesión de tableros.

* Se tiene $W\to\infty$. El área $A$ satisface $W=o(A)$.
* Los índices ordinarios, sin cruce propio, tienen tamaños
  arbitrarios. Los de tamaño uno o dos son en total $O(1)$.
  Los grupos de huecos son de tamaño tres salvo $O(1)$ de tamaño dos.
  La posible unidad adicional se usa solo entre dos índices
  ordinarios de tamaño al menos tres.
* Podemos permutar los índices y elegir el lugar de esa unidad.
  Cuando se usa suponemos que todos los índices son ordinarios y
  de tamaño al menos tres.

Dada esta información podemos realizar una marcación como sigue.

### Agrupación

Fijemos primero un entero grande $J$ independiente del término de
la sucesión. En las piezas de tamaño acotado se permite que la
cota dependa de $J$.

Cada índice ordinario de tamaño al menos doce forma una unidad
por sí solo. Para cada tamaño $c$ entre tres y once, tomemos
unidades de $k$ índices ordinarios de igual tamaño con $(c,k)$
como en la tabla T. Para $c=3,6,9$ usemos $k=4,2,2$ respectivamente.
El interior de la unidad consta de los cruces de sus propios
índices. Lo llenamos con T o bien, si $3$ divide a $c$, con
cuadrados de tres por tres. Cada T está sobre el contorno del
tablero. En efecto, los índices previos quedan a su izquierda y
las alturas posteriores están debajo de ella. Las T no tienen
sucesoras externas en sus escalones.
También agrupamos de a cuatro los grupos de huecos de tamaño
tres y usamos cuadrados de tres por tres.
Cada unidad tiene longitud al menos doce. Los sobrantes de estas
divisiones, los índices ordinarios de tamaño uno o dos y los grupos
de huecos de tamaño dos tienen longitud total acotada. La unidad
adicional de ancho y altura se tratará por separado.

Cada unidad de longitud al menos $J$ forma un bloque por sí sola.
Acumulemos las demás unidades hasta alcanzar $J$ y cerremos
un bloque cada vez. Estos bloques son de longitud menor que $2J$.
Los cruces entre sus unidades son rectángulos con ambos lados de
al menos doce y se llenan con R. Los interiores de los bloques
de longitud acotada ocupan en total $O_J(W)$ celdas.
Los bloques individuales de un único índice grande tienen interior
vacío. Se toma $J>30$.

### Un bloque excepcional

Quedan las unidades que no alcanzaron $J$, los sobrantes y,
eventualmente, la modificación de un ancho y una altura.
Si no queda nada, no se necesita un bloque excepcional.
En otro caso procedamos así.

1. Si se formó algún bloque de longitud entre $J$ y $2J$,
   unámoslo a todo lo que queda. El conjunto tiene longitud
   acotada y forma el bloque excepcional. Si solo consta de un
   índice y hay que intercalar la unidad, se aplica la regla
   siguiente usando dos índices grandes.

2. Si se requiere esa regla o no hay ningún bloque de longitud
   entre $J$ y $2J$, tomemos dos índices ordinarios grandes de
   tamaños $c,d\ge J$. Existen porque con un solo índice grande
   fuera de una lista de longitud acotada el área sería $O_J(W)$.
   Pongamos entre ellos los índices pendientes de longitud total
   $z=O_J(1)$. Este será el bloque excepcional.

Cuando haga falta, intercalemos la unidad de ancho y altura entre
dos índices consecutivos del bloque excepcional. En el primer caso
el interior del bloque excepcional queda acotado. En el segundo
caso sea $c'$ el ancho del primer índice y $d'$ el alto del último,
tras una eventual intercalación. El interior tiene las primeras
$c'$ columnas de altura total $d'+O_J(1)$ y las primeras $d'$
filas desde abajo de ancho total $c'+O_J(1)$. De esas primeras
columnas retiremos un rectángulo izquierdo de altura completa,
dejando entre $J$ y $2J-1$ de ellas y usando un ancho retirado
nulo o al menos $J$. De las primeras filas restantes retiremos
un rectángulo inferior de ancho completo con la misma regla.
Los rectángulos retirados, si no son vacíos, tienen ambos lados
al menos $J$ y se incorporan a las franjas de reserva.
Queda arriba a la derecha una parte de tamaño acotado.

En ambos casos el interior acotado o la parte acotada que quedó
se llama zona excepcional. Si no hay índices de tamaño uno, es
unión de rectángulos de lados al menos dos. Para verlo basta
volver a los cruces de índices, con los anchos y altos recortados
en la segunda regla. Dividamos cada lado en doses y a lo sumo un
tres. Llenemos los cruces pequeños con las piezas de CD4, §2, de
déficit primero cero y máximo tres, usando $210,321$ en los de dos
por tres. Sus bordes inferior e izquierdo tienen edad al menos uno.
Si hay índices de tamaño uno, marquemos toda la zona excepcional.

### Franjas de reserva

Para cada bloque con otro posterior usemos el rectángulo de ancho
total del bloque y altura total de los bloques que siguen. Esto
cubre exactamente el resto. Las franjas comprenden todos estos
rectángulos y los retirados del bloque excepcional.
Ambos lados miden al menos $J$ y su área total es $A-O_J(W)$.

Fijemos $L=180$. En cada lado de dichos rectángulos separemos
múltiplos de $L$ dejando un resto entre doce y $L+11$.
Los restos se llenan con R y ocupan una fracción a lo sumo
$2(L+11)/J$ del área de las franjas. Cada cuadrado de lado $L$
se llena en principio con cuadrados de tres por tres. En su lugar
se puede poner cualquiera de las nueve piezas de ajuste del §2,
contra una esquina, y completar con R los dos rectángulos restantes.
Para M0, M3, A y B se completa con cuadrados de tres por tres.
Así estas cuatro sustituciones tienen exactamente los cambios
indicados en su tabla.

Todo lo dicho respeta las edades internas con una posible salvedad
cerca de la zona excepcional. En efecto, en las partes rectangulares
ordinarias son válidas las condiciones de las orillas del §2.
La zona excepcional está sobre el contorno, sin sucesoras externas
arriba o a la derecha. Sus marcas pueden acortar edades de otras
piezas, pero solo a distancia a lo sumo cuatro porque el relleno
inicial tiene máximo cuatro. Dejamos fijos los cuadrados de lado
$L$ que estén a distancia a lo sumo diez de dicha zona. Son
$O_J(1)$. Así ninguna sustitución podrá cambiar esos contactos.
En particular una celda de una pieza de máximo seis recién
insertada tampoco puede alcanzar la zona excepcional en seis pasos.

El fondo así obtenido tiene máximo cuatro y déficits
$\alpha,\beta=O_J(1)$ no negativos. Sin índices de tamaño uno
se tiene $\alpha=0$. En efecto, las marcas de la zona excepcional
tienen ambas predecesoras en su pieza y no puede aparecer un
uno exterior por contacto. Las sustituciones posteriores sumarán
sus dos déficits tal como indica el §2.

## 4. Realización de los histogramas

Pidamos histogramas enteros no negativos $v$ de área $A$ y máximo
al menos cuatro y a lo sumo seis, con
$$
        v/A\longrightarrow [3]^2/9,\qquad v_5\ge2v_6,\qquad
        d_1(v)=F,\qquad d_2(v)=2F+Q-M ,
$$
donde $F,Q,M$ son enteros no negativos, $M=O(1)$,
$F+Q\to\infty$. Si hay índices de tamaño uno, pedimos además
que $F\to\infty$ en esa subsucesión. Observemos que $F+Q=o(A)$.

Se pueden realizar esos histogramas en las familias del §3 desde
cierto término. Primero usemos $v_6$ piezas P6 y $v_5-2v_6$ piezas
P5. Para los déficits ponemos
$$
         f=F-\alpha,\qquad t=\max(0,M+\beta-2\alpha-Q).
$$
Se tiene $f\ge4t$ desde cierto término. En efecto $f\ge0$ por
la regla de los índices de tamaño uno y, si $t>0$, entonces $Q$
está acotado por una constante que solo depende de las cotas
elegidas. En esa subsucesión $F$ tiende a infinito y $t$ queda
acotado. Usemos
$$
   t\ \text{piezas D4},\quad f-4t\ \text{piezas D1},\quad
       Q-M-\beta+2\alpha+t\ \text{piezas D2}.
$$
Suman $f$ al primer déficit y $2F+Q-M-\beta$ al segundo.
Hasta aquí se usan $o(A)$ cuadrados de lado $L$.

Para terminar basta ajustar las frecuencias de los índices cero
y tres. Las otras quedan fijadas por los déficits, las dos edades
superiores y el área. En cada uno de esos índices la distancia
al valor pedido es a lo sumo
$$
                       2(L+11)A/J+o(A)
$$
porque el área fuera de las franjas es $O_J(W)$ y las partes
neutras de las franjas tienen exactamente la distribución límite.
Se elige $J$ antes de todo el procedimiento, tan grande que
$4\cdot310(L+11)/J<1/(3L^2)$.

Quedan al menos $A/(2L^2)$ cuadrados disponibles y basta gastar
a lo sumo 310 por unidad de cambio según el §2. Esto prueba la
realización.

## 5. Aplicación al tablero ordinario

Supongamos una sucesión de contraejemplos con $e\to\infty$.
Pasamos a subsucesiones cuando convenga. Tratemos primero el caso
de pesos a lo sumo cinco. Usamos toda la notación de CD4, §§1 y 2.
En particular
$$
 \begin{aligned}
  &W=n-6,\quad c_L=(w_L-6)_+,\quad \delta=W-\sum c_L\ge0,\\
  &H=h_{r-4},\quad q_0=h_r,\quad q_j=h_{r-j}-h_{r-j+1}\quad(1\le j\le4),\\
  &F=\sum_{a_x=1}(f_x-1),\qquad F_2=\sum_{a_x=2}(f_x-1).
 \end{aligned}
$$
Por CD4 podemos suponer acotado el número de unitarios,
$W=o(H)$ y $q/H\to[3]^2/9$. Podemos suponer además que hay al
menos tres puntos cuyo peso no es tres, por
[Tres colas](TRES_COLAS.md), con peso común tres.

### Si no hay puntos de peso menor que tres

Elijamos tres puntos de peso al menos cuatro y bajemos sus pesos
a cuatro. Bajemos a tres todos los demás. Así $\delta$ solo puede
aumentar. En efecto, en todo momento cada recta tiene masa al menos
seis y bajar en uno un peso aumenta el saldo en $f_x-1>0$.

Después de las bajadas cada recta con $k$ elegidos y $l$ otros
puntos paga en cortes $4k+3l-6$. Cobrémosle uno por cada pareja
mixta y dos por cada pareja de elegidos. Queda
$$
           4k+3l-6-kl-k(k-1)=(3-k)l-(k-2)(k-3)\ge0 .
$$
Para $k=0,1,2$ la igualdad obliga a $k+l=2$.
El cobro total es $3(m-3)+6=W$ con los pesos rebajados.

Por tanto hay igualdad en todas las rectas, el saldo es cero y
ningún peso se había bajado. La única posible recta de más de dos
puntos contiene a los tres elegidos. Tomemos uno como centro en CT.
Todas las transversales son parejas. Ordenemos las masas de los
rayos posteriores por orden inverso de rayos, con un orden fijo
dentro de cada uno. Al pasar al rayo siguiente se elimina un
sufijo de cada lista de partes y hay contacto. Esto da la
conclusión sin invocar los límites.

### Si hay un punto de peso uno o dos

Se tiene $F+F_2\to\infty$. Si quedara acotado habría a lo sumo
un punto $p$ de esos pesos, pues para dos puntos $x,y$ vale
$6(f_x+f_y-2)\ge e$ por CD4. Los cortes de las rectas por $p$
cuestan al menos $n-a_p-(6-a_p)f_p$, así que los restantes suman
a lo sumo $(6-a_p)(f_p-1)$, acotado.
Pero hay otro punto $x$ de peso al menos cuatro, y cada recta por
él que evita $p$ tiene masa al menos siete. Así también quedaría
acotado $f_x$, contradicción.

### Omitir dos tamaños de cortes

Escriba $g_i$ para la cantidad de cortes de tamaño $i$.
Sobre el triángulo de CD4 de lado $W$ omitamos todos los cortes
de tamaños uno y dos. Ahora hay $\delta+g_1+2g_2$ huecos.
Salvo si queda uno solo, agrupémoslos en ternas y a lo sumo dos
parejas. Como en CD4, elevemos cada grupo a la altura de su primera
columna. Los demás cortes se conservan. Si hay un único hueco,
dejémoslo aislado entre dos cortes de tamaño al menos tres.
Existen al menos dos en ese caso, pues la presencia de uno solo
daría $W-\max c_L\le1$.

El resultado tiene la descripción del §3. Cada corte restante es
un índice ordinario de tamaño $c_L$. Los grupos son los índices
con cruce propio. En efecto, un corte solo deja debajo la masa
de los índices posteriores, mientras que las columnas de un
grupo tienen además la altura del grupo. El hueco aislado, si
existe, añade una unidad al ancho del corte anterior y otra a la
altura del siguiente, exactamente como se permitió en el §3.

Sean $s,t$ las cantidades de parejas y ternas de huecos.
En las diagonales de grado $W-2,W-1,W,W+1$ se han agregado
respectivamente
$$
                       g_2,\qquad g_1+2g_2,\qquad s+2t,\qquad t
$$
celdas respecto del tablero original de área $H$. Pidamos
$$
             v=(q_0,q_1,q_2,q_3+t,q_4+s+2t,g_1+2g_2,g_2).
$$
La suma es el área nueva $A=H+O(W)$.
Cada marca $(x,y)$ da un maximal de exponentes $(x,y,r-x-y)$.
Para el grado $r-j$ se cuentan las celdas de edad a lo sumo $j$
hasta esa diagonal. Toda celda de grado mayor tiene edad menor
que $j$ porque cada marca tiene grado plano a lo sumo $W+1$.
Al sumar hasta la edad $j$ y descontar las diagonales de grado
superior se obtiene $h_{r-j}$ para $0\le j\le5$.
En efecto, para $j=5$ la diagonal de grado $W-2$ todavía se
cuenta pero las $g_2$ edades seis compensan la ampliación de esa
diagonal. Para $j\ge6$ las edades no restringen y el tablero no
se modificó en esas diagonales. Como en CD4, esto da la serie
del ideal.

Se tiene $v/A\to[3]^2/9$, $v_5\ge2v_6$.
Los déficits son $F$ y $2F+F_2-m_2$, donde $m_2$ cuenta las
rectas de masa dos. En efecto, el coeficiente de grado $r+1$
del numerador por [Diferencias](DIFERENCIAS.md) da
$-q_0+2q_1-q_2=F_2-m_2$. La cantidad $m_2$ está acotada
porque los unitarios lo están. Como se tiene $F+F_2\to\infty$
y no hay índices de tamaño uno, el §4 realiza el objetivo.

## 6. Un peso arbitrariamente grande

Basta el siguiente caso de CT, que no exige una hipótesis sobre
las caídas. Fijemos un punto $p$ de peso arbitrario. Supongamos
que todas las rectas que lo evitan, llamadas transversales, tienen
masa a lo sumo seis. Si el menor número de puntos de trabajo fuera
de un rayo es suficientemente grande, se obtiene la conclusión.
Los puntos de trabajo son todos salvo $p$ y los rayos son las
rectas por $p$ sin ese punto.

En efecto, tomemos una sucesión de contraejemplos donde el mínimo
exterior a los rayos tienda a infinito. Cada punto de trabajo pesa
a lo sumo cinco, pues está en una transversal.
Por [Centros con dobles](CENTROS_CON_DOBLES.md), CCD1, hay una
cantidad acotada de puntos de peso uno o dos entre ellos.
Si todos pesan al menos tres, cada transversal es una pareja y
sirve CT como en el §5. Supongamos entonces que algún punto de
trabajo pesa uno o dos.

Tomemos el tablero de CT y llamemos ahora $W$ a la suma de los
pesos de trabajo. Cada rayo es un índice ordinario de tamaño
igual a su masa. El tablero tiene solo los cruces entre distintos
índices, como en el §3. Si $g_i$ son sus tamaños, el área
$A=\sum_{i<j}g_i g_j$ es al menos $W(W-\max g_i)/2$.
Por tanto $W=o(A)$, y hay solo una cantidad acotada de índices
de tamaño uno o dos.

El histograma objetivo de CT es la suma de los polinomios de
las transversales. Para una transversal $L$ de masa $w$ y pesos
$b_i$, sus coeficientes son
$$
                (w-j-1)_+-\sum_i(b_i-j-1)_+\qquad(j\ge0)
$$
por [Edades sin cota](EDADES_SIN_COTA.md), §2. El área de esta
contribución cuenta los pares en la recta ponderados por el
producto de sus pesos y por ello la suma de las áreas es $A$.
Cada transversal que evita los pesos uno y dos aporta $[3]^2$.
Las demás son $O(W)$, de área acotada. Se tiene el límite del §4
y el objetivo es cero por encima de la edad cuatro.

Sean $F,Q$ las incidencias en transversales de puntos unitarios
y dobles, respectivamente, y $M$ el número de transversales de
masa dos. Al sustituir $j=0,1,2$ en la fórmula se obtienen los
déficits $F$ y $2F+Q-M$. Está acotado $M$ porque hay una cantidad
acotada de unitarios. Cada punto de trabajo está en una cantidad
de transversales que tiende uniformemente a infinito, pues debe
cubrir todos los puntos de otros rayos y cada transversal tiene
tamaño a lo sumo seis. Por tanto $F+Q\to\infty$ y si hay un
índice de tamaño uno, $F$ tiende a infinito en esa subsucesión.
Se aplica el §4 y se obtiene la conclusión por CT.

Para terminar el teorema, si algún $a_p\ge6$, la condición
$h_{r-5}\le h_{r-4}$ obliga a que las transversales que evitan
$p$ tengan masa a lo sumo seis, por CT, §1. El mínimo exterior
a los rayos es al menos $e$. Así también en esta última rama
se llega a una contradicción. $\square$

La prueba no da una cota para el caso de pocos puntos exteriores.
Tampoco demuestra el resultado para cinco o más caídas.
