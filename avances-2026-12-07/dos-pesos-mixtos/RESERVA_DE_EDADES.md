# Una reserva de edades para tres caídas con pesos hasta tres

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Sea $N$ de rango tres sin lazos. Sus puntos son los de la
simplificación y sus pesos, las multiplicidades de las clases
paralelas. Hay $u$ unitarios, $b$ dobles y $t\ge1$ triples, sin
otros pesos. Sea $h$ el vector del complejo de independencia del
dual, de rango $r=u+2b+3t-3$. En cada recta $L$, incluidas las de
dos puntos, sean $i_L,h_L$ sus cantidades de unitarios y triples,
$w_L$ la masa y $c_L=(w_L-5)_+$. Llamamos cortes a los $c_L>0$.
Escribimos $m_j$ para la cantidad de rectas de masa $j$. Ponemos
$$
 \begin{gathered}
  W=r-2,\quad B=\max c_L,\quad K=W-B,\quad
  \delta=W-\sum c_L,\qquad \tau=1-t+\sum(h_L-1)_+,\\
  F=\sum i_L-u,\qquad k=h_{r-3}-h_{r-2},\qquad
  P=1+\delta+\#\{L:c_L>0\}+\tau,\\
  s=\#\{L:w_L=4,\ h_L=1\},\qquad
  L_0=m_3+\#\{L:w_L=5,\ h_L=0\},\qquad X=F-s-L_0 .
 \end{gathered}
$$

**Teorema candidato a mano.** Suponga
$$
     h_{r-3}\ge h_{r-4},\qquad k>0,\qquad K\ge10^{55}.
$$
Es suficiente para que $h$ sea una O-sucesión pura cualquiera de
estas dos condiciones.

* **A.** $k\ge10^{12}K$, o bien $k\ge10^{12}P$ y $F\ge20W$.
* **B.** $k<10^{12}P$, $s\ge10^{20}P$, $X\ge10^{20}P$ y $F\ge20W$.

La idea es dedicar áreas previsibles a las rectas de masas pequeñas
y al resto de las incidencias de unitarios, con errores proporcionales
al número de cortes y huecos. En A se guarda un rectángulo donde
una pieza de doce por doce produce dos treses más que la misma
superficie de barras. En B otra pieza permite aumentar la cantidad
de doses por encima de la de unos.

Abreviamos [Diagonales con unitarios](DIAGONALES_CON_UNITARIOS.md)
por DU, [Dos diagonales](DOS_DIAGONALES_Y_EDAD_CUATRO.md) por DD y
[Muchos unitarios con triples](MUCHOS_UNITARIOS_CON_TRIPLES.md) por MU.

## 2. Dos tableros

Escribimos
$$
 H=h_{r-3},\quad C=h_{r-2}-h_{r-1},\quad J=h_{r-1}-h_r,\quad
 T=h_r,\quad V=m_4-s,\quad D_+=\#\{L:c_L>0,\ h_L=0\}.
$$
Por MU, §1,
$$
 \begin{aligned}
  &\delta=h_{r-3}-h_{r-4}\ge0,\quad H\ge WK/2,\quad
    0\le\tau\le K,\quad 1\le P\le4K,\quad F=2T-J,\\
  &C=2k+s+V+\delta,\qquad \eta=J-C=L_0+V+D_+-\tau .                 \tag{1}
 \end{aligned}
$$
Para $P$ basta separar un corte máximo. Además $X\ge-1$.
En efecto cada recta contada en $s+L_0$ contiene un unitario y
$\sum(i_L-1)_+\ge u-1$ por conexión de los unitarios cuando los hay.

Partimos del triángulo de celdas enteras $x,y\ge0$, $x+y<W$.
Cada corte $c$ en un intervalo $[a,a+c)$ deja sus columnas a altura
$W-a-c$. Los intervalos son disjuntos. Los lugares libres son huecos.
Las edades de las celdas cuentan pasos arriba o a la derecha hasta
una marca. Los ceros son las marcas.

**Tablero A.** Se usa DD, §2, y DU, §3. Omitimos los $G$ cortes
de tamaño uno, todos. Sean
$$
  \epsilon=[\delta+G=1],\qquad 2p+3q=\delta+G-\epsilon,\qquad
  p\ge0,\quad q\in\{0,1\},\quad k'=k+p+2q .
