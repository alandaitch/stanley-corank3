# Tres caídas, una recta larga y exteriores de peso dos

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

**Teorema candidato.** Sea $N$ de rango tres sin lazos. Los puntos
de su simplificación se ponderan por las multiplicidades de sus
clases paralelas, que suponemos de uno a tres. Sean $h$ el vector
del complejo de independencia de $N^*$ y $r$ su rango. Para cada
recta $L$ de la simplificación, incluidas las de dos puntos, sea
$w_L$ la suma de sus pesos. Tome una recta $A_0$ de masa máxima.
Ponga
$$
 \begin{gathered}
 W=r-2,\quad c_L=(w_L-5)_+,\quad B=c_{A_0},\quad K=W-B,\\
 H=h_{r-3},\quad k=H-h_{r-2},\quad V=\#\{L:w_L=4\}.
 \end{gathered}
$$
Suponga que todos los puntos exteriores a $A_0$ tienen peso dos y
que
$$
 \begin{gathered}
 K\ge12,\qquad W\ge10^{12}K^4,\qquad H\ge h_{r-4},\\
               0<k<10^6K^2,\qquad V\ge H/16 .
 \end{gathered}                                                    \tag{1}
$$
Entonces $h$ es una O-sucesión pura.

Si $u$ es la cantidad de unitarios y $t$ la de triples, el caso
$t=0$ y $u\le2$ se obtiene de
[Tres colas](TRES_COLAS.md), asistido por cómputo, con peso común
dos. Para todo lo demás damos un argumento a mano. Bajo (1), $B>0$,
$A_0$ tiene masa $B+5$ y los exteriores son $K/2$ puntos.

Usaremos [Mezclas](MEZCLAS_EN_RECTAS_LARGAS.md), ME,
[Reserva](RESERVA_DE_EDADES.md), RE,
[Dos diagonales](DOS_DIAGONALES_Y_EDAD_CUATRO.md), DD, y
[Diagonales con unitarios](DIAGONALES_CON_UNITARIOS.md), DU.
Como en [Dos diagonales sin triples](DOS_DIAGONALES_SIN_TRIPLES.md)
conviene controlar una combinación de edades que se anula en los
dominós. Aquí la paridad de los cortes permite cubrir la parte
superior con un gasto de a lo sumo dos treses si hay triples, y sin
treses si no los hay.

## 2. Cantidades

Llamamos cortes a los $c_L>0$. Fuera de $A_0$ cada recta pasa por
a lo sumo un punto de $A_0$. En particular ninguna recta de masa
cuatro tiene un triple. Ponemos como en ME, §1,
$$
 \begin{gathered}
 T=h_r,\quad J=h_{r-1}-T,\quad C=h_{r-2}-h_{r-1},\quad F=2T-J,\\
 \delta=H-h_{r-4}=W-\sum c_L,\qquad
 k=\#\{L:w_L\ge5\}-1-\delta,\quad H\ge WK/2,\\
 \tau=[t=0],\qquad D_+=\#\{L:c_L>0,\ L\text{ sin triples}\},\\
 L_0=\#\{L:w_L=3\}+\#\{L:w_L=5,\ L\text{ sin triples}\},\qquad X=F-L_0 .
 \end{gathered}
$$
En efecto todos los triples están en $A_0$, lo que da el valor de
$\tau$. Como $F$ es el número de incidencias unitarias menos $u$,
cuenta las rectas por un unitario distintas de $A_0$. De ellas $L_0$
cuenta las que tienen uno o dos exteriores. Cada una de las restantes
tiene corte al menos dos, por lo que
$$
      0\le X\le K/2,\qquad D_+\le K+1,\qquad
      0\le g+\delta\le K,\qquad g=\#\{L:c_L=1\}.
$$
Cada corte impar distinto de $B$ pertenece a una recta sin
unitarios ni triples, pues su masa es par.

### Objetivos del tablero

