# Dos diagonales con unitarios, dobles y triples

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado y reducciones

**Teorema candidato.** Sea $N$ de rango tres sin lazos con $u$ puntos de
peso uno, $b$ de peso dos, $t\ge1$ de peso tres y ninguno de otro peso en
la simplificación. El peso es la multiplicidad de una clase paralela.
Sean $r=u+2b+3t-3$ y $h$ el vector del complejo de independencia de $N^*$.
Para cada recta $L$ sea $w_L$ la suma de sus pesos. Ponga
$$
      W=r-2,\qquad c_L=(w_L-5)_+,\qquad B=\max c_L,\qquad K=W-B.
$$
Si
$$
         h_{r-3}\ge h_{r-4},\qquad K\ge30000(t+1),
$$
entonces $h$ es una O-sucesión pura. No se exige un mínimo de unitarios.

El umbral es suficiente, sin pretensión de ser óptimo. Usamos
[Muchos unitarios con triples](MUCHOS_UNITARIOS_CON_TRIPLES.md), MU, y
[Dos diagonales nuevas y una edad cuatro](DOS_DIAGONALES_Y_EDAD_CUATRO.md),
DD. Por los resultados asistidos por cómputo de
[Dos caídas](DOS_CAIDAS_EN_CORRANGO_TRES.md) y [Tres colas](TRES_COLAS.md)
suponemos $k=h_{r-3}-h_{r-2}>0$ y, si $t=1$, también $u\ge1$.
En efecto con un solo triple y los demás pesos dos basta distinguir
el triple y cualquier otro punto.

Tomamos la notación de MU, §§1 y 2. Así $h_L$ cuenta los triples
en la recta, $m_j$ las rectas de masa $j$, $m_{\ge j}$ las de masa
al menos $j$ y $F_i$ suma el número de rectas por punto menos uno
sobre los puntos de peso $i$. Se cuentan todas las rectas, incluidas
las de dos puntos. Tenemos
$$
 \begin{gathered}
 \delta=W-\sum c_L=h_{r-3}-h_{r-4}\ge0,\qquad H=h_{r-3}\ge WK/2,\\
 C=h_{r-2}-h_{r-1},\quad J=h_{r-1}-h_r,\quad T=h_r,\quad F=F_1=2T-J,\\
 k=m_{\ge5}-1-\delta,\quad M=J-2C+k=m_3-F_3,\quad
 \tau=1-t+\sum_L(h_L-1)_+,\qquad 0\le\tau\le K.                  \tag{1}
 \end{gathered}
$$

Si $F\ge W+K$ sirve MU, §3, sin la hipótesis sobre $u$ de ese apartado.
En detalle, las cotas (3) de MU se deducen sin esa hipótesis, incluso
cuando $u=0$. Las cotas para $Y=(t+1)W$ usan solo $K\ge1000(t+1)$,
$W\ge K$. Para la parte $C<19p$ de ese argumento se necesita
$\tau\le C/1000$ y, si $C<100$, que $t=1$ y $R\ge1$ con la notación
de MU. En efecto si los triples tienen rango tres, por MU, (4),
$$
 C\ge e(u+2b-1),\qquad \tau\le e(t-1)
$$
con $e\ge1$, y $u+2b=W+5-3t$. Si están en una recta y $t\ge2$
se tiene $\tau=0$ y $C\ge K$. Si $t=1$, entonces $\tau=0$ y
$C\ge2k>0$ implica $R\ge1$ por MU, §2. Esto cubre todos los usos
de la cota de unitarios en MU, §3.

En adelante
$$
                     F<W+K\le2W .                                    \tag{2}
$$

## 2. Elegir cuántos cortes de tamaño uno se conservan

Sean $g$ la cantidad de cortes $c_L=1$, $g_0$ la de estos sin
triples, $g_1=g-g_0$, $D_0$ la cantidad de rectas sin triples de
masa al menos cinco y $s$ la de rectas de masa cuatro con triple.
Por incidencia en los triples y por (1),
$$
 \begin{aligned}
   2F_3&=tW+s-\sum h_L c_L,\qquad
   k=F_3-\tau+D_0-s-\delta,\\
   g&\le K+1,\qquad g_0\le D_0\le K+1+F+u,\qquad
   g_1\le\binom t2+tu,\qquad s\le tu.                              \tag{3}
 \end{aligned}
