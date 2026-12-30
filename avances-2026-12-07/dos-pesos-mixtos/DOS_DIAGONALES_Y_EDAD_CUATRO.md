# Dos diagonales nuevas y una edad cuatro

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Tres caídas con dobles y triples

**Teorema candidato.** Sea $N$ de rango tres sin lazos, con $b$ puntos
de peso dos y $t\ge3$ puntos de peso tres en la simplificación, sin
otros pesos. El peso es el tamaño de la clase paralela. Denote por $h$
el vector del complejo de independencia de $N^*$ y por $r=2b+3t-3$ su
rango. Para cada recta $L$ de la simplificación escriba $w_L$ para la
suma de los pesos y ponga
$$
 W=r-2,\qquad c_L=(w_L-5)_+,\qquad B=\max c_L,\qquad K=W-B .
$$
Si
$$
               h_{r-3}\ge h_{r-4},\qquad K\ge250\,000 ,
$$
entonces $h$ es una O-sucesión pura.

El umbral es absoluto, sin pretensión de optimalidad. La construcción
por edades cubre también $K\ge10000$ si $t\le K/10$ o si hay al menos
$252K$ rectas de masa cuatro. La prueba usa tablas finitas de edades
dadas en el §4 y el argumento de dos cadenas en el §7. No hay búsqueda
de certificados en función de la geometría. No se pide que la caída
en $r-2$ sea estricta.

### Parámetros

Contamos todas las rectas, incluidas las de dos puntos. Sean $h_L$ y
$l_L$ sus cantidades de triples y dobles. Sea $m_j$ el número de
rectas de masa $j$ y $m_{\ge j}$ el de masa al menos $j$.
Escribimos $F_3$ para la suma del número de rectas por punto menos
uno sobre los triples. Sea $D$ el número de rectas sin triples y de
masa al menos cinco. Ponemos
$$
 \begin{gathered}
 \delta=W-\sum c_L,\qquad H=h_{r-3},\qquad
 k=H-h_{r-2},\quad C=h_{r-2}-h_{r-1},\quad J=h_{r-1}-h_r,\quad T=h_r,\\
 \tau=1-t+\sum_L(h_L-1)_+,\qquad g=\#\{L:c_L=1\}.
 \end{gathered}
$$
Por [Diferencias](DIFERENCIAS.md), §2, y el numerador hasta $r+2$
como en [Muchos unitarios con triples](MUCHOS_UNITARIOS_CON_TRIPLES.md),
§1, se tiene
$$
 \begin{aligned}
 &\delta=h_{r-3}-h_{r-4}\ge0,\quad
 H=\binom{W+1}2-\sum_L\binom{c_L+1}2\ge WK/2,\\
 &k=m_{\ge5}-1-\delta=F_3-\tau+D-\delta,\quad
 C=2k+m_4+\delta,\quad J=2T,\quad J-2C+k=-F_3,\\
 &J-C=m_4+D-\tau,\qquad 0\le\tau\le K,\qquad g,D\le K+1 .       \tag{1}
 \end{aligned}
$$
En efecto toda recta con triples tiene masa al menos cinco y
$F_3=\#\{L:h_L>0\}+\tau-1$. La conexión de los triples da $\tau\ge0$
y, salvo una recta de corte máximo, los sumandos positivos de
$\sum(h_L-1)_+$ se acotan por cortes de suma a lo sumo $K$.
La recta excluida usa a lo sumo $t-1$ en esa suma. Cada recta
contada en $D$ tiene corte positivo.

## 2. Cambiar el tablero

En el triángulo $x,y\ge0$, $x+y<W$, de celdas enteras, use como en
[Tres caídas con unitarios y dobles](TRES_CAIDAS_CON_UNITARIOS_Y_DOBLES.md)
los cortes $c_L$ sobre intervalos disjuntos. Un corte $c$ en
$[a,a+c)$ deja en esas columnas altura $W-a-c$. Hacemos dos cambios.

1. Omitimos todos los cortes de tamaño uno. Se recuperan $g$ celdas
   en la diagonal $x+y=W-1$.
2. Si $\delta+g\ne1$, los huecos entre intervalos se ponen todos al
   principio, en grupos de dos y a lo sumo uno de tres. Sean $p,q$
   las cantidades de grupos de dos y de tres. En cada grupo con
   inicio $a$ extendemos todas las columnas a la altura de la primera,
   $W-a$. Cada pareja añade una celda en $x+y=W$, cada terna añade
   dos allí y una en $x+y=W+1$.