Omitimos $G$ de los $g$ cortes uno y conservamos $j=g-G$.
Ponemos
$$
 \epsilon=[\delta+G=1],\qquad 2p+3q=\delta+G-\epsilon,
 \qquad p\ge0,\quad q\in\{0,1\},\qquad k'=k+p+2q .
$$
En el triángulo $x,y\ge0$, $x+y<W$ de celdas enteras se sitúan
los cortes usados en intervalos disjuntos. El intervalo $[a,a+c)$
de un corte deja las columnas a altura $W-a-c$. Se añaden índices
para los huecos, en $p$ parejas y $q$ ternas elevadas a la altura
de la primera columna de cada una, más el posible hueco aislado,
sin cambio de altura. Se pone $B$ al final de la lista, de modo
que queda un tablero de ancho $K$.

La edad es el número mínimo de pasos arriba o a la derecha hasta
una marca. Por DD, §2 y DU, §3, el área y las frecuencias suficientes
de edades de cero a cuatro son
$$
                 A=H+G+p+3q,\qquad (T,J,C+q,k',G).
$$
En efecto, las marcas $(x,y)$ dan maximales $(x,y,r-x-y)$. Al
contar divisores de grado $r-i$ se toman las edades hasta $i$ en
$x+y\le r-i$. Se descuentan $q$ celdas en grado $r-2$ y $p+3q$
en grado $r-3$. En grados menores las celdas añadidas quedan fuera.

Sean $F_0=2b_0-b_1$ y $\psi_0=2b_1-a+2b_3$ en una pieza de área
$a$ con frecuencias $b_i$. Además del área basta controlar los
treses, los cuatros y los parámetros aditivos $F$ y
$\psi=2J-A+2k'$. Por RE, (2), con $s=0$ y $F=L_0+X$, tenemos
$$
 \begin{aligned}
 2\psi&=-X+D_+-\tau-G-q-\epsilon,\\
 A-2F&=6k'+4V-3X/2+\alpha,\qquad
 2\alpha=3(D_+-\tau-G-q)+5\epsilon .
 \end{aligned}
$$
La sustitución sigue siendo válida con omisión parcial porque solo
usa $2p+3q=\delta+G-\epsilon$ y las identidades de ME, §1.
En particular
$$
                     |\psi|\le2K,\qquad A-2F\ge H/4-12K .          \tag{2}
$$

## 3. Elección de $G$

Necesitamos $j$ par y
$$
                  P=k'-2G=k+(\delta-3G+q-\epsilon)/2\ge0 .
$$

**Con triples.** Tomamos $G=g$, de modo que $j=0$. Entre las rectas
distintas de $A_0$, sean $F_3$ las de un triple y $D_0$ las de masa
al menos cinco sin triple. Sea $R_*$ la suma de los cortes de $D_0$
de tamaño al menos dos. Cada recta contada en $F_3$ lleva masa
exterior $2+c_L$. Cada triple ve masa exterior $K$ en sus rectas.
Como la suma de los cortes distintos de $B$ es $K-\delta$, resulta
$$
  2F_3=(t-1)K+\delta+g+R_*,\qquad k=F_3+D_0-\delta ,
$$
y por tanto
$$
          P=(t-1)K/2+R_*/2+D_0-g+(q-\epsilon)/2 .
$$
Como $D_0\ge g$ y $P$ es entero, esto da $P\ge0$. Si hay algún
corte impar distinto de $B$ de tamaño al menos tres, entonces
$D_0\ge g+1$, $R_*\ge3$ y $P\ge2$.

**Sin triples.** Tenemos $u\ge3$. Elegimos el mayor $G\le g$
no negativo con $3G\le2k+\delta$ y $G\equiv g\pmod2$.
Si no existiera, $g$ sería impar, $k=1$ y $\delta=0$. Habría
solo una recta de masa al menos cinco distinta de $A_0$, con corte
uno, contradiciendo $K\ge12$. La elección da $P\ge0$ por integridad.
Como $k\ge g-\delta$,
$$
                      j\le(g+\delta)/3+2 .
$$
Cada unitario ve masa exterior $K$ y en cada una de sus rectas
distintas de $A_0$ ve a lo sumo $4+c_L$. En estas rectas no hay
cortes uno y ninguna se cuenta dos veces. Entonces
$$
           4F\ge uK-(K-\delta-g)\ge2K+\delta+g .
$$
En consecuencia $F-j\ge K/2-(g+\delta)/12-2\ge2$.

## 4. La parte superior

Sea $B_0$ múltiplo de doce con $12\le R=B-B_0\le23$. Apartamos el
rectángulo inferior de ancho $K$ y alto $B_0$. La parte superior
tiene área $E\le K(K+25)\le4K^2$. Cubriremos esta parte con
frecuencias $b_i$ y parámetros $F_*,\psi_*$ tales que
$$
       b_4=0,\qquad b_3\le P,\qquad 0\le F_*\le F,
       \qquad |\psi_*|\le3E .                                      \tag{3}
$$

Llamamos compatibles a las piezas de edades realizadas por sus
propias marcas, de bordes izquierdo e inferior positivos y bordes
derecho y superior con edades a lo sumo dos. Pueden trasponerse y
unirse sin cambiar edades, por la regla de uno más el mínimo de las
edades sucesoras en cada celda no marcada. Usamos los cuadrados de
lados dos y tres y las piezas para lados de cinco a nueve de DD, §4.
Todas son compatibles, con $F_0=0$ y sin treses ni cuatros. De este
modo se cubren también rectángulos con ambos lados al menos cinco,
pues toda longitud desde cinco es suma de longitudes de cinco a
nueve.

Cubra primero el rectángulo de $K$ por $R-6$ que está justo encima
del apartado. Quedan seis filas completas y las prolongaciones
dadas por los índices anteriores a $B$. El ancho de un índice es
su longitud y el alto restante de cada una de sus columnas es seis
más la suma de longitudes posteriores antes de $B$, añadiendo su
propia longitud si corresponde a huecos.

Elija el siguiente orden antes de $B$.

1. Parejas de huecos y cortes pares.
2. Los $j$ cortes uno conservados, por parejas.
3. Los demás cortes impares en orden creciente, seguidos del índice
   impar de huecos si existe, de longitud $d=3$ o $d=1$.

La tercera lista tiene longitud par en número de índices por
paridad de $K$. Agrupamos también sus índices de dos en dos.
Los índices de la primera lista tienen ancho y alto pares, así
que se cubren con cuadrados de lado dos.

En cada pareja de cortes impares $a,b$ hay una base común de
ancho $a+b$ y alto par. Use cuadrados de lado dos. Encima de las
primeras $a$ columnas queda un rectángulo de $a$ por $b$.

* Si $a=b=1$, marque la única celda.
* Si $a=b=3$ o $a,b\ge5$, use las piezas compatibles anteriores.
* Si $a=3$ y $b\ge5$, divida $b$ en treses y a lo sumo dos doses.
  Se usan cuadrados de lado tres y se necesitan a lo sumo dos
  barras de dos por tres. Hay a lo sumo una pareja de este tipo.

Si la última pareja lleva un índice de huecos, el corte anterior
$a$ tiene longitud al menos tres. Ambas alturas son $6+d$. Si
$a+d\ge6$, las piezas compatibles anteriores bastan. Solo queda
$a=3$, $d=1$, un rectángulo de cuatro por siete. Se usan dos
barras de dos por tres y cuadrados de lado dos. En este caso no hay
pareja de tres con corte mayor porque $a$ es el último corte impar
antes de los huecos. En total se necesitan a lo sumo dos barras.

**Elección de barras y contactos.** Con triples usamos las barras
de DD de filas $210,321$, de arriba abajo, con $F_0=0$ y un tres.
Cuando se requieren barras tenemos $P\ge2$ por el §3. Además no
hay marcas solas en este caso. Sin triples usamos las barras de
filas $100,211$, con $F_0=1$ y ningún tres. Ambas variantes son
compatibles. Las $j/2$ marcas solas aportan a lo sumo $j$ en total
a $F_*$. Solo pueden provocar cambios de dos a uno en celdas
contiguas, sin propagación porque no hay treses y toda celda de
edad dos ya tenía una sucesora de edad uno. En particular $F_*$
no aumenta. Cada uno en la parte superior cuenta con una marca
sucesora allí, y cada marca paga a lo sumo dos unos. Por tanto
$0\le F_*\le j+2\le F$ en el caso sin triples. Esto prueba (3).

## 5. El rectángulo inferior

Desde abajo use $\lfloor(F-F_*)/(6K)\rfloor$ bandas completas de
doce filas llenas de dominós verticales con la marca arriba. Cada
dominó aporta una unidad a $F$, nada a $\psi$ y ningún tres ni
cuatro. Las edades no cambian pues las celdas positivas tienen edad
uno. En total se emplea área a lo sumo $2F$. Por (2) queda libre
un rectángulo de ancho $K$ y alto múltiplo de doce con área al menos
$$
           H/4-12K-4K^2\ge WK/8-12K-4K^2>132\cdot10^7K^2 .
$$
Faltan $f<6K$ unidades de $F$.

Divida el ancho en seises y a lo sumo dos doses. Los doses se
cubren con cuadrados ordinarios. Quedan más de $10^7K^2$ bloques
de doce por seis, pues cada banda de doce filas tiene al menos un
bloque y su área no excede 132 veces el número de bloques.
Usamos las piezas compatibles de DD, §4 y DU, §4. Sus datos son
$$
\begin{array}{c|rrrrrr}
 b_4&1&0&0&0&0&0\\
 b_3&2&1&0&0&0&0\\
 F_0&0&0&1&0&0&0\\
 \psi_0&0&2&2&-4&0&4
\end{array}
$$
Las usamos en $G$, $P-b_3^*$ y $f$ bloques para las tres primeras
opciones, donde $b_3^*$ cuenta los treses de (3). Si el resto se
llena con la opción nula, ya se tienen los treses, los cuatros y
$F$. Este paso gasta a lo sumo $G+P+f<2\cdot10^6K^2$ bloques por
(1) y $k'\le k+K+2$. La diferencia en $\psi$ es múltiplo de cuatro
por $\psi=4T-A+2k'-2F$ y, en valor absoluto, no supera
$$
               2K+3E+2P+2f<5\cdot10^6K^2 .
$$
Basta usar las opciones de corrección $\pm4$ en parte de los bloques
restantes. Por compatibilidad las edades se conservan en todas las
uniones. El histograma obtenido es el del §2 y esto prueba el
teorema. $\square$

## 6. Control auxiliar

El [programa](control_exteriores_dobles_y_rectas_largas.py), para
Python 3 con aserciones activas, usa las tablas de DD y DU. Ejecutado
junto a los textos, produce el [registro](exteriores_dobles_y_rectas_largas.log).
Se permiten como argumento la carpeta de DD y DU y como alternativa
la ejecución sin argumentos en la carpeta común.

Se ensayaron 1724 geometrías de seis a quince exteriores, 480 sin
triples y 1244 con triples. Se generan rectas con dos o más exteriores
sin repetir sus parejas, juntándolas opcionalmente con puntos
distintos de la recta larga. Se entienden añadidas como rectas las
parejas aún no cubiertas. El programa reconstruye las edades desde
las marcas en la parte superior, en total 977396 celdas, y comprueba
el histograma completo por multiplicidades de bloques. Hay 20 casos
con cortes uno conservados y 19 que usan las dos barras con treses.
El control es adicional a la demostración.