$$
En efecto la masa de los otros puntos en una recta por un triple
vale $2+c_L-[w_L=4]$. Además $F_3$ es la cantidad de rectas con
triples más $\tau-1$. Hay a lo sumo $K+1$ cortes positivos y toda
recta de masa cinco sin triples contiene un unitario. Un corte uno
con un solo triple también contiene un unitario.

Conservaremos $j$ cortes de tamaño uno, $0\le j\le g$, y omitiremos
$G=g-j$. Sea
$$
 \epsilon=[\delta+G=1],\qquad
 2p+3q=\delta+G-\epsilon,\quad q\in\{0,1\},\quad p\ge0,\qquad
 k'=k+p+2q .
$$
La cantidad de treses que podremos usar después de colocar $G$
piezas con dos treses cada una será
$$
 P_j=k'-2G=k+(\delta-3G+q-\epsilon)/2 .
$$

**Muchos unitarios.** Si $u\ge100$, tomamos el caso especial con
$j=g$, de modo que $P_j=k'>0$. En tal caso $F\ge23K$. En efecto,
si $i$ es el máximo de unitarios por recta, se tiene
$4F\ge(u-i)W$ por MU, (3), de modo que $u-i\le7$ por (2).
Una recta con $i\ge93$ unitarios tiene masa exterior $K_A\ge K$.
Para los unitarios de esa recta, sobre las demás rectas incidentes,
la masa exterior por incidencia es a lo sumo cuatro más el corte.
La suma de los cortes distintos del elegido no supera $K_A$ y cada
uno toca a lo sumo un unitario de la recta elegida. Así
$4F\ge(i-1)K_A\ge92K$.

**Caso ordinario.** Para $u<100$, si $P_0\ge500$ dejamos $j=0$.
Esto siempre ocurre para $u<100$ y $t\ge2$. En efecto, como en DD, §3, a lo sumo una recta
tiene más de $(t+1)/2$ triples. Por (3)
$$
 \begin{aligned}
  2F_3&\ge (t-1)K/2+(t+1)(\delta+g_0)/2+s,\\
  P_0&\ge (t-1)(K+\delta+g_0)/4-\tau-3g_1/2-s/2-1/2\ge0{,}24K .
 \end{aligned}
$$
Para la última cota use $\tau\le\binom t2$, (3),
$u<100$ y $K\ge30000(t+1)$.

**Caso especial con pocos unitarios.** Suponga $u<100$ y $P_0<500$.
Entonces $t=1$ y $1\le u<100$.
Sea $R_*$ la suma de los cortes de tamaño al menos dos sin el triple.
Por (3), $2F_3=\delta+g_0+R_*+s$ y $g_1+s\le u$ porque cada una
de esas rectas contiene un unitario. Luego
$$
           P_0\ge R_*/2-3u/2-1/2,\qquad R_*\le1001+3u .
$$
Para un unitario $x$ con $f_x$ rectas incidentes,
$4(f_x-1)\ge W-\sum_{L\ni x}c_L$ por MU, §2. Por $x$ pasa una sola
recta con el triple, y todo corte uno sin triple por $x$ contiene
otro unitario. Por tanto
$$
       4F\ge W-B-R_*-(u-1)\ge K-1000-4u.                             \tag{4}
$$
Elija $j=\min(g,u+2)\le101$. Si $j=g$ se tiene $P_j=k'>0$.
Si $j<g$, entonces $P_j\ge P_0+3j/2-1>0$.

## 3. Tablero y objetivos

Use el cambio de tablero de DD, §2, omitiendo solo los $G$ cortes
elegidos. Así en el triángulo $x,y\ge0$, $x+y<W$ se ponen sobre
intervalos disjuntos los cortes de tamaño al menos dos y los $j$
de tamaño uno conservados. Un corte $c$ en $[a,a+c)$ deja sus
columnas con altura $W-a-c$. Entre los $\delta+G$ huecos se forman
$p$ parejas y $q$ ternas. En cada pareja o terna de inicio $a$ se
extienden todas las columnas a altura $W-a$. Cada una gana una o
tres celdas respectivamente. Si $\epsilon=1$ el único hueco conserva
su altura original.

