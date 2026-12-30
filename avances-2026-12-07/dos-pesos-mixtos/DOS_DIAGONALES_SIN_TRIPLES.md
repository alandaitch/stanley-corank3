# Dos diagonales sin triples y una cota absoluta

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ de rango tres sin lazos, con $u\ge3$ clases unitarias y
$b$ clases dobles, sin otros pesos. Escribimos $h$ para el vector
del complejo de independencia de $N^*$ y $r=u+2b-3$ para su rango.
Para cada recta $L$ de la simplificación sean $w_L$ su masa e $i_L$
su cantidad de unitarios. Se cuentan también las rectas de dos
puntos. Ponga
$$
         W=r-2,\quad c_L=(w_L-5)_+,\quad B=\max c_L,\quad K=W-B .
$$

**Teorema candidato a mano.** Si
$$
         h_{r-3}\ge h_{r-4},\qquad h_{r-3}>h_{r-2},
         \qquad K\ge256 ,
$$
entonces $h$ es una O-sucesión pura. Se permite que todos los
unitarios sean colineales.

Adaptamos la construcción de [Dos diagonales](DOS_DIAGONALES_Y_EDAD_CUATRO.md),
DD, y [Diagonales con unitarios](DIAGONALES_CON_UNITARIOS.md), DU.
Algunos cortes de tamaño uno se conservan para no gastar más
treses que los disponibles. Se agrupan de seis en seis y se
protegen sus marcas en rectángulos que ya era necesario reservar.
Un recuento conjunto del área y de la corrección a las marcas
permite una cota independiente de la cantidad de unitarios.

## 2. Cantidades

Sea $m_s$ el número de rectas de masa $s$. Denote
$$
 \begin{gathered}
   H=h_{r-3},\quad k=H-h_{r-2},\quad C=h_{r-2}-h_{r-1},\quad
   J=h_{r-1}-h_r,\quad T=h_r,\quad D=W+K,\\
   M=m_3,\quad F=\sum i_L-u,\quad g=\#\{L:c_L=1\},
   \qquad \delta=W-\sum c_L .
 \end{gathered}
$$
Por [Tres caídas con unitarios y dobles](TRES_CAIDAS_CON_UNITARIOS_Y_DOBLES.md),
en adelante TC, §§1 y 2, tenemos
$$
 \begin{gathered}
   \delta=h_{r-3}-h_{r-4}\ge0,\qquad
   H=\binom{W+1}2-\sum_L\binom{c_L+1}2\ge WK/2,\\
   k=m_{\ge5}-1-\delta>0,\quad C=2k+m_4+\delta,\quad
   J=2T-F=2C+M-k,\qquad 2H=8C+3M+F-k .
 \end{gathered}                                                       \tag{1}
$$
Las identidades valen también con unitarios colineales. Para las
desigualdades de incidencia basta ahora $\sum(i_L-1)_+\ge u-1$ por
conexión de los unitarios. Hay a lo sumo $K+1$ cortes positivos.
Como en TC cada recta de masa tres tiene un unitario y la única
pérdida al contar además las rectas de masa al menos cinco viene
de las que no tienen unitarios, todas con corte positivo. Así
$$
 M\le F+1,\qquad M+k+\delta-F\le K+1,\qquad g+\delta\le W.           \tag{2}
$$
En efecto $M+m_{\ge5}\le F+1+(K+1)$. La última es inmediata por
la definición de $\delta$.

**Si $F\ge D$.** Vale la prueba de TC, §4, también aquí. Detallamos
los ajustes. Con la notación de ese apartado sigue valiendo
$p\le\max(\lceil k/12\rceil,\lceil D/6\rceil)$ pues
$$
 (C-q)/3\le(2D+K+1)/24,\qquad
 (k-F+D-2)/9\le(K+D-1)/9 .