Si $\delta+g=1$, dejamos el único hueco tras el primer corte, sin
extender nada. Tomamos $p=q=0$ en este caso. Hay al menos dos cortes
de tamaño al menos dos pues $K\ge10000$. En adelante escriba
$\epsilon=[\delta+g=1]$, de modo que $2p+3q=\delta+g-\epsilon$.

El nuevo tablero $E$ es un ideal de orden de área
$$
                A=H+g+p+3q .
$$
Con edades dadas por la distancia mínima subiendo o avanzando a la
derecha hasta una marca, bastará construir las frecuencias de cero
a cuatro
$$
              (T,\ 2T,\ C+q,\ k',\ g),\qquad k'=k+p+2q .           \tag{2}
$$
En efecto cada marca $(x,y)$ da un maximal de grado $r$ con tercer
exponente $r-x-y$. En grado $r-j$ los divisores se proyectan
exactamente en las celdas de edad a lo sumo $j$ con $x+y\le r-j$.
La única celda posible en $x+y=W+1$ es maximal del tablero y por
tanto marca. Las celdas de $x+y=W$ tienen edad a lo sumo uno.
Así las dos últimas diagonales no afectan a los conteos de los dos
últimos grados, en grado $r-2$ se descuentan $q$ celdas y en grado
$r-3$ se descuentan $p+3q$ entre las de edades hasta tres. Quedan
respectivamente $h_{r-2}$ y $H$. En grado $r-4$ y menores se usa
todo el tablero hasta la diagonal correspondiente. Las celdas
nuevas quedan fuera y ya vale la fórmula de Diferencias porque hasta
esos grados no intervienen correcciones por puntos.

### Rectángulos

En el caso $\epsilon=0$ tomamos la lista de longitudes de los grupos
de huecos seguidos de los cortes de tamaño al menos dos. Para cada
índice $j$ sean $u_j,v_j$ iguales a su longitud. Entonces el tablero
consta de los rectángulos de ancho $u_i$ y alto $v_j$ para $i<j$,
más los de $i=j$ cuando el índice corresponde a huecos. Los anchos
se leen desde la izquierda y los altos desde arriba.

Si $\epsilon=1$ tomamos como lista solo los cortes de tamaño al menos
dos y sumamos uno a $u_1$ y a $v_2$. Ahora solo están los rectángulos
$i<j$. En efecto el hueco queda a la altura de las columnas del
primer corte, una unidad por encima de la altura que se tendría sin
ese hueco. En ambas versiones $u_j,v_j\ge2$ y ambas sumas valen $W$.

## 3. Las cantidades por ajustar

En cualquier pieza de área $A_0$, con $T_0$ marcas y $k_0$ treses, use
$$
                    \xi_0=4T_0-A_0+2k_0 .
$$
Es aditiva. Si cada pieza tiene el doble de unos que de marcas, para
lograr (2) basta controlar la cantidad de cuatros, la de treses y el
total de $\xi_0$. Por (1) los objetivos cumplen
$$
 \begin{aligned}
 \xi&=4T-A+2k'=(D-\tau-g-q-\epsilon)/2,\qquad |\xi|\le K+2,\\
 A-6k'&=4m_4+\tfrac32(D-\tau-g-q)+\tfrac52\epsilon.               \tag{3}
 \end{aligned}
$$
Por ejemplo $H-6k'=(5/2)(m_4+\delta)+(3/2)(m_4+D-\tau)-6p-12q$
al usar $J=2T$. Nuestro criterio será
$$
                         A-6k'\ge1000K .                            \tag{4}
$$
Se cumple si $m_4\ge252K$. También si $t\le K/10$ y $K\ge10000$,
pues $F_3\le t(W+3)/2$ contando los demás puntos, de modo que
$k'\le t(W+3)/2+2K+2$ y $A\ge WK/2$.

**Cota de treses.** Siempre que $K\ge10000$ se tiene
$$
                           k'-2g\ge0{,}49K .                         \tag{5}
$$
Sea $g_0$ la cantidad de cortes uno sin triples, $g_1=g-g_0$.
Alrededor de cada triple las masas de los demás puntos se reparten
en grupos de masa $2+c_L$. Por tanto
$$
         2F_3=tW-\sum h_Lc_L .
$$
A lo sumo una recta tiene más de $(t+1)/2$ triples. Como su corte
es a lo sumo $B$,
$$
     2F_3\ge tW-\tfrac{t+1}{2}(W-\delta-g_0)-\tfrac{t-1}{2}B
         =\tfrac{t-1}{2}K+\tfrac{t+1}{2}(\delta+g_0).
$$
Usando $D\ge g_0$, (1) da
$$
 k'-2g\ge\tfrac{t-1}{4}(K+\delta+g_0)-\tau-\tfrac32g_1
                  +\tfrac12(q-\epsilon) .
$$
Para $t\ge14$ bastan $\tau\le K$ y $g_1\le K+1$. Para $3\le t\le13$
usamos $\tau,g_1\le\binom t2$ contando parejas de triples. Si $t=3$
se pierde a lo sumo ocho respecto de $K/2$, y para $4\le t\le13$
se pierde a lo sumo 196 respecto de $3K/4$. Esto prueba (5).

## 4. Piezas de edades

Las piezas rectangulares se pueden trasponer. Todas cumplen las
mismas condiciones. Sus marcas internas son los ceros y dan las
edades indicadas. No hay marcas en los bordes inferior e izquierdo
y las edades son a lo sumo dos en los bordes superior y derecho.
La cantidad de unos duplica la de marcas. Sus edades se conservan en
cualquier pavimento del tablero con estas piezas. En efecto, en los
bordes superior y derecho cualquier sucesora externa que exista está
en un borde inferior o izquierdo, de edad positiva. Así sigue valiendo
que cada edad no nula es uno más el mínimo de las edades sucesoras.

Damos las filas de arriba abajo. Todas las tablas se pueden verificar
con esa regla local y el recuento de entradas. Se obtuvieron recorriendo
columnas de derecha a izquierda. Se descartó que hubiera un cero en
la última fila o dos ceros como sucesoras de una misma celda.
Eso permite que cada cero aporte exactamente dos unos.

### Piezas pequeñas

Usamos tres piezas básicas con filas
$$
            10,\ 21 \qquad
            210,\ 321 \qquad
            210,\ 101,\ 212.
$$
La primera es el cuadrado y la segunda la barra. Solo la barra tiene
un tres. No hay cuatros. Los valores de $\xi_0$ son $0,0,-1$.

Para lados ambos entre cinco y nueve inclusive podemos obtener
$k_0=0$ sin cuatros y $|\xi_0|\le3$. Cuando ambos lados son pares
se usan cuadrados. En los demás casos damos las piezas por alto y
ancho, hasta trasposición.

~~~text
5x5 21010 10121 21210 10101 21212
5x6 210210 101101 212212 101010 212121
5x7 1010210 2121101 2102212 1011010 2122121
5x8 10210210 21101101 21011012 10110110 21221221
5x9 210210210 101101101 212211012 101010110 212121221
6x7 2101010 1012121 2121010 2102121 1011010 2122121
6x9 210210210 101101101 212211012 210210110 101101101 212212212
7x7 2101010 1012121 2121010 1010121 2121210 1010101 2121212
7x8 21021010 10110121 21101210 10211021 21210110 10101101 21212212
7x9 210210210 101101101 211011012 102110110 212101221 101011010 212122121
8x9 210210210 101101101 212211012 210210110 101101101 212211012 101010110 212121221
9x9 210210210 101101101 212211012 210210110 101101101 212211012 210210110 101101101 212212212
~~~

### Piezas de doce filas

En doce filas y ancho seis o siete se obtienen las siguientes
opciones para la terna
$$
              (\text{cantidad de cuatros}, k_0, \xi_0).
$$
La tabla sigue el mismo orden en cada ancho.
$$
         (0,0,-4),\quad (0,0,0),\quad (0,0,4),\quad
         (0,1,2),\quad (1,2,0) .
$$

~~~text
12x6 210210 101101 211012 210110 101101 212212 210210 101101 212212 210210 101101 212212
12x6 210210 101101 211012 210110 101101 211012 210110 101101 212212 210210 101101 212212
12x6 210210 101101 211012 210110 101101 211012 210110 101101 211012 210110 101101 212212
12x6 210210 101101 211012 210110 101101 211012 210110 101221 211032 210110 101101 212212
12x6 210210 101101 211012 210110 101101 211012 210110 321101 432212 210210 101101 212212
12x7 1010210 2121101 2101012 1012110 2110101 2101212 1012210 2122101 1010212 2121210 1010101 2121212
12x7 1010210 2121101 1021012 2110110 1021101 2121012 1010110 2121101 1010212 2121210 1010101 2121212
12x7 1010210 2121101 1021012 2110110 2101101 1011012 2110110 2101101 1011012 2122110 1010101 2121212
12x7 1010210 2121101 1021012 2110110 2101101 1011012 2110110 2101101 1012212 2123210 1010101 2121212
12x7 1010210 2121101 1021012 2110110 1021101 2121012 1010110 2121101 1032212 2143210 1010101 2121212
~~~

En ambos anchos hay también la opción de cubrir íntegramente con
barras, dando $k_0=\text{área}/6$ y $\xi_0=0$. En efecto se puede
descomponer el ancho en doses y treses, usando la orientación
correspondiente. Para doce filas de ancho dos se admiten todas
barras o todos cuadrados, ambas opciones con $\xi_0=0$.

## 5. Dividir el tablero

Suponemos $K\ge10000$. Vamos a dejar casi todo el tablero dividido
en piezas de doce filas de anchos dos, seis y siete, permitiendo
trasposición. Las celdas restantes se fijan de antemano sin cuatros,
con las cotas conjuntas
$$
 \text{área fija}\le70K,\qquad k_{\rm fijo}\le K/3+300,\qquad
                     |\xi_{\rm fijo}|\le6K .                          \tag{6}
$$
Damos la división y las cuentas.

### Reunir índices

En la lista de longitudes del §2 ponga primero los grupos de huecos,
después los cortes de tamaño de dos a cinco y finalmente los cortes
mayores en orden creciente. Antes de sumar los posibles unos a
$u_1,v_2$, reunimos índices consecutivos en grupos. Entre las
longitudes de dos a cinco se cierra cada grupo tan pronto llegue
a suma seis. Cada longitud de seis en adelante forma grupo por sí
sola. Si quedó un resto de suma menor que seis entre las pequeñas,
se junta al último grupo de pequeñas, si lo hay. En otro caso se
junta a la primera longitud grande. Esta última reunión no puede
usar el mayor corte si fuera el único grande, pues entonces $K<6$.
Todos los grupos tienen ambos totales, de anchos y de altos, al
menos seis. Hay a lo sumo $K/6+2$ grupos, separando un máximo si
$B\ge6$ y usando $W\le K+5$ en otro caso.

Distinguimos los rectángulos del §2 cuyos dos índices están en un
mismo grupo de los restantes. Un grupo formado por un corte único
no tiene rectángulos internos.

### Interior de los grupos

Salvo grupos que contienen un índice afectado por $\epsilon=1$ o a
los que se juntó el resto, cada grupo con rectángulos internos tiene
longitud total $s$ entre seis y diez. Subdividimos las longitudes
dos y tres tal cual, cuatro como $2+2$ y cinco como $2+3$, y usamos
las tres piezas básicas. La parte interna tiene área a lo sumo
$s^2\le10s$ y usa a lo sumo $s/3$ barras. Para comprobar esto último,
si hay $x$ doses e $y$ treses, hay a lo sumo $xy$ barras, una por
pareja mixta. No hay ninguna en los rectángulos de índice repetido.
Para $2x+3y\le9$ se tiene $xy\le(2x+3y)/3$. Si $s=10$ el único
caso desfavorable es $x=y=2$, pero la última longitud que cerró el
grupo tuvo que ser cinco. Su dos y su tres no se cruzan.

Hay a lo sumo tres grupos exceptuados. Si por $\epsilon$ aparece
un lado de seis entre las longitudes pequeñas, se divide en tres
doses. Cuando solo usan longitudes pequeñas su área interna no excede $16^2$ por grupo, luego tienen a
lo sumo 43 barras cada uno. Si se juntó un resto a una longitud
grande, sea $l$ el alto de esta última, $l\le K+1$. Los anchos
anteriores en este grupo suman a lo sumo seis. La parte interna tiene
área a lo sumo $36+6l$. Para los cruces con el alto $l$, dividimos
los anchos anteriores en doses y treses. Se cubren franjas de seis
filas por cuadrados y piezas de tres por tres. Se deja un resto de
dos a siete filas y se rellena por las tres piezas básicas. Por lo
tanto solo pueden aparecer barras en un área de a lo sumo $36+42$.

En estas cuentas, si hay un corte grande, un máximo queda separado
al final y no interviene. En otro caso $W\le K+5$. Sumando, la parte
interna de todos los grupos tiene área a lo sumo
$10(K+5)+3\cdot16^2+36+6(K+1)\le20K$.
Contiene a lo sumo $K/3+300$ barras y $|\xi_0|\le20K/9$ en total
pues solo las piezas de tres por tres contribuyen.

### Entre grupos

Para cada grupo salvo el último, los cruces desde él con todos los
grupos posteriores forman un solo rectángulo de ambos lados al menos
seis. En cada uno retiramos franjas de doce filas hasta dejar altura
entre seis y diecisiete y luego franjas de doce columnas hasta dejar
el ancho en ese intervalo. Cada franja de doce por $n$ tiene $n\ge6$.
Si $n$ es par, se descompone en seises y a lo sumo dos doses.
Si es impar se toma primero un siete y luego se procede igual con
el resto par. Por tanto cada franja da al menos una pieza de doce
por seis o por siete. Hay a lo sumo dos piezas de doce por dos por
cada una de esas piezas mayores, por lo que la cantidad de piezas
mayores es al menos el área de las franjas dividida por 132.

Queda por rectángulo un área a lo sumo $17^2$ que fijamos sin treses
ni cuatros y con $|\xi_0|\le12$ por el §4. Basta descomponer cada
lado restante en uno o dos sumandos entre cinco y nueve. En total
se agregan a la parte fija a lo sumo $17^2(K/6+2)\le50K$ celdas y a
lo sumo $12(K/6+2)\le3K$ en valor absoluto de $\xi_0$. Esto prueba (6).

## 6. Ajustar las frecuencias bajo (4)

Por (5) y (6) quedan por realizar al menos $2g$ treses. La parte de
franjas de doce tiene área al menos $A-70K\ge930K$ por (4).
Por tanto hay al menos $5K$ piezas de doce por seis o por siete.
Reservamos exactamente $5K$ de ellas, de área total a lo sumo $420K$.
En las primeras $g$ usamos la opción $(1,2,0)$.

En todas las piezas de doce no reservadas se puede elegir entre cero
treses o tantos como la sexta parte de su área, con $\xi_0=0$ y sin
cuatros. Si se eligieran todos los treses se obtendrían al menos
$(A-490K)/6\ge k'$. Tomando un prefijo de piezas con todos sus treses
sin exceder la meta pendiente, y cero en el resto, faltan a lo sumo
trece treses. Se agregan uno por uno en piezas reservadas con la
opción $(0,1,2)$.

La diferencia que queda para $\xi$ es múltiplo de cuatro, pues ya
coinciden el área y la cantidad de treses. Por (3) y (6) el valor
absoluto de la diferencia no supera $7K+28$. Lo corregimos con las
opciones $(0,0,\pm4)$. Hay piezas reservadas suficientes porque
$$
                  g+13+(7K+28)/4\le5K .
$$
Cualquier reserva no utilizada recibe $(0,0,0)$. Cada pieza tiene el
doble de unos que de marcas. El §2 concluye la prueba cuando vale (4).

## 7. Pocas rectas de masa cuatro

Para completar el teorema podemos suponer
$$
       K\ge250\,000,\quad t>K/10,\quad m_4<252K .
$$
En particular $t>25000$. Mostramos que todos los triples están en
una recta y que todos los dobles salvo una cantidad acotada están
en otra. Esto permite aplicar las dos cadenas de
[Centros colineales](CADENAS_DE_CENTROS_COLINEALES.md), abreviado DC,
con una disposición especial de los conos.

### Concentración de las dos clases

Sea $h_*$ el máximo de $h_L$. Para una recta con $h_*$ triples,
cada triple exterior determina con ellos rectas en que se cuentan
en conjunto $h_*$ parejas por exterior. Una recta distinta con
$h_L\ge2$ que interviene sirve a $h_L-1\le3h_L-5$ parejas. Así
$$
    \sum_L(3h_L-5)_+\ge3h_*-5+h_*(t-h_*) \quad\text{si } h_*\ge3.
$$
Para $h_*=2$ la suma es $\binom t2$. Siempre alcanza $3t-5$.
En particular
$$
             (h_*-3)(t-h_*)\le2b .
$$
Si $h_*\ge6$, entonces $K\le2b+3(t-h_*)\le4b$. En caso contrario,
$\binom t2\le(5/2)\sum(h_L-1)_+\le5W/2$.
Por $t>25000$ y $K<10t$ esto da también $4b\ge K$.

Elija una recta $A_0$ con la máxima cantidad $l=b-d$ de dobles.
Toda pareja de dobles que no dé una recta de masa cuatro está en una
recta con $l_L\ge3$ o con $l_L\ge2$ y algún triple. Para las primeras
se tiene
$$
      \binom{l_L}2\le \tfrac{l+9}4(2l_L-5)
              \le\tfrac{l+9}4\big(c_L-(3h_L-5)_+\big).
$$
La cota final también vale para las segundas con $l_L=2$ porque el
paréntesis es al menos dos. Así
$$
      m_4\ge\binom b2-\tfrac{l+9}4\cdot 2b
                    =\tfrac b2(d-10).
$$
Por tanto $d<2026$.

Sean $m,e$ las cantidades de triples en $A_0$ y fuera. Como
$K\le2d+3e$ hay triples fuera y, tras descontar $A_0$, quedan a
lo sumo $2d+3e$ unidades de corte. Las $me$ parejas cruzadas de
triples se pagan con esos cortes como antes. Luego $m\le3+2d<4055$.
Además
$$
       \binom t2-\binom m2\le\tfrac{h_*}2(2d+3e),
       \qquad h_*\ge t/5 .
$$
Aquí se suman las parejas de triples en todas las rectas menos
$A_0$. La segunda cota se obtiene con $d<t/10$ y $m<t/5$.

Una recta $L_*$ con $h_*$ triples es distinta de $A_0$.
Las parejas desde esos triples hacia los de fuera que se pierden
al excluir $A_0$ son a lo sumo $(m-1)_+$. Descontando además el
corte de $L_*$,
$$
 h_*(t-h_*)-(m-1)_+\le2d+3e-3h_*+5,\qquad
 (h_*-3)(t-h_*)\le2d+5 .
$$
Como $h_*\ge t/5>5000$, se sigue $t=h_*$. En particular $m=0$ o $1$.

### Orden de las dos cadenas

Ahora escriba $g_*$ para la cantidad de dobles en $L_*$,
$g_*\le d+1$, y $s=b-g_*$. Cada triple da una partición de los
$s$ dobles exteriores a $L_*$ por las rectas que lo contienen,
sin contar $L_*$. Si $m=1$ hay una parte de tamaño $l$ dada por
$A_0$, llamada aquí parte grande. Quitados $A_0,L_*$ quedan a lo
sumo $2d+5$ unidades de corte. Una parte de tamaño $j\ge2$ en otra
recta cuesta $2j-2\ge j$. Una recta de $j\ge3$ dobles sin triples
cuesta $2j-5\ge j-2$. En particular
$$
 \sum_{\text{partes no grandes de tamaño }j\ge2} j
 +\sum_{\text{rectas sin triples distintas de }A_0,\ j\ge3}(j-2)
                      \le 2d+5 .                                   \tag{7}
$$
Podemos redistribuir las partes en los $t$ centros, pues todos
tienen peso tres y los ordinarios peso dos. Se usa la identidad
de DC, §4, que solo requiere conservar la lista conjunta de partes
y las sumas $s$. Ponemos todas las partes no grandes de tamaño al
menos dos en la primera fila $U$. En la segunda, $V$, ponemos la
parte grande si existe. Como $g_*\le d$ cuando $m=1$, en ese caso
$l\le s$. Completamos con unos hasta $s$ y las filas restantes son
de unos. Los unos alcanzan exactamente por la suma de todas las
partes y (7). Las dos cadenas serán $U$ sola y $V$ seguida del resto.

### Conos del núcleo de dobles

Usamos primero el núcleo simple sin dilatación, en variables $X,Y,Z$.
Por [Tres unitarios colineales](TRES_UNITARIOS_COLINEALES.md),
§§3–5, basta quitar, de los monomios de grado a lo sumo $b-3$,
un cono por cada recta con $j\ge3$ dobles. Su generador tiene grado
$b-j$. Los conos deben ser disjuntos en esos grados, el complemento
puro y sus dos caras aptas para las escaleras de las filas $U,V$.
Si un grupo de tamaño $j\ge3$ comienza en la posición $a$ de la
composición $g_*,U$ contando desde cero, basta poner el generador
$Y^aZ^{b-a-j}$ en la cara $X=0$, y análogamente $X^aZ^{b-a-j}$
para $g_*,V$. Esto incluye el grupo inicial $g_*$ si es largo.
En efecto el intervalo de posibles cortes internos para un monomio
de exponentes $x,y,z$ es $[y+1,b-z-1]$ en la primera composición.
Si no contiene corte, cae dentro de un grupo de longitud al menos
tres y el monomio está excluido. Vale lo mismo en la otra cara.

Para $A_0$ usamos el generador $X^d$. Si $d=0$, el generador
es uno, queda vacío el núcleo de dobles y se aplica DC, §4, con el
ideal inicial vacío. En ese caso las demás rectas tienen a lo sumo
un doble cada una y no se exigen otros conos. Si $m=1$, ordenamos la parte
grande al final de $V$, precisamente en la posición $b-l=d$.
En $U$ colocamos las partes no unitarias primero y después los unos.
En $X=0$ ponemos todos los generadores exigidos por $g_*,U$ según
la regla anterior. En la misma cara, después de todas las partes
no unitarias, colocamos los generadores restantes de rectas sin
triples, salvo $A_0$. Para uno de tamaño $j$ se usa la misma
fórmula y se avanza $j-2$ posiciones para el siguiente. En efecto
el intervalo de exponentes de $Y$ en cada cono va de $a$ a
$a+j-3$. Todos los intervalos caben de cero a $b-3$ por
$g_*+2d+5\le b-2$ y (7), y son disjuntos.

Cualquier otra recta tiene $j\le d+1$ dobles. El mínimo común
múltiplo de su generador y $X^d$ tiene grado $b-j+d\ge b-1$.
Esto asegura la separación con el cono de $A_0$. Si un monomio
permitido de grado menor que $b-3$ no pudiera crecer, su producto
por $X$ tendría que tocar el cono de $A_0$ y el producto por $Y$
otro cono. El mínimo común múltiplo tendría grado a lo sumo $b-2$,
imposible. Se obtiene la pureza.

Finalmente se dilata el núcleo por dos, se inserta $U$ en $X$ y
la cadena de $V$ en $Y$ por DC, §4. Cada inserción agrega tres pisos
iniciales con la escalera correspondiente y traslada tres el ideal
anterior. Las ventanas demostradas verifican las inclusiones de las
caras tras duplicar los cortes. Para el paso de $U$ a $V$, el corte
inicial $2g_*+3$ admite los pisos de $U$ porque tienen exponente de
$X$ menor que tres y de $Z$ menor que $2s$. Para los pasos siguientes
basta refinar las partes de la composición anterior, aumentando en
tres el grupo inicial y cada corte anterior. Quedan verificadas las
dos cadenas sin invocar la cota suficiente de DC, (1). Esto termina
la prueba.

## 8. Controles auxiliares

El [programa](control_dos_diagonales_y_edad_cuatro.py) lee las dos
tablas de este archivo y comprueba la regla local, los bordes y los
histogramas. También verifica la cota de barras en los 25 grupos
pequeños que llegan a seis. En seis geometrías construye los tableros
de los §§2–6 y compara la serie de los divisores de las marcas con
el numerador obtenido por todas las rectas. Hay ejemplos con el hueco
único, con ambas diagonales añadidas y con 56 edades cuatro. En dos
geometrías más se arma el ideal completo del §7 y se comprueban sus
coeficientes, el cierre y la pureza, con y sin parte grande.
Las pruebas son de consistencia y usan ejemplos por debajo del umbral
para poder recorrer las celdas. No intervienen en la demostración.

Para reproducir el [registro](dos_diagonales_y_edad_cuatro.log),
ejecutar desde esta carpeta con Python 3 y aserciones activas.

~~~sh
python3 -B control_dos_diagonales_y_edad_cuatro.py | diff - dos_diagonales_y_edad_cuatro.log
~~~