$$
Se ponen $p$ parejas y luego $q$ ternas de huecos al principio,
cada grupo con la altura inicial del grupo, seguidos de los cortes
restantes en orden creciente. Si $\epsilon=1$, el hueco se pone
tras el primer corte sin extender nada. Entonces hay por lo menos
dos cortes de tamaño al menos dos, por $K\ge10^{55}$.
El área y las frecuencias que bastan de cero a cuatro son
$$
             A=H+G+p+3q,\qquad (T,J,C+q,k',G).
$$
Efectivamente las marcas dan maximales $(x,y,r-x-y)$ y al contar
divisores de grado $r-j$ se toman las edades a lo sumo $j$ hasta
la diagonal de suma $r-j$, con las correcciones de DU, §3.

Se usarán $F$, los números de treses y cuatros y el parámetro aditivo
$\xi=4T-A+2k'$. Dados el área y esos cuatro parámetros se recupera
el histograma. Por DU, (6), y (1),
$$
 \begin{aligned}
 A &=6k'+X/2+2L_0+3s+4V+\alpha,\\
 \xi&=3X/2+2L_0+s+\beta,\\
 2\alpha&=3(D_+-\tau-G-q)+5\epsilon,\qquad
 2\beta=D_+-\tau-G-q-\epsilon .
 \end{aligned}                                                       \tag{2}
$$
En particular $|\alpha|,|\beta|\le10P$.

**Tablero B.** Se conserva el tablero de MU, §1, con los $\delta$
huecos al principio sin extender, y luego todos los cortes en orden
creciente. Su área es $H$ y bastan las frecuencias $(T,J,C,k)$.
Aquí usaremos el área y $k,C,\eta$, que recuperan el histograma.

## 3. La división común

Ponga
$$
 D=\begin{cases}10^5P+6K&\text{en A con } F<20W,\\10^5P&\text{en A con }F\ge20W,\\10^5P+k&\text{en B},\end{cases}
 \qquad N_0=\lceil100\sqrt D\rceil,\qquad R=12N_0 .
$$
Dejaremos una reserva rectangular con esquina inferior izquierda
en el origen, alto $R$ y ancho $U=12(N_0+j)$, $0\le j\le5$. Se tiene
$R+60<K/8$ porque $D\le(10^{12}+10^5)4K$ y $K\ge10^{55}$.

### Grupos

Cada corte utilizado da un índice de ancho y alto iguales a la longitud
del corte. También cada pareja o terna de huecos en A, y cada hueco
individual en B. En A si $\epsilon=1$ no se da índice al hueco y se
suma uno al primer ancho y al segundo alto. Los anchos se leen desde
la izquierda, los altos desde arriba. Por DD, §2, el tablero consta
de todos los cruces del ancho de un índice con el alto de cada índice
posterior y de los cruces de los índices de huecos consigo mismos.
Para B la misma descripción sale de la altura de cada columna libre,
que incluye el alto uno de su índice. Hay a lo sumo $P$ índices.

Agrupamos antes de los posibles aumentos por $\epsilon$. Entre las
longitudes menores que 24 se cierra cada grupo al llegar por primera
vez a suma al menos 24. El resto menor que 24 se añade al último
grupo pequeño. Si no hay tal grupo, forma un grupo inicial solo.
Cada longitud de 24 en adelante forma un grupo propio. Los grupos de
pequeñas tienen totales de anchos y altos a lo sumo 72, aun con los
posibles aumentos de uno. Salvo el posible primer grupo, cada grupo
suma al menos 24 en ambas dimensiones. Hay por lo menos dos grupos,
pues una única longitud grande en toda la lista con un solo índice
es incompatible con $K$ y un solo grupo de pequeñas no llega a $W$.

En A con $F<20W$, si el primer grupo tiene ancho menor que seis
lo unimos a la siguiente longitud grande $l$. En este supuesto hay
al menos dos longitudes grandes por $K$, y $l\le K$ porque otra
longitud grande, la última, es $B$. Se añaden cruces internos de área
a lo sumo $5(l+1)\le6K$. El alto de la franja de este primer grupo
seguirá siendo al menos $K/4$ porque queda el último corte de longitud
al menos $l$ y la longitud consumida no pasa de $l+7$.

En cada grupo dejamos aparte sus cruces internos, incluidos los
de índices repetidos. Salvo la unión anterior, solo los grupos de
pequeñas pueden tenerlos.
El resto se divide por grupos, de izquierda a derecha, en rectángulos
que llamaremos franjas. Una franja tiene el ancho de su grupo y el
alto $v$ dado por la suma de altos de los grupos posteriores. Se apoya
en la base del tablero. Se ignora la última franja, vacía. De una a
otra el alto baja al menos 24. Los cruces internos del grupo están a
altura $y\ge v$.

Toda franja que empieza en $x<K/8$ alcanza alto al menos $K/4$.
Para un grupo pequeño basta $v\ge W-x-73$. Para uno grande que no
sea el último, si su longitud es $l$, se tiene $v\ge l$ por el orden
y $v\ge W-x-l-2$. El último grupo, si es grande, empieza en $W-B=K$,
pues se dejó un corte máximo al final. Si es pequeño empieza en
$x\ge W-72$.

### Quitar la reserva y dividir en bloques

Elija $U$ entre los seis valores indicados de modo que no quede a
distancia de uno a cinco de ningún límite vertical de franjas. Es posible porque
en el intervalo de 70 unidades que interesa los límites consecutivos
están separados al menos 24, y cada límite excluye a lo sumo un
múltiplo de doce. Si se corta una franja por dentro, el ancho que
queda a la derecha de la reserva es al menos seis.

En las franjas que empiezan antes de $U$ quitamos las $R$ filas inferiores
en todo su ancho, y en la última de ellas queda, si se cortó por dentro,
un rectángulo adicional a la derecha de la reserva, de alto $R$.
Las demás franjas se dejan como están. Cada franja salvo la última
vacía conserva una parte superior o completa de altura al menos 24.

Se divide cada una de estas partes de abajo arriba en bandas de doce
filas, dejando un resto superior de 6 a 17 filas. El rectángulo
adicional, si lo hay, se divide igual pero sin dejar resto. En cada
banda se subdivide el ancho en trozos de longitudes entre dos y doce
(en B, solo si el ancho total es uno se usa ese único bloque). En el resto superior se toman desde la
izquierda trozos de ancho doce y alto igual al del resto, dejando a la
derecha una esquina de ancho menor que doce, salvo que en A se deja
ancho trece en vez de uno cuando sea necesario. En A ningún ancho
total es uno. Las esquinas de ancho cero se omiten. Así se tienen
bloques de doce por $n$, $n\le17$, pudiendo trasponer. En A siempre
$n\ge2$.

En total se dejaron aparte cruces internos y esquinas de área
$$
                   E\le (72^2+13\cdot17)P+6K[\mathrm A, F<20W]\le D.                  \tag{3}
$$
En A se cubren estas partes subdividiendo cada lado en doses y treses,
con las tres piezas básicas de DD, §4. En B se marcan todas sus celdas.

Ordenamos los bloques **por franjas de izquierda a derecha**, y en
cada una primero el rectángulo adicional si lo tiene, luego las bandas
de abajo arriba y por último el resto superior. Dentro de cada banda
o resto se procede de izquierda a derecha. Entre dos bloques distintos
una sucesora inmediata siempre pertenece al posterior. Además ninguna
celda de los cruces internos o de las esquinas tiene una sucesora
en un bloque. En efecto, están encima de los bloques de su franja y
a altura por lo menos $v-17$, mientras los bloques de la siguiente
terminan por debajo de $v-24$. Esto permite controlar todos los
contactos sin pagar un error proporcional a $W$.

## 4. Cómo se llenan los bloques

Usamos cinco tipos en este orden, tomando un segmento consecutivo
de bloques por tipo, posiblemente vacío. Las columnas para el área
y el histograma son por unidad de la última columna. En cada bloque
se repite la unidad hasta llenarlo.

| Tipo | Área | $T$ | $J$ | Doses | Treses | $F$ | $\xi$ | Unidad |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | 1 | 1 | 0 | 0 | 0 | 2 | 3 | Marca |
| 2 | 2 | 1 | 1 | 0 | 0 | 1 | 2 | Dominó |
| 3 | 3 | 1 | 1 | 1 | 0 | 1 | 1 | Barra de uno por tres |
| 4 | 4 | 1 | 2 | 1 | 0 | 0 | 0 | Cuadrado ordinario |
| 5 | 6 | 1 | 2 | 2 | 1 | 0 | 0 | Barra de dos por tres |

En los tipos 2 y 3 la barra va paralela a la dimensión de doce.
Se marca el extremo superior o derecho. Así las barras son verticales
en las bandas, horizontales en el resto superior de una franja.
En 4 y 5 se necesita $n\ge2$. Para 5 basta dividir $n$ en doses y
treses y usar las barras de DD, §4. Para 4, si $n$ es par se usan
cuadrados de dos por dos. Si es impar y al menos siete se usa para
doce por siete la opción de DD sin treses ni cuatros con $\xi=0$.
Tiene $F=0$, luego da exactamente el histograma de 21 cuadrados.
Para no necesitar anchos tres ni cinco en 4, en cada banda de ancho
al menos seis lo dividimos en seises y doses, tras quitar un siete
si el ancho es impar.

Así solo puede haber bloques de ancho uno, tres o cinco en las
bandas de una primera franja de ancho total menor que seis, y
solo cuando $F\ge20W$. En ese caso los bloques de
dicho grupo, de área a lo sumo $5W$ en conjunto, se llenarán antes
de llegar al tipo 4 según las cuentas de los §§5 y 6.

### Estabilidad de las edades

Dentro de 1 y 2 las edades son cero o uno. El tipo 3 tiene edades
a lo sumo dos. En barras verticales el borde inferior tiene edad
dos y el superior cero. En barras horizontales el izquierdo tiene
edad dos y el derecho cero. Solo hay que cuidar que un dos no
reciba una marca externa como sucesora.

* Entre barras verticales contiguas de lado a lado, los dos quedan
  alineados porque todas las bandas empiezan en una altura múltiplo
  de doce. Al apilar barras horizontales de tipo 3 se cumple lo mismo
  porque los trozos de doce empiezan en la misma columna de la franja
  módulo doce.
* En los demás contactos entre bloques de tipo 3, o bien la celda
  anterior del contacto está marcada o bien la sucesora es positiva.
  Las sucesoras externas en 4 o 5 nunca están marcadas por los
  bordes de DD. También estos dos tipos son estables entre sí,
  pues sus bordes superior y derecho tienen edad a lo sumo dos
  y los bordes inferior e izquierdo son positivos.
* La reserva es un ideal. En A su borde exterior superior y derecho
  se cubrirá con cuadrados ordinarios y en B será estable ante
  cualquier sucesora. Los cruces y esquinas de (3) solo pueden
  recibir sucesoras entre sí. En A se usan allí piezas de DD y
  todos los contactos son estables. En B, donde no se usará el tipo 5,
  sus marcas pueden acortar una edad dos de algún bloque a uno.
  Se cuentan esos cambios al final. Son a lo sumo $2E$, pues una
  marca nueva debe ser inmediatamente vecina para mejorar un dos.

Esto se verifica también con la regla local de uno más el mínimo
de las edades sucesoras en cada celda positiva. En B los cambios de
dos a uno no causan más cambios en los bloques, porque no contienen
treses.

### Redondear áreas

Para cada tipo salvo el último tomaremos, desde el primer bloque
disponible, el prefijo más largo sin exceder el área pedida. Si hay
área suficiente se pierde menos de 204 por tipo, pues cada bloque
tiene área a lo sumo $12\cdot17$. El último tipo cubre todo el resto.

## 5. Caso A

En la reserva colocamos un marco de espesor doce en las caras
superior y derecha, cubierto por cuadrados ordinarios. Quedan
$M=(N_0-1)(U/12-1)$ casillas de doce por doce. Por las definiciones
del §3 y $D\ge10^5$ se tiene
$$
  9000D\le M\le20000D,\qquad
  UR\le3\cdot10^6 D,\qquad 0\le UR-144M\le100D .                    \tag{4}
$$
En la tercera basta $12^2(2N_0+4)\le100D$.
En este caso $k\ge2\cdot10^6 D$. Para $F<20W$ se usa
$D\le(4\cdot10^5+6)K$ y en el resto $D=10^5P$.

### Repartir los bloques

Pedimos para los tipos 1 a 4 las áreas
$$
        \lfloor X/2\rfloor,\qquad 2L_0,\qquad 3s,\qquad 4V .        \tag{5}
$$
Solo si $X=-1$ se reemplaza la primera por cero y se descuenta
una unidad de $L_0$ o de $s$, a elección entre los positivos.
Así nunca se pide aportar más de $F$ y a lo sumo falta uno antes
del redondeo. Las áreas difieren de los términos correspondientes
en (2) en menos de cuatro en total. Hay área suficiente porque
$$
                     6k'-10P-4\ge UR+E
$$
por (3), (4). Si $F\ge20W$, las áreas de 1 a 3 suman al menos
$(F-1)/2$. Aun descontando tres redondeos, cubren más de $5W$.
Tras aplicar el §4 se usa el tipo 5 en todos los demás bloques.

Sean $b_3$ el número de treses y $F_b,\xi_b$ los parámetros ya
realizados en el tablero salvo las $M$ casillas de doce por doce.
No se usaron cuatros. Afirmamos
$$
  0\le F-F_b\le1000,\qquad
  |\xi-\xi_b|\le10D,\qquad |k'-b_3-24M|\le50D .                     \tag{6}
$$
Para $F$ solo cuentan los tres primeros tipos, con aporte por celda
a lo sumo dos en el primero y a lo sumo uno en los otros dos. Para
$\xi$, antes de redondear, los tres tipos dan $3X/2+2L_0+s$ salvo
un error de a lo sumo doce por la elección en (5). El redondeo
cuesta a lo sumo $3\cdot3\cdot204$, y la parte de (3) aporta en
valor absoluto a lo sumo $E$, por las piezas básicas de DD.
Para los treses el área de tipo 5, por (2), difiere de
$6k'-144M$ en a lo sumo
$$
             10P+4+4\cdot204+E+100D .
$$
Se divide por seis y se cuentan también a lo sumo $E/6$ treses
adicionales de (3). Esto da (6).

### Usar la reserva

Cada casilla admite las siguientes opciones, en el orden de cuatros,
treses, $F$ y $\xi$.
$$
    (0,0,0,0),\quad(1,2,0,0),\quad(0,1,0,2),\quad
    (0,0,0,\pm4),\quad(0,0,1,4),\quad(0,26,0,0).
$$
Para la última se usa la pieza de MU, §2, de doce por doce, con
23 marcas, 46 unos, 49 doses y 26 treses. En particular
$4\cdot23-144+2\cdot26=0$. Para las demás se usan dos mitades de
doce por seis. Una con todos los parámetros de la lista nulos y
la otra con la opción correspondiente de DD, §4, o DU, §4. Como
en DD, todas las opciones tienen edades a lo sumo dos en los bordes
superior y derecho y positivas en los otros dos. El marco tiene
bordes superior y derecho de edades a lo sumo uno. Por tanto se
conservan todas las edades.

Tomamos $G$ opciones con cuatro y $F-F_b$ opciones con aporte uno
a $F$. Faltan $k'-b_3-2G$ treses, cantidad positiva por (6) y
$G\le P$. Se realizan en grupos de 26 y el residuo de a uno.
Ya coinciden $k'$ y el área, de modo que la diferencia restante
en $\xi$ es múltiplo de cuatro. Por (6) su valor absoluto no pasa
de $10D+4000+50$. Se corrige con las opciones de aporte $\pm4$.
Bastan las casillas disponibles pues
$$
      G+1000+(24M+50D)/26+25+(10D+4050)/4\le M
$$
por (4). En las demás se usa la opción nula. Esto termina A.

## 6. Caso B

Ahora $D=10^5P+k$, $E\le D$, y hay $M=N_0 U/12$ casillas de doce
por doce en la reserva, sin marco. Se tiene
$$
        10000D\le M\le20000D,\qquad UR=144M\le3\cdot10^6D,\qquad
        UR\le\min(s,X)/25 .
$$
Para la última basta usar $k<10^{12}P$ y las hipótesis en B.

### Opciones iniciales

En $k$ casillas se coloca la pieza con un tres de ocho por ocho de
[Tres caídas con unitarios y dobles](TRES_CAIDAS_CON_UNITARIOS_Y_DOBLES.md),
§3, y se marca el resto de cada casilla. Las demás casillas usan una
de cuatro opciones, completando siempre con marcas sueltas. En la
tabla se dan $C$ y $\eta$ por casilla.

| Pieza | $C$ | $\eta$ |
|---|---:|---:|
| Diez por diez de [Tres pesos y dos caídas](TRES_PESOS_DOS_CAIDAS.md), §3 | 24 | −1 |
| Un cuadrado ordinario | 1 | 1 |
| Un dominó | 0 | 1 |
| Solo marcas | 0 | 0 |

Se coloca cada pieza en la esquina inferior izquierda de su casilla.
Todas tienen bordes superior y derecho con edades a lo sumo uno y se
conservan sus edades aunque se añadan marcas externas. La reserva
es un ideal, por lo que sus cambios no afectan a ninguna celda
exterior.

Sea $n=\lfloor(M-k)/8\rfloor$. Usamos $5n$ opciones de diez por
diez, $n$ cuadrados, $n$ dominós y el resto solo marcas. Si
$C_0,\eta_0,F_0$ son los totales de la reserva y $a_0=C_0-2k$, se
tiene
$$
               n\ge1200D,\quad \eta_0\le-3n+144k\le-3000D .
$$
También $|\eta_0|\le UR$, $-2k\le a_0\le UR$ y $0\le F_0\le2UR$.

### Reparto antes del redondeo

Fuera de la reserva y de las $E$ marcas de (3), pedimos las siguientes
cantidades de unidades de los cuatro primeros tipos del §4.
$$
 \begin{aligned}
  n_4&=V,\qquad
  n_3=C-C_0-n_4=s+\delta-a_0,\\
  n_2&=\eta-\eta_0-n_4=L_0+D_+-\tau-\eta_0,\\
  2n_1&=F-F_0-2E-n_2-n_3
       =X-F_0-2E-D_++\tau+\eta_0-\delta+a_0 .
 \end{aligned}                                                       \tag{7}
$$
Son cantidades no negativas. En efecto $s\ge25UR$, $\tau\le P$ y
$2n_1\ge X-3UR-2E-P-2k>0$. El reparto formal iguala $C,\eta,F,k$
por la tabla del §4. Estos parámetros determinan también el área
porque determinan $J$ y $T$, así que
$$
                   n_1+2n_2+3n_3+4n_4=H-UR-E.
$$
En particular $n_1$ es entero. El área de los primeros tres tipos
es al menos $(F-F_0-2E)/2\ge F/2-UR-E$, mayor que $5W+612$
porque $F\ge20W$, $UR\le X/25\le F/25$ y $E\le D$.

### Último ajuste

Redondee las áreas de los tres primeros tipos según el §4 y llene
el resto con el cuarto. Se mantiene el número de treses de la reserva.
Por el redondeo menos de 612 celdas pasan, en el cálculo de áreas,
de los tres tipos iniciales al último. El error que esto causa en
$C$ o en $\eta$ no excede 612, pues los aportes por unidad de área
en la tabla del §4 están entre cero y uno para ambos parámetros.
Después se computan los posibles cambios de edad dos a uno por
contacto con las $E$ marcas, que cambian $C$ en a lo sumo $2E$
y $\eta$ en a lo sumo $4E$ en valor absoluto.

Sean $d_C,d_\eta$ las correcciones necesarias en la reserva. En
la tabla de este apartado se mantiene la cantidad de diez por diez,
se suma $d_C$ al número de cuadrados, $d_\eta-d_C$ al de dominós y
se resta $d_\eta$ al de casillas de solo marcas. Hay cantidades
suficientes pues
$$
             |d_C|+|d_\eta|\le1224+6E\le n .
$$
Quedan así exactamente $C,\eta,k$ y el área prevista, lo que da
el histograma requerido en B. Esto termina la prueba. $\square$

## 7. Control auxiliar

[Programa](control_reserva_de_edades.py) y [registro](reserva_de_edades.log),
Python 3 con aserciones. Se usaron las tablas de DD, DU y MU.
Se verificaron las piezas, 11520 sustituciones en (2) y 1704 elecciones
de tamaño de la reserva para las cotas de capacidad.

Para el control de contactos se armaron 96 tableros de dimensiones
reducidas, usando $R=24$ y repartos de tipos en el orden del §4, sin
exigir el umbral ni el histograma de un matroide. Se cubrieron ambas
reglas de agrupación de A y también B. Se recalcularon las distancias
a las marcas en las 1 916 343 celdas de esos ejemplos. No hubo cambios
en A. En B hubo 122 cambios, todos de dos a uno por contacto con una
marca en las regiones de (3). Estos controles complementan la prueba
general de las cotas y de la estabilidad.