Como en DD, §2, el área nueva y las frecuencias requeridas de las
edades de cero a cuatro son
$$
       A=H+G+p+3q,\qquad (T,J,C+q,k',G).                            \tag{5}
$$
Las edades miden pasos a una marca subiendo o yendo a la derecha.
Las marcas $(x,y)$ dan maximales $(x,y,r-x-y)$. En grado $r-i$
tomamos las celdas de edad a lo sumo $i$ y suma de coordenadas
a lo sumo $r-i$. En la diagonal de suma $W+1$ solo puede haber una
marca, en la de suma $W$ las edades son a lo sumo uno. Se descuentan
$q$ celdas en grado $r-2$ y $p+3q$ en grado $r-3$. Desde $r-4$ hacia
abajo las celdas recuperadas al omitir cortes y las ganadas por
extensión quedan fuera. Dan los grados pedidos por DD, §2.

En una pieza con $A_0$ celdas, $T_0$ marcas, $J_0$ unos y $k_0$
treses usamos
$$
           F_0=2T_0-J_0,\qquad \xi_0=4T_0-A_0+2k_0 .
$$
Son aditivos si contamos las edades finales. Basta ajustar los
cuatros, los treses, $F$ y $\xi=4T-A+2k'$. Por (1), (3) y (5),
$$
 \begin{aligned}
  2\xi &= m_3+D_0-\tau-s-G-q-\epsilon+3F,\\
  |\xi|&\le15(t+1)W,\qquad k'\le(t+8)W.                             \tag{6}
 \end{aligned}
$$
Basta usar $m_3\le F+1$ por MU, (3), $D_0\le5W$, $s\le t(W+2)$,
$F_3\le t(W+3)$ y $p+2q\le W$.

## 4. Piezas y división

Todas las piezas de DD, §4, tienen $F_0=0$, ningún cero en los
bordes inferior e izquierdo y edades a lo sumo dos en los bordes
superior y derecho. Agregamos dos piezas con esos mismos bordes,
$F_0=1$, sin treses ni cuatros y $\xi_0=4,0$ respectivamente.
Estas son sus filas de arriba abajo.

~~~text
12x6 210210 101101 211012 210110 101101 211012 210110 101210 211021 210110 101101 212212
12x7 1010210 2121101 2101012 1012110 2110101 2101012 1012110 2122101 1010212 2121210 1010101 2121212
~~~

La comprobación consiste en tomar uno más el mínimo de las edades
sucesoras en cada celda sin marca y contar las entradas. Se obtuvieron
agregando una marca a piezas de DD. Como en DD estas piezas y las
anteriores, admitiendo trasposición, conservan sus edades al unirse.
En el caso especial habrá también celdas sueltas marcadas, cuyo
efecto trataremos en el §5.

### Agrupar longitudes

La lista ordinaria tiene primero las $p$ parejas y la posible terna
de huecos, luego los cortes de tamaño al menos dos en orden creciente.
Cada índice de longitud $l$ da un ancho y un alto iguales a $l$.
En el caso ordinario con $\epsilon=1$ se pone el hueco tras el primer
corte y se aumenta en uno el primer ancho y el segundo alto. Hay al
menos dos cortes por $K\ge60000$ y $j=0$. En el caso especial,
las $j$ longitudes de uno y, si $\epsilon=1$, un hueco de longitud
uno forman una lista aparte de longitud total $z=j+\epsilon$. En el
caso ordinario $z=0$. La posición de esta lista se precisa abajo.

Se leen los anchos desde la izquierda y los altos desde arriba.
El tablero consta de los cruces del ancho de cada índice con el
alto de cada índice posterior, más los cruces de cada grupo de
huecos consigo mismo, incluyendo el hueco suelto si figura en la
lista aparte. Esto se ve comparando las alturas de las columnas
con las sumas de los altos posteriores, como en DD, §2.

Agrupe la lista ordinaria antes de los posibles aumentos de uno.
Entre las longitudes de dos a cinco cierre cada grupo tan pronto
llegue a suma seis. Cada longitud de seis en adelante forma grupo
propio. El resto de suma menor que seis entre las pequeñas se junta
al último grupo de pequeñas, si lo hay, y en su defecto a la primera
longitud grande. Cada grupo tiene ambos totales al menos seis. Si $z\le5$, hay al menos dos grupos, porque
descontados $z$ y el posible hueco suelto la longitud ordinaria
supera catorce y la longitud fuera de un corte máximo supera cinco.
Si $z\ge6$ y toda la lista ordinaria tiene longitud menor que seis,
guardamos esa parte inicial para el primer grupo de unos.

### Interior de los grupos ordinarios

Un corte único no tiene cruces internos. Para los grupos de
longitudes pequeñas todas iguales, sin aumentos de uno ni restos
añadidos, cada cruce interno es un cuadrado de lado dos, tres,
cuatro o cinco. Se cubre sin treses ni cuatros por DD, §4.
Su área total por grupo es a lo sumo diez veces la suma de sus
longitudes.

Hay a lo sumo ocho grupos excepcionales. En efecto en la parte
pequeña de la lista hay a lo sumo cinco cambios de longitud
(los tramos posibles son $2,3,2,3,4,5$), a lo sumo dos grupos
con aumentos de uno y uno con resto añadido. Los que solo usan
longitudes pequeñas tienen área interna a lo sumo $16^2$ cada uno.
Si se juntó un resto a una longitud grande de alto $l$, los anchos
anteriores en el grupo suman a lo sumo seis. Para sus cruces con $l$
divida esos anchos en doses y treses y cubra franjas de seis filas por
cuadrados de lado dos o tres. Deje de dos a siete filas. Queda en
ese grupo un área a lo sumo $36+42$.

En las áreas pequeñas excepcionales ($16^2$ por grupo o $36+42$
en el último supuesto) se procede así.

* En el caso ordinario se subdividen todos los lados en doses y
  treses, usando los cuadrados y las barras de DD, §4. Aparece
  a lo sumo un tres cada seis celdas, menos de 500 en total.
* En el caso especial se marca cada celda de esas áreas.

### Longitudes de uno y cruces restantes

Si $z\ge6$, ponga la lista aparte al final en grupos de seis,
agregando el resto al último. Se marcan todos los cruces internos
de esos grupos, a lo sumo $5z+1$ celdas, pues un grupo de $a\le11$
unos tiene $\binom a2\le5a$ celdas más el posible hueco suelto.
Si se guardó una parte inicial de longitud menor que seis, únala al
primer grupo de unos y marque también sus cruces internos y con ese
grupo. Se agregan a lo sumo $16^2$ marcas.
Ahora, tanto si $z\ge6$ como si $z=0$, los cruces de cada grupo
con todos los posteriores forman un rectángulo de ambos lados
al menos seis, salvo para el grupo final donde son vacíos.

Si $1\le z\le5$, coloque la lista aparte tras el primer grupo
ordinario. Sea $X$ el ancho de ese primer grupo y $Y$ la suma de
altos de los demás grupos ordinarios. Los cruces a partir del
primer grupo y de la lista aparte, incluidos los internos de
esta lista, son un rectángulo de ancho $X$ y alto $Y+z$ junto a
uno de ancho $z$ y alto $Y$ alineado abajo a su derecha, y la
parte interna de la lista justo encima de este último. Elija
$a,b$ entre seis y once con $X-a,Y-b$ nulos o al menos seis.
Retire el rectángulo de ancho $X-a$ y alto $Y+z$ a la izquierda,
luego el de ancho $a+z$ y alto $Y-b$ abajo, omitiendo los vacíos.
Lo que queda cabe en $16\times16$ y se marca íntegramente.
Los cruces entre los demás grupos ordinarios se reúnen como antes.
En todos los casos hay a lo sumo $W/6+2$ rectángulos entre grupos.
El área total $E_0$ de las celdas marcadas aparte cumple
$$
                 E_0\le8\cdot16^2+78+5z+1+16^2\le5z+2400.            \tag{7}
$$

### Franjas de doce

En los rectángulos entre grupos aplicamos DD, §5. Retire franjas
de doce filas y luego de doce columnas dejando ambos lados entre
seis y diecisiete. El residuo de cada rectángulo se cubre sin
treses ni cuatros y tiene área a lo sumo $17^2$. En cada franja
de doce por $n$, $n\ge6$, se toma un siete inicial si $n$ es impar
y el resto se descompone en seises y hasta dos doses. Por lo tanto
se obtiene al menos una pieza de doce por seis o siete por cada
132 celdas de franjas en promedio. Las piezas de doce por dos
se cubren con cuadrados de lado dos.

El área fuera de las franjas no pasa de $100W$. En efecto basta
sumar $10W$ por los grupos de pequeñas, $6W$ por las franjas de
seis filas en el grupo con longitud grande, $5z+2400$ por
todas las excepciones pequeñas y longitudes de uno, y $17^2(W/6+2)$
por los residuos. Aquí $z\le K+2$.

## 5. Ajustar las frecuencias

Demos inicialmente a cada pieza de doce por seis o siete la opción
de DD, §4, sin treses ni cuatros y con $\xi_0=0$. En el caso especial
las $E_0$ marcas sueltas pueden acortar distancias en las piezas.
Solo pueden cambiar un dos a un uno en una celda inmediatamente
a la izquierda o debajo de una marca suelta. En efecto inicialmente
no hay treses ni cuatros en este caso, y una marca nueva a distancia
dos o más no mejora la edad interna. Una marca de otra pieza tampoco
puede hacerlo por las condiciones de borde. Fijemos las piezas de
doce por seis o siete que tengan alguna de esas celdas vecinas,
aunque no haya cambio. Se fijan a lo sumo $2E_0$. En las demás
podremos cambiar la opción. Ninguna edad de otra pieza depende
de ese cambio, porque sus sucesoras externas en la pieza cambiada
siguen teniendo edad positiva. En la pieza cambiada las edades
superior y derecha son a lo sumo dos y las sucesoras externas
son positivas si existen. Esto conserva sus propias edades.

Sean $F_*,k_*,\xi_*$ los totales iniciales. Tenemos
$$
      0\le F_*\le 2E_0\le F,\qquad k_*\le P_j,\qquad
                    |\xi_*|\le500W .                               \tag{8}
$$
En efecto ninguna marca da más de dos unos, y solo las marcas
sueltas aportan a $F_*$ antes de descontar los posibles unos nuevos.
En el caso ordinario $E_0=0$ y $k_*<500$. En el especial $k_*=0$
y, si $u<100$, se tiene $z\le102$, $E_0\le2910$ y sirve (4).
Si $u\ge100$, basta $2E_0\le10K+4820\le23K$.
Para $\xi_*$ basta la cota de $100W$ fuera de las
franjas, pues dentro de ellas $\xi_0=0$ incluso con los cambios
de dos a uno.

Por (1), (5) y (7) disponemos de al menos
$$
            (A-100W)/132-2E_0\ge KW/300
$$
piezas libres de doce por seis o siete. Use piezas distintas en
los siguientes pasos.

1. En $G$ piezas use un cuatro y dos treses con $\xi_0=0$.
2. En $P_j-k_*$ piezas use un tres sin cuatros con $\xi_0=2$.
3. En $F-F_*$ piezas use las opciones nuevas del §4.

Quedan resueltos los cuatros, los treses y $F$. El error en $\xi$
es múltiplo de cuatro porque ya coinciden el área y la cantidad
de treses. Se corrige con las opciones de DD, §4, sin treses ni
cuatros y con $\xi_0=\pm4$. Hay piezas suficientes, pues el total
de los cuatro pasos se acota por
$$
   G+k'+F+(|\xi|+500W+2k'+4F)/4
      \le90(t+1)W < KW/300
$$
por (2), (6) y el umbral de $K$. Las piezas libres restantes
conservan su opción inicial. El §3 da la conclusión.

## 6. Control auxiliar

[Programa](control_diagonales_con_unitarios.py) y
[registro](diagonales_con_unitarios.log). Python 3, con aserciones.
El programa lee también las tablas de DD. Comprobó las doce opciones
de doce filas y sus traspuestas, 10080 uniones por parejas con
desplazamientos y 74 posiciones de una marca externa junto a las
opciones iniciales. Ensayó 18000 cruces con $1\le z\le5$ y las
identidades y cotas de los §§2 y 3 en ejemplos con hasta dos rectas
largas, con 15669 elecciones de $j$. Los ejemplos se usan para
controlar las fórmulas, no para alcanzar el umbral del teorema.