$$
Nada cambia para $C\ge19p$. En el caso $C<19p$, si $p$ no fuese
$\lceil k/12\rceil$ se tendría $F\le2D+k$ como allí y
$$
 H\le19C/4+4D+3/2<(19/4)\cdot19(D/6+1)+4D+3/2<26D.
$$
Esto contradice $H\ge KD/4$. Por tanto siguen $k\le41$, $p\le4$,
$C\le75$ y se dispone de $F\ge H/2-2C-3/4\ge D+k+3$ para terminar
como allí. En adelante
$$
                           F<D\le2W.                               \tag{3}
$$

**Cotas inferiores.** Se cumplen
$$
                   4F\ge K,\qquad 4F\ge3(g+\delta)-6 .             \tag{4}
$$
Cada unitario ve masa $W+4$ en los demás puntos, a lo sumo $4+c_L$
por recta incidente. Así $4F\ge uW-\sum i_L c_L$. Si los unitarios
no son colineales, esto da $4F\ge W$. Si están en una recta $A$,
al excluirla cada unitario ve masa exterior $W+5-w_A\ge W-c_A$
en las otras rectas. Los cortes de éstas se cobran a lo sumo una
vez en total. Resulta $4F\ge(u-1)(W-c_A)\ge K$.

Para la segunda cota descuente a lo sumo $u$ por unidad de corte
en los cortes de tamaño mayor que uno. En los de tamaño uno,
de masa seis, hay a lo sumo seis unitarios y su número es par.
Si $u\ge9$ queda $4F\ge u(g+\delta)-6g$. Si $3\le u\le8$, por
paridad se puede cobrar cada incidencia a un par ordenado de
unitarios distinto, dando $4F\ge u(g+\delta)-u(u-1)$. Esto basta
si $g+\delta\ge u+2$. En el resto basta $4F\ge K$.

## 3. El tablero y el coste de fijar una región

De los $g$ cortes uno omitimos
$$
               G=\min\left(g,\left\lfloor
                    \frac{2k+\delta-1}3\right\rfloor\right).
$$
Conservamos $j=g-G$. Si $j=1$ y $G\ge1$, disminuimos $G$ en uno
y dejamos $j=2$. Ponemos
$$
 \epsilon=[\delta+G=1],\quad 2p+3q=\delta+G-\epsilon,\quad
 p\ge0,\quad q\in\{0,1\},\quad k'=k+p+2q,\quad P=k'-2G .
$$
De la elección de $G$ y de $k\ge g-1-\delta$ salen
$$
 \begin{aligned}
 P&=k+(\delta-3G+q-\epsilon)/2\ge0,\\
 j&\le(g+\delta+8)/3\le 4F/9+10/3,\qquad F\ge j+31 .           \tag{5}
 \end{aligned}
$$
En la segunda línea se usó (4) y $F\ge64$.

Se usa el tablero de DD, §2, con los $j$ cortes uno adicionales
como en DU, §3. En el triángulo $x,y\ge0,\ x+y<W$ de celdas enteras
cada corte utilizado de longitud $c$ en un intervalo $[a,a+c)$
deja sus columnas a altura $W-a-c$. Los intervalos son disjuntos.
Los huecos se agrupan en $p$ parejas y $q$ ternas, salvo el posible
hueco aislado indicado por $\epsilon$. En cada pareja o terna se
extienden las columnas a la altura de la primera. El hueco aislado
conserva su altura original.

La edad de una celda es la distancia mínima arriba o a la derecha
hasta una marca. Como en DU, §3, basta realizar en este tablero las
frecuencias de cero a cuatro
$$
     (T,J,C+q,k',G),\qquad A=H+G+p+3q
$$
donde $A$ es el área. En efecto las marcas $(x,y)$ dan maximales
$(x,y,r-x-y)$. Al contar divisores de grado $r-i$ se usan las celdas
de edad a lo sumo $i$ hasta la diagonal de suma $r-i$. En grado
$r-2$ se descuentan $q$ celdas, en grado $r-3$ se descuentan $p+3q$.
En los grados menores todas las celdas añadidas quedan fuera.

Para una región de área $a$ con $t$ marcas, $b_1$ unos y $b_3$ treses
utilizamos
$$
 F_0=2t-b_1,\qquad \psi_0=2b_1-a+2b_3=\xi_0-2F_0
$$
con $\xi_0$ de DU. Ambas cantidades son aditivas si se toman las
edades finales. Dadas las frecuencias de treses y cuatros y el área,
basta ajustar $F$ y $\psi=2J-A+2k'$. Por (1),
$$
              2\psi=M+k+\delta-F-G-q-\epsilon,\qquad
              |\psi+G|\le W+1 .                                  \tag{6}
$$
La cota sale de (2), (3) y $G\le W$. Para una región que fijamos
definimos su coste como $a+21|\psi_0|$.

**Contactos.** Usaremos las piezas de DD y DU, que tienen edades
positivas en los bordes izquierdo e inferior y a lo sumo dos en
los bordes superior y derecho. Estas condiciones permiten yuxtaponer
las piezas con sus edades, pues en una celda no marcada la edad es
uno más el mínimo de las edades sucesoras, ignorando las ausentes.
Llamaremos compatibles a las piezas rectangulares con esas dos
condiciones y edades realizadas por sus marcas internas. En particular
son compatibles los cuadrados ordinarios de dos por dos, las barras
de dos por tres y las piezas básicas de tres por tres de DD. Para
dos por tres también usaremos la pieza de filas $100,211$, de arriba
abajo. Tiene $F_0=1,\psi_0=0$ y ningún tres ni cuatro. Las piezas
compatibles se pueden trasponer.

## 4. Grupos e interiores

Cada índice ordinario tiene longitud al menos dos. Son los cortes
de esa longitud o mayor y las parejas y ternas de huecos. Los
$j$ cortes uno se tratan aparte. Un índice de longitud $l$ tiene
ancho y alto $l$, salvo el ajuste por hueco aislado que detallamos
abajo. Leemos los anchos desde la izquierda y los altos desde arriba.
El tablero es la unión de los cruces del ancho de cada índice con el
alto de todo índice posterior, y también consigo mismo si representa
huecos. Esto sigue columna por columna como en DD, §2, y permite
cualquier orden de los índices.

Agrupamos índices consecutivos. Dentro de cada grupo se fijan sus
cruces internos, incluidos los de un índice consigo mismo si los hay.
El resto se divide en franjas, una por grupo, con el ancho de ese grupo
y el alto total de los grupos posteriores. Se omite la última,
vacía. Mostraremos que el coste de los interiores, contando además
una posible franja estrecha, no excede
$$
                          27W+1100 .                              \tag{7}
$$

### Índices ordinarios

Los índices de longitud al menos seis forman grupos individuales.
Con los de dos se forman grupos de tres índices iguales y con los de
tres, cuatro o cinco se forman grupos de dos índices iguales. Los
sobrantes suman a lo sumo $2+2+3+4+5=16$. Si suman al menos seis,
hacen un grupo aparte. Si suman entre uno y cinco, se unen a un grupo
de iguales de longitud individual a lo sumo cinco si lo hay. Si no,
se colocan justo antes de un índice de longitud $l\ge6$ y se forma un
solo grupo con él. Este último índice existe cuando hace falta,
pues las longitudes ordinarias suman $W-j-\epsilon>5$ por (5) y (2).

Si $j=0$ y $\epsilon=1$, ponga el hueco aislado entre dos grupos.
Hay al menos dos, pues uno solo de longitud pequeña no alcanza $W-1$,
y si solo hay uno con longitud grande se tendría $K\le6$. Sume
uno al último ancho del grupo anterior y al primer alto del siguiente.
Efectivamente la columna del hueco tiene la misma altura que las del
último corte anterior, y los cruces con grupos previos ganan una fila.
Los cruces internos no cambian porque no hay índices de huecos en
este caso.

Fijamos estos interiores sin treses ni cuatros y con $0\le F_0\le16$.
El coste total es a lo sumo $15W+640$.

* En los grupos de iguales sin sobrantes use cuadrados de dos por dos
  y las piezas de tres por tres y cinco por cinco de DD con $F_0=0$.
  Un cruce de tres por tres cuesta 30, incluidos los propios de los
  índices de huecos. Hay a lo sumo tres en seis unidades de longitud.
  Los de cinco por cinco cuestan 46 y no hay propios en ese tamaño.
  Para dos y cuatro basta el área. El coste es a lo sumo quince por
  unidad de longitud.
* Si hay un grupo excepcional de pequeñas, su longitud total es a lo
  sumo dieciséis. Divida cada longitud en doses y a lo sumo un tres.
  En los cruces de esas partes use cuadrados de lados dos o tres
  como antes y la pieza $100,211$ en los cruces mixtos. Los propios
  solo corresponden a índices de dos o tres sin subdivisión. Como
  hay a lo sumo ocho partes en total, hay a lo sumo dieciséis cruces
  mixtos. El área no supera 256 y solo los cuadrados de lado tres
  aportan a $\psi_0$, con $-1$ cada uno. Hay a lo sumo cinco partes
  de tamaño tres y a lo sumo quince cuadrados de ese tamaño entre
  distintos y propios. El coste es menor que 640.
* Si se unieron sobrantes a un índice grande, no hay grupos de
  iguales. Fije la parte de los sobrantes como en el caso anterior,
  ahora con longitud total a lo sumo cinco. En su cruce con $l$
  se usa la regla siguiente, también útil más adelante.

**Rectángulo estrecho.** Si $2\le b\le5$ y $l\ge6$, dividimos $b$
en doses y a lo sumo un tres. Dividimos $l$ en seises y un resto
de tamaño $0,2,3,4,5$ o $7$. En los seises usamos cuadrados de dos
por dos o tres por tres según la parte de $b$. Para el resto lo
dividimos a su vez en doses y a lo sumo un tres, usando también
$100,211$ en los cruces mixtos. El rectángulo da
$$
                0\le F_0\le6,\qquad
                 -l/3-6\le\psi_0\le0 .                             \tag{8}
$$
En efecto hay hasta seis cruces con el resto. El coste no pasa
de $12l+126$. Esto completa también el cálculo en el tercer caso.

### Índices de tamaño uno

Si $j=0$ ya se trataron todos los índices. Si $j>0$, reúna los
$j$ cortes uno y el hueco aislado si lo hay, en total $z=j+\epsilon$
índices de longitud uno. Si hay hueco se pone el último de ellos.
Tenemos $z\ge2$. En efecto $j=1$ solo es posible con $g=1$, $G=0$,
$k=1$, $\delta\le1$. Con $\delta=0$ habría a lo sumo dos rectas
de masa al menos cinco y $K\le1$. Además si $\epsilon=1$, entonces
$z\le5$. En este caso el valor inicial de $G$ era a lo sumo dos y
menor que $g$, de modo que $k\le4$. Así $m_{\ge5}\le6$. Al menos
dos de sus cortes son de longitud al menos seis por $K\ge256$,
luego $g\le4$.

El interior de $a$ índices uno consecutivos de corte es el triángulo
de celdas con $x+y<a-1$ en coordenadas locales. Si el último es
hueco se añade $(a-1,0)$ y se marca. Estos interiores y sus
eventuales contactos tendrán coste total, incluida la franja estrecha
si la hay, a lo sumo $12W+460$, sin treses ni cuatros y con
$F_0\le j+15$.

**Si $2\le z\le5$.** Ponga el grupo primero de toda la lista.
Fije su franja de ancho $z$ y alto $W-z$ por (8). En el triángulo
marque la diagonal $x+y=z-2$ y también el origen si $z=5$. Antes
de contar contactos, el interior tiene $F_0\le9$ y $|\psi_0|\le5$,
incluyendo la posible marca de hueco. Los contactos solo pueden
acortar doses a unos en la fila superior de la franja. Hay a lo
sumo cinco, cada uno baja $F_0$ en uno y sube $\psi_0$ en dos.
El coste conjunto no excede $12W+126+11+21\cdot15$.

**Si $z\ge6$.** Ponga estos índices al final. Sean $z=6a+b$,
$0\le b<6$. El primer grupo tiene longitud $6+b$, los restantes
$a-1$ tienen longitud seis. Todos son cortes. En cada triángulo
de seis use las cinco marcas de suma cuatro y la marca $(1,1)$.
Las frecuencias de cero, uno y dos son $(6,6,3)$, dando
$F_0=6,\psi_0=-3$.

En el primer grupo se toma el triángulo de seis seguido del de $b$,
con el cruce intermedio de seis por $b$. En el segundo triángulo se
usa la regla del caso pequeño, con triángulo vacío para $b\le1$.
Si $b=1$, use tres dominós horizontales con marca derecha en el
cruce. Si $b\ge2$, use cuadrados de lados dos y tres según la
división de $b$ en doses y a lo sumo un tres. Así, antes de contactos,
$$
                F_0\le z+2,\qquad -3a-6\le\psi_0\le-3a .
$$
Cada triángulo de seis solo expone una marca en cada uno de los
bordes inferior e izquierdo. El triángulo restante expone hasta
cuatro incidencias de marca y los dominós hasta cuatro más. Solo
pueden acortarse doses a unos, a lo sumo $2a+8$ veces. En efecto,
los contactos con otras regiones se harán con piezas de edades a
lo sumo dos y ninguna de las marcas adicionales puede cambiar un
uno. Así $|\psi_0|\le z/2+16$ después de los contactos. El área
de los interiores es a lo sumo $5z/2+45$. En particular el coste
no pasa de $13z+381\le12W+460$ por (5).

Los cambios de edad acaban de cargarse al grupo que expone las
marcas, incluso si ocurren en una región vecina. En el §5
verificamos que esa región está siempre fijada antes de usar los
bloques de ajuste. Con esta convención queda (7). Además la suma
de los $F_0$ fijados, una vez contados los contactos, no pasa de
$j+31$. No necesitamos aquí una cota inferior para cada grupo.

## 5. Franjas

Quedan las franjas de ancho y alto al menos seis. De un ancho $l$
separe desde la izquierda múltiplos de doce dejando $x$ entre seis
y diecisiete a la derecha. De la altura separe desde abajo múltiplos
de doce dejando $y$ también entre seis y diecisiete arriba. Fije la
esquina superior derecha $x$ por $y$. El resto consiste en rectángulos
con una dimensión doce y la otra al menos seis. La otra dimensión
se parte en enteros de seis a once, formando bloques de doce por $n$
con $6\le n\le11$, hasta trasposición.

### Coste de las esquinas

Se puede fijar cada esquina con $F_0=0$, sin treses ni cuatros y
con coste a lo sumo $28x$. Si ambas dimensiones son pares se usan
cuadrados de dos por dos. Si una es doce basta la opción neutra
de doce por siete de DD, §4, y cuadrados ordinarios para la parte
par. En el resto divida cada dimensión según esta tabla.

| Longitud | 6 a 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|
| Partes | Sin partir | 5+5 | 5+6 | 6+6 | 5+8 | 6+8 | 7+8 | 8+8 | 8+9 |

En cada cruce use las piezas de DD, §4, para lados de cinco a
nueve, con cuadrados ordinarios para las dimensiones pares. Los
valores de $\psi_0$ por lados en ese orden son
$$
 \begin{pmatrix}
 -1&-2&-3& 0&-1\\
 -2& 0&-2& 0&-2\\
 -3&-2&-1& 0& 1\\
  0& 0& 0& 0& 0\\
 -1&-2& 1& 0&-1
 \end{pmatrix}.
$$
Por suma directa, para $x=6,\ldots,17$ los máximos de
$xy+21|\psi_0|$ sobre los doce valores de $y$ son respectivamente
$$
     144,\ 196,\ 136,\ 174,\ 276,\ 270,\
     204,\ 258,\ 280,\ 276,\ 272,\ 310 .
$$
Así el coste de todas las esquinas es a lo sumo $28W$.

### Contactos del §4

Solo hay que precisar los del caso $z\ge6$. En un grupo de tamaño
$t$ entre seis y once, las celdas inmediatamente inferiores al
interior están en la esquina fijada de su propia franja, cuando
ésta existe, porque $x=t$. Las de la izquierda están en la esquina
de la franja anterior, si existe. En efecto el alto de esa franja
es $t$ más un múltiplo de seis, por lo cual su resto $y$ vale $t$
o $t+6$. En estas esquinas no hay treses ni cuatros y solo se
producen los cambios ya contabilizados. Por el otro lado, una
sucesora externa de una celda de un triángulo o de un dominó
del §4, si pertenece a un bloque libre, tendrá edad positiva por
compatibilidad. El único posible cruce de piezas no compatibles
en un mismo grupo ocurre entre el triángulo y el rectángulo
complementario. En ese cruce también basta contar los cambios de
dos a uno ante marcas vecinas.

Llamemos $a_*,F_*,\psi_*$ a los parámetros conjuntos de las regiones
fijadas, con todos sus contactos. Un uno allí tiene una marca sucesora
en esas mismas regiones, porque los bordes entrantes de los bloques
libres son positivos. Cada marca aporta a lo sumo dos unos. Así por
(5), (7) y la estimación anterior,
$$
              0\le F_*\le F,\qquad a_*+21|\psi_*|\le55W+1100 .    \tag{9}
$$

## 6. Bloques de ajuste

Los bloques libres admitirán solo piezas compatibles. Describimos
el procedimiento tomando los bloques en cualquier orden y contando
el área gastada. Si fuese necesario se puede prolongar la lista con
bloques ficticios. La cuenta final asegurará que no se usan. Cada
bloque tiene a lo sumo 132 celdas y tiene opción neutra, con $F_0$
y $\psi_0$ nulos y sin treses ni cuatros. Se usan cuadrados ordinarios
y, si $n$ es impar, la opción neutra de doce por siete de DD.

**Cuatros.** Para cada $n$ tome $n=3a+2b$ con $a$ máximo y $a,b$
no negativos. En el bloque hay $4a$ cuadrados de lado tres y el
resto se cubre con cuadrados de lado dos. En cada uno de lado tres
se puede usar la pieza básica de DD o marcar solo la esquina superior
derecha, dando las filas $210,321,432$. En ambas opciones
$F_0=0,\psi_0=-1$. Solo la segunda tiene un cuatro y dos treses.
Así se consiguen los $G$ cuatros y $2G$ treses. Como $12n\le21(4a)$,
usando la capacidad completa excepto en el último bloque se gasta
a lo sumo $21G+132$ de área. El valor realizado de $\psi_0$ es
$-G-e$ con $0\le e\le11$.

**Treses y ajuste de $F$.** Faltan $P$ treses y $F-F_*$ unidades
de $F$. Cada barra de dos por tres de DD da un tres y $F_0=0$.
La variante $100,211$ da $F_0=1$ sin treses. Ambas tienen $\psi_0=0$.
No hay cuatros. Si la suma de los dos objetivos es impar pague
una unidad positiva de cualquiera de ellos con una pieza de doce
por seis o siete, según la paridad de $n$, completando con cuadrados
ordinarios. Para el tres use la opción con un tres de DD y para $F$
las opciones de DU, §4. Así $|\psi_0|\le2$ en ese bloque.

Se puede cubrir con barras todo un bloque, o realizar cualquier
cantidad par de barras desde cero hasta $2n$. Para $n$ par basta
dividir en tiras de dos por doce y usar en cada una cero, dos o
cuatro barras, completando con cuadrados ordinarios. Para $n$ impar
separe una tira de tres por doce. Allí se ponen seis barras o cuatro
cuadrados básicos de tres por tres de DD. En las demás tiras se
cubren todas las cantidades pares hasta $2(n-3)\ge8$, por lo que
ambas posibilidades juntas bastan. Llene hasta la capacidad salvo
en el último bloque. Además de la opción impar, solo en este último
puede haber coste en $\psi_0$, de valor absoluto a lo sumo cuatro.
Las barras admiten ambas variantes en cualquier proporción. El área
utilizada en este paso es a lo sumo
$$
                           6(P+F)+264 .
$$

**Ajuste de $\psi$.** Imagine llenos los bloques restantes con la
opción neutra. Como ya se tienen el área, $F$ y el número de treses,
la diferencia en $\psi=4T-A+2k'-2F$ es múltiplo de cuatro. En valor
absoluto falta a lo sumo
$$
                 |\psi+G|+|\psi_*|+11+2+4 .
$$
En cada bloque hay una corrección de $\pm4$ con las opciones de
doce por seis o siete de DD y cuadrados ordinarios. Para $n\ge8$
también tenemos $\pm8$, usando la tabla siguiente para ocho o nueve
columnas y agregando dos columnas de cuadrados ordinarios si hace
falta. Se leen las filas de arriba abajo y de izquierda a derecha.
Las piezas son compatibles, con $F_0=0$ y sin treses ni cuatros.
Esto se verifica por la regla local y el conteo de entradas.

~~~text
-8 10210210 21101101 10212212 21210210 21021101 10110212 21221210 21021021 10110110 21221221 10101010 21212121
+8 21021010 10110121 21101210 21011021 10110110 21101101 21011012 10110110 21101101 21011012 10110110 21221221
-8 210210210 101101101 211012212 210110210 101101101 212212212 210210210 101101101 212212212 210210210 101101101 212212212
+8 210210210 101101101 211011012 210110110 101101101 211011012 210110110 101101101 211012212 210110210 101101101 212212212
~~~

Al usar la corrección máxima indicada, la razón de área por unidad
de ajuste es a lo sumo 21 en todos los bloques. En el último puede
usarse una corrección menor, por lo que el área empleada no pasa de
$$
                    21(|\psi+G|+|\psi_*|+17)+132 .
$$
Las opciones de este paso conservan todas las demás cantidades
ajustadas.

### Suma de costes

Por (2), (3) y (5),
$$
 \begin{aligned}
   21G+6(P+F)&\le12G+6k+3\delta+3+6F\\
             &\le12G+6K+12F+9\le42W+9 .
 \end{aligned}
$$
Así el área total necesaria, incluidas las regiones fijadas, no supera
$$
 \begin{aligned}
   a_*+21|\psi_*|+21G+6(P+F)
        +21(|\psi+G|+17)+528
        &\le118W+2015\\
        &\le128W\le H\le A
 \end{aligned}
$$
por (6), (9) y $W\ge K\ge256$. El procedimiento termina dentro del
tablero, y bastan las opciones neutras en el sobrante. Esto prueba
el teorema. $\square$

## 7. Controles auxiliares

El [programa](control_dos_diagonales_sin_triples.py) se ejecuta con
Python 3 y las aserciones activas en la carpeta de esta nota y de
DD. Se admite como argumento la ruta al texto de DD. El
[registro](dos_diagonales_sin_triples.log) comprueba las piezas,
los costes de las 144 esquinas y las opciones de los seis anchos
de bloque. También se recalcularon las edades en 322 tableros
reducidos, con un corte ordinario y de seis a 51 cortes uno.
Se colocaron piezas con cuatros para probar los contactos.
En 334 167 celdas hubo 49 acortamientos fuera de los triángulos,
todos de dos a uno en zonas fijas. Hay además 68 905 ensayos de
las cotas numéricas sin exigir que los parámetros provengan de
una geometría. No intervienen en la prueba.
