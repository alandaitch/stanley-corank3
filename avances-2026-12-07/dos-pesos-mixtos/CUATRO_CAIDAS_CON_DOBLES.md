# Cuatro caídas con dobles en el tablero ordinario

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ un matroide de rango tres sin lazos. En su simplificación
tenemos $m$ puntos, cada uno de peso $a_x$ igual al tamaño de su clase
paralela. Sean $w_L$ la masa de una recta, $f_x$ la cantidad de
rectas por $x$ y $e$ el mínimo número de puntos fuera de una recta.
Incluimos las rectas de dos puntos. Con $n$ la masa total y $r=n-3$,
sea $h$ el vector del complejo de independencia de $N^*$.

**Teorema candidato.** Fijemos $\eta>0$. Supongamos que los pesos
son a lo sumo cinco y se tiene
$$
 h_{r-5}\le h_{r-4}>h_{r-3},\qquad
 F_2:=\sum_{a_x=2}(f_x-1)\ge\eta h_{r-4}.
$$
Para $e$ suficientemente grande en función de $\eta$, el vector
$h$ es una O-sucesión pura. También basta reemplazar la condición
sobre $F_2$ por la existencia de al menos $\eta m$ puntos de peso dos.

La prueba usa [Tres colas](TRES_COLAS.md), asistida por cómputo,
solo cuando a lo sumo dos puntos tienen peso distinto de dos.
En el resto es a mano. No se da umbral explícito. Trabajamos con
una sucesión hipotética de contraejemplos con $e\to\infty$.
Se admiten subsucesiones. Podemos suponer que al menos tres puntos
pesan distinto de dos y que el número $u$ de unitarios está acotado
por [Exterior sin cota](EXTERIOR_SIN_COTA.md). En particular
$$
                   F:=\sum_{a_x=1}(f_x-1)=O(m).
$$

### Parámetros

Denotemos por $m_i$ la cantidad de rectas de masa $i$. Definimos
$$
\begin{gathered}
 q_0=h_r,\quad q_j=h_{r-j}-h_{r-j+1}\quad(1\le j\le4),\qquad H=h_{r-4},\\
 W=n-6,\quad c_L=(w_L-6)_+,\quad B=\max c_L,\quad K=W-B,\\
 g=m_7,\quad l=m_{\ge8},\quad \delta=W-\sum_L c_L,\quad
 F_5=\sum_{a_x=5}(f_x-1).
\end{gathered}
$$
Por [Diferencias](DIFERENCIAS.md), §2, y el numerador de esa nota,
$$
\begin{aligned}
 &K\to\infty,\qquad \delta=h_{r-4}-h_{r-5}\ge0,\qquad
 q_4=m_6+g+l-1-\delta>0,\\
 &q_3=2q_4+\delta+m_5-F_5,\qquad
 F=2q_0-q_1,\qquad
 H=\binom{W+1}2-\sum_L\binom{c_L+1}2 .
\end{aligned}                                                       \tag{1}
$$
En particular $WK/2\le H\le (W+1)K$, usando $c_L\le B$ y
$\sum c_L\le W$ para la primera cota y quitando un corte máximo
para la segunda. Así $m=o(H)$.

Para dos puntos distintos $x,y$ y su recta $A$ se tiene
$$
               K\le n-w_A\le6(f_x+f_y-2).
$$
En efecto, las rectas por uno y otro distintas de $A$ cuentan dos
veces la masa exterior y sus cortes suman a lo sumo $n-w_A$.
Esto prueba la segunda versión del enunciado, pues salvo a lo sumo
un punto todos tienen $f_x-1\ge K/12$ y $W+1\le5m$.

### El límite de los histogramas

Como en [Edades sin cota](EDADES_SIN_COTA.md), ES, §2, con
$[a]=1+t+\cdots+t^{a-1}$, la suma
$$
 V=\sum_{L:w_L\le6,\ L\ \text{sin unitarios}}
       \sum_{i=1}^{|L|-1}[a_i]\left[\sum_{j>i}a_j\right]
$$
difiere de $q$ en $O(m)$ por coordenada. Los pesos dentro de cada
recta pueden ordenarse arbitrariamente. La exclusión de las rectas
con unitarios cuesta $O(m)$ por ser $u$ acotado. Las rectas de
masa mayor que seis suman $O(m)$ incidencias por la cota de los cortes.

Cada rectángulo en $V$ es de tipo $[2][2]$, $[2][3]$, $[2][4]$
o $[3][3]$, hasta trasposición. Al ordenar primero un doble cuando
exista, la suma de las multiplicidades de los tres primeros tipos
es al menos $(F_2-O(m))/3$. Pasemos al límite de las multiplicidades
divididas por $H$. Algún tipo con lado dos tiene límite positivo.
Sea $b$ la mayor edad con límite positivo en $q/H$. Es dos, tres
o cuatro. El caso $b=2$ tiene límite $[2]^2/4$.
Para $b\ge3$ usaremos [Parches con dobles](PARCHES_CON_DOBLES.md),
PDC2.

## 2. Tableros y piezas

Llamamos cortes a los $c_L>0$. Empezamos con el triángulo
$x,y\ge0$, $x+y<W$, de celdas enteras. Ordenamos los cortes sobre
intervalos disjuntos. Un corte de longitud $c$ con inicio $a$
deja sus columnas a altura $W-a-c$. Las demás columnas se llaman
huecos. Omitimos $G$ de los $g$ cortes de longitud uno. Así quedan
$\delta+G$ huecos. Podemos agrupar algunos en conjuntos consecutivos
de dos, tres o cuatro y darles la altura de la primera columna de
cada grupo. Sean $p_i$ los números de grupos de tamaño $i$.

El resultado es un ideal de orden. Con la edad medida subiendo
o avanzando a la derecha hasta una marca, pedimos el histograma
$$
 z=(q_0,q_1,q_2+p_4,q_3+p_3+2p_4,q_4+p_2+2p_3+3p_4,G).             \tag{2}
$$
Extendemos con ceros cuando haga falta. Basta obtenerlo.
En efecto, respecto al tablero original de área $H$, han entrado
$G$ celdas en la diagonal $x+y=W-1$ y respectivamente
$p_2+2p_3+3p_4,p_3+2p_4,p_4$ en las tres diagonales siguientes.
La última tiene grado $W+2=r-1$. La suma de (2) es el área nueva,
igual a $H+O(m)$.

Cada marca $(x,y)$ da un maximal de exponentes $(x,y,r-x-y)$.
En grado $r-j$ se cuentan las celdas de edad a lo sumo $j$ y grado
a lo sumo $r-j$. Las celdas de grado mayor ya tienen edad menor
que $j$, por estar las marcas en grados a lo sumo $r-1$.
Restarlas de la suma de edades hasta $j$ da $h_{r-j}$ para
$0\le j\le4$. Para $j\ge5$ no hay restricción de edad. Las
diagonales hasta grado $r-5$ quedaron intactas respecto del tablero
de cortes original y dan las diferencias de $h$ por Diferencias,
pues los puntos pesan a lo sumo cinco.

### Contactos y piezas elementales

Usamos rectángulos de edades calculadas con sus marcas internas,
con edades positivas en los bordes izquierdo e inferior y a lo
sumo dos en los bordes superior y derecho. Tales piezas conservan
sus edades al yuxtaponerse. Toda sucesora exterior adyacente tiene
edad al menos uno. La regla local de sumar uno al mínimo de las
edades sucesoras en cada celda sin marca sigue siendo válida.
El déficit de una pieza es el doble del número de marcas menos
el número de unos. En cualquier tablero con edades finitas es no
negativo. Si cada marca tiene dos predecesoras inmediatas y todas
esas predecesoras son distintas y sin marcar, el déficit es cero.

De [Dos diagonales y edad cuatro](DOS_DIAGONALES_Y_EDAD_CUATRO.md),
DD, §4, y [Diagonales con unitarios](DIAGONALES_CON_UNITARIOS.md),
DU, §4, tomamos los siguientes datos finitos.

* Hay piezas de edad máxima dos y déficit cero de dos por dos,
  tres por tres y para ambos lados entre cinco y nueve.
  Cuando ambos lados son al menos cinco basta partirlos en
  longitudes entre cinco y nueve.
* En doce por seis se puede, con máximo dos y déficit cero, usar
  17, 18 o 19 marcas. También pueden realizarse por separado una
  sola edad tres con déficit cero o una unidad de déficit sin treses.
  No se necesita ninguna edad mayor para estos cambios.
* En un cruce de dos por tres las filas $210,321$ dan un tres
  y déficit cero. Las filas $100,211$ dan una unidad de déficit
  sin treses.

Para las edades mayores usamos además las piezas siguientes.
Se indican $(z_5,z_4,z_3)$ y las filas de arriba abajo.
El déficit es cero. Basta verificar la regla local y contar las
entradas. Las tablas se hallaron por búsqueda de marcas.

~~~text
0 1 2   10210 21101 21012 32110 43221
1 2 3   210210 101101 211012 322110 432101 543212
2 3 4   102101010 211012121 102110210 213221101 104321012 215432110 210543221 101101010 212212121
~~~

### Piezas que aproximan dos diagonales de frecuencias iguales

Para $s=4,5$ existen piezas de déficit cero y máximo $s$ donde,
al hacer crecer el lado, todas las frecuencias de índices de tres
a $s$ son
$$
                  \frac{2L^2}{2s+1}+O(L).
$$
En un cuadrado de lado par $L$ usemos de fondo las piezas de dos
por dos. En el cuadrado interior a distancia al menos veinte del
borde sustituyamos las marcas por las de $x-y=0$ módulo $2s+1$,
dejando dos celdas de separación sin marcas alrededor de esa zona.
Las diferencias entre marcas evitan
$\pm(1,0),\pm(0,1),\pm(1,-1)$, condición de compatibilidad de PDC1.

Si una celda queda sin cobertura a distancia a lo sumo $s$,
agreguemos una marca un paso arriba y uno a la derecha.
Es compatible porque ella y las seis posiciones prohibidas están
en el cono de sucesoras a distancia a lo sumo tres.
Las celdas sin cobertura están cerca de la unión de los patrones,
a distancia a lo sumo $s+2$ de la frontera del cuadrado interior.
Cada reparación solo cambia edades a lo sumo $s$ pasos más allá
si se cuentan truncadas en $s+1$. Así las condiciones de borde
quedan intactas y el coste en las frecuencias es $O(L)$.
En el interior la distancia es la del residuo al cero en el ciclo.
Esto prueba la estimación.

Escribamos $X=z_5$, $Y=z_4$, $Z=z_3$. Si $Y\ge\lceil3X/2\rceil$,
las tablas pequeñas dan exactamente $X,Y$ y consumen $2Y-X$ treses.
Se usan parejas de cincos, uno suelto si hace falta y cuatros
sueltos para el resto.

Si $Y\to\infty$ y $X\le 3Y/4$, para cualquier $\epsilon>0$ hay
una lista fija de piezas de déficit cero que realiza $X,Y$ con
a lo sumo $(1+\epsilon)Y$ treses y área $O_\epsilon(Y)$.
En efecto, tomemos las piezas grandes de máximo cinco con cocientes
de las frecuencias de cuatro y de tres respecto a la de cinco
entre $1-\rho$ y $1+\rho$. Usemos tantas como sea posible sin
pasar de $X$ cincos y terminemos los cincos con la tabla pequeña.
Se gastaron $X+O(\rho X)+O_\rho(1)$ cuatros, menos de $Y$
para $\rho$ suficientemente chico. Para los cuatros restantes
usemos del mismo modo piezas grandes de máximo cuatro y terminemos
con la tabla pequeña. El gasto total en treses es a lo sumo
$Y+4\rho Y+O_\rho(1)$, como se pedía.

### Dos piezas con déficit permitido

Para cada entero fijo $v>0$ podemos hacer una pieza con $v$ cuatros
y $v+1$ treses, sin edades mayores. En las posiciones $(2+i,2+j)$
con $i,j\ge0$ escribimos
$$
                      4-i-(j-v+1)_+
$$
cuando sea positivo. En un rectángulo de ancho ocho y alto $v+7$
marcamos todo lo demás salvo la primera columna izquierda y la
primera fila inferior. Esas orillas tienen edad uno salvo la esquina
común de edad dos. Se verifica la regla local, y la primera columna
de la figura contiene todos los cuatros.

También hay una pieza fija de máximo cuatro con más cuatros que
treses. Use el período $U$ de ES, §3, para $l=5$, con frecuencias
17 y 18 en los índices tres y cuatro. Recorte un cuadrado grande
y marque además los bordes superior y derecho. Agregue una fila
y una columna marcadas por debajo y a la izquierda, y luego una fila
y una columna sin marcar del mismo lado. Como antes las orillas
nuevas tienen máximo dos. El máximo cuatro se conserva y el gasto
en las frecuencias es lineal en el lado, frente a una diferencia
positiva de orden cuadrático antes de recortar.

## 3. Preparar espacio en los tableros

Los tableros que usaremos, salvo las excepciones indicadas después,
son escaleras de columnas constantes en tramos. Sean $w_i$ los
anchos de esos tramos de izquierda a derecha y $d_i$ las caídas de
altura al terminar cada tramo, incluida la final hasta cero.
Tomamos solo tramos de altura positiva.
Ambas listas tienen entradas de al menos dos. Para cada entero
fijo $J$ admitimos $O_J(1)$ excepciones al requisito siguiente.
Los pares $(w_i,d_i)$ con alguna entrada menor que $J$ forman
$O_J(1)$ corridas constantes de pares $(v,v)$. Las entradas grandes
pueden tener valores arbitrarios. Pedimos $O(m)$ de ancho y alto
y área $H+O(m)$.

Agrupemos cada corrida de pares $(v,v)$ en bloques de
$\lceil J/v\rceil$ tramos iguales, dejando como excepcionales
los tramos del último bloque incompleto. Los tramos con ambas
entradas grandes forman bloques individuales y también los
excepcionales. Dentro de un bloque de iguales el triángulo de
cruces, incluida su diagonal, se llena con piezas de $v$ por $v$.
Para $v=4$ basta usar cuadrados de dos. Este gasto es $O_J(m)$
celdas sin treses ni déficit.

Cada bloque individual tiene como cruce propio su rectángulo
$w_i$ por $d_i$. Además, por cada bloque se toma una franja con
su ancho total y la altura total de los bloques posteriores.
Omitimos las vacías. Queda exactamente la escalera porque un
ancho cruza su propia caída y todas las posteriores.

Solo $O_J(1)$ de estos rectángulos tienen alguna dimensión menor
que $J$. En efecto, los anchos cortos corresponden a bloques
excepcionales y una altura posterior corta solo puede dejar
bloques excepcionales a continuación. Esos rectángulos cuestan
$O_J(m)$ celdas. Si ambos lados miden al menos cinco se llenan
sin déficit ni treses. En los demás casos divida el lado corto
en doses y a lo sumo un tres. Divida el lado largo en seises y un
resto de tamaño $0,2,3,4,5$ o $7$. En el cruce con los seises
use cuadrados del tamaño de la parte corta. Divida el resto en
doses y a lo sumo un tres. Solo $O_J(1)$ cruces de dos por tres
requieren gastar cada uno un tres o una unidad de déficit.
Podemos elegir cualquiera de ambas opciones.

### Reserva

En suma quedan rectángulos de lados al menos $J$ y área total
$H+O_J(m)$. Dada cualquier lista finita de las piezas del §2
de ambos lados al menos cinco, podemos disponer $o(H)$ copias
de ellas en estos rectángulos. Elija un entero fijo $L$ múltiplo
de doce, mayor en al menos cinco que ambas dimensiones de todas
ellas. Tome $J$ mucho mayor que $L$ y fije ambos. En cada lado
separe múltiplos de $L$ dejando un resto entre cinco y $L+4$.
Los restos se llenan sin déficit ni treses y cuestan a lo sumo
$2(L+4)/J$ del área. En los cuadrados de lado $L$ coloque una
pieza por cuadrado contra una esquina y cubra los dos rectángulos
sobrantes sin déficit ni treses.

Inicialmente cubrimos todos los cuadrados restantes con piezas
neutras de doce por seis con 18 marcas. Si $b=2$ y ya se tienen
las edades desde tres en adelante y el déficit $F$, ajustaremos
solo el número de marcas. En efecto, la cantidad pedida es
$H/4+o(H)$, igual a la que darían las piezas neutras a razón de
una marca cada cuatro celdas en todo el tablero, salvo $o(H)$.
La diferencia respecto al llenado construido es a lo sumo
$2(L+4)H/J+o(H)$. Con $J\ge1000(L+4)$ quedan más de $H/100$
piezas neutras. Es suficiente cambiarlas de a una a 17 o 19
marcas para lograr exactamente $q_0$. El déficit fija los unos
y el área fija los doses.

## 4. El tablero sin cortes uno y los casos de límite al menos tres

Omitamos todos los cortes uno. Agrupemos los $D=\delta+g$ huecos
en el menor número posible de grupos de dos a cuatro.
Para $D=1$ dejemos el hueco aislado entre dos cortes de tamaño
al menos dos. En este caso existen al menos dos de ellos por
$K\to\infty$. Para $D\ne1$ pongamos los grupos al principio,
ordenados por tamaño, y luego los cortes restantes ordenados por
tamaño.

Las condiciones geométricas del §3 se cumplen. Cada grupo da un
tramo de su ancho. Entre grupos la caída es el ancho anterior.
Un corte da un tramo de su ancho salvo que sea el último, de
altura cero, y la caída entre cortes es el ancho siguiente.
El paso de un grupo a un corte suma los dos tamaños como caída.
El hueco aislado, si aparece, agrega uno al ancho anterior y a
la caída hacia el corte siguiente. Estas reglas dan las corridas
y las excepciones admitidas para cada $J$.

En lo sucesivo usamos la abreviatura $D_0=q_4+\delta=m_6+g+l-1$.
Para este tablero
$$
 X=g,\qquad Y=q_4+D-\lceil D/4\rceil,\qquad
 Z=2Y-X+m_5-F_5+\mathbf1_{D=1}.                                  \tag{3}
$$
En particular $g\le D_0+1$ y
$$
               Y-X=D_0-\lceil(\delta+g)/4\rceil .
$$
Si $D_0$ está acotado, $l\ge2$ desde cierto término, pues con
a lo sumo un corte grande se tendría $K\le D$. Entonces
$g\le D_0-1$ y $\delta\le D_0-1$, de modo que
$Y-X\ge\lceil X/2\rceil$. Si $D_0\to\infty$, entonces
$Y-X\ge D_0/2-O(1)$ y $X\le3Y/4$ desde cierto término.

Si $b=4$, basta un fondo sin déficit de edades hasta tres,
usando el §3 con la variante que gasta treses. Si $b=3$,
entonces $Y=o(H)$ y por el §2 podemos colocar en el fondo
exactamente $X,Y$ cincos y cuatros con déficit cero. Los demás
rectángulos se llenan como antes con edades hasta tres.
No se requiere todavía el número objetivo de treses.

En ambos casos invocamos PDC2. El fondo tiene déficit cero y las
frecuencias superiores a $b+1$ requeridas, sin superar la de
$b+1$. Para el vector aproximante usemos $V$ del §1 omitiendo
los rectángulos de edad máxima mayor que $b$. Esa omisión cuesta
$o(H)$, pues las cuentas superiores son $o(H)$. Las dimensiones,
el déficit objetivo, la masa sobre $b$ y el error en las coordenadas
hasta $b$ son todos $o(H)$. Los dos tipos pedidos por PDC2 tienen
multiplicidades de orden $H$, por definición de $b$ y la condición
sobre los dobles. El lado menor de cualquier tipo mide a lo sumo
tres. Se cumplen así todas las hipótesis y queda construido (2).

### Límite dos sin pesos cinco

Supongamos $b=2$ y $F_5=0$. Ahora $X,Y,Z=o(H)$.
Si $D_0\to\infty$, (3) da $Z\ge5Y/4$. Usemos las piezas del §2
con $\epsilon=1/8$ para realizar $X,Y$. Sobran treses en cantidad
que tiende a infinito. Podemos gastarlos en los cruces cortos
del §3. Si $D_0$ está acotado, las tablas pequeñas realizan $X,Y$
con $2Y-X$ treses y sobran al menos $m_5$. Si $m_5$ está acotado,
necesariamente $F\to\infty$. En efecto todo punto de peso tres
o cuatro pertenece a lo sumo a $m_5+D_0+1+u$ rectas, ya que salvo
rectas con unitarios todas las suyas tienen masa al menos cinco.
Si $F$ también se mantuviera acotado, dos puntos cualesquiera
de pesos distintos de dos contradirían la cota de $K$ del §1.
Así podemos gastar en los cruces cortos o bien treses o bien déficit.

Por último se completa el número de treses y el déficit usando
las respectivas piezas de doce por seis. El gasto en piezas es
$o(H)$ porque $F=O(m)$. El ajuste final del §3 termina este caso.

## 5. La presencia de pesos cinco

Resta $b=2$ con un punto $p$ de peso cinco. Escriba
$$
 P=f_p-1,\qquad A=\sum_{L\not\ni p}c_L,\qquad R=q_3-q_4 .
$$
El coste de los cortes por $p$ es $n-5-f_p$, pues cada recta
con otros puntos de masa $w$ tiene corte $w-1$. Por consiguiente
$$
            P=\delta+A,\qquad P\le K+O(1),\qquad
            \delta-g\le l-1+u .                                   \tag{4}
$$

Para la segunda desigualdad, si un corte máximo está en una recta
por $p$ entonces $P\le K$ contando puntos fuera de ella.
En otro caso $P\ge B$ y $2(P+1)\le n-5+u$, de donde
$K=W-B\ge W-P\ge P+1-u$. Para la última, cada recta por $p$ salvo
a lo sumo $u$ tiene masa al menos siete.

### Un solo punto de peso cinco

Denotemos por $m_{\ge i}'$ el número de rectas de masa al menos
$i$ que evitan $p$. Por (1) y (4),
$$
               q_4=A+m_{\ge6}',\qquad R=m_{\ge5}' .
$$
Si existe un punto $x$ de peso tres o cuatro, sea $M$ la masa
exterior a la recta $px$. Los otros puntos por $p$ fuera de esa
recta dan $M\ge2P-u$. Las rectas por $x$ distintas de $px$ cuentan
en $R$ salvo a lo sumo $u$ de ellas, y cada una cubre masa exterior
a lo sumo tres más su corte. Por tanto
$$
       3(R+u)\ge M-A\ge\max(K,2P-u)-P .
$$
Esto implica $R\to\infty$ y $q_4\le4R+O(1)$.

Si no existe tal $x$, se tiene $u\ge2$ por la reducción inicial.
Luego $F\ge K/6$ y $q_4\le K+R+O(1)$. En este caso $R\ge1$,
pues $q_4>0$.

### Dos puntos de peso cinco

Sean $p,p'$ dos de estos puntos y $M$ la masa exterior a su recta
$C$. Ponga $P'=f_{p'}-1$. Los cortes de los dos haces, salvo
$C$, cuestan respectivamente $M-P$ y $M-P'$. Se tiene
$$
 M\le P+P',\qquad 2P,2P'\le M+u .
$$
Así $2P=M+O(1)$ y lo mismo para $P'$. El saldo para cortes
fuera de los dos haces y para $\delta$ no supera $u$.
Fuera de $C$, en cada haz las masas de los grupos vistos desde
el centro son dos salvo $O(1)$ grupos de masa $O(1)$.
En efecto, la suma de los excesos sobre dos, con signo, es
$M-2P$ o $M-2P'$, y a lo sumo $u$ grupos tienen masa uno.

Para cualquier otro punto $x$, las rectas por él que evitan los
dos centros cubren masa al menos $M-O(1)$. Si está en $C$, cubren
todos los exteriores. Si está fuera, solo se pierden los grupos
de los dos haces que lo contienen. Como esas rectas suman a lo
sumo $u$ en cortes, no puede haber un tercer peso cinco. En efecto,
cada recta por él salvo las que contienen unitarios tendría corte
positivo, y el total cubierto sería $O(1)$.

Ahora (1) da
$$
 R=\#\{L:w_L\ge5,\ p,p'\notin L\},\qquad q_4\le P+P'+R+1 .
$$
Aquí se usa que las rectas de los dos haces, incluida $C$,
son $P+P'+1$ y tienen masa al menos seis.
Si hay algún peso tres o cuatro, aplicando la cota de cobertura a
ese punto se obtiene $3(R+u)+u\ge M-O(1)$. Resultan
$R\to\infty$ y $q_4\le4R+O(1)$.
Si no lo hay, debe existir al menos un unitario. La misma cota en
ese punto da $5(F+1)+u\ge M-O(1)$.
Además $M\ge K$ y $M\le2K+O(1)$ por (4).
En este caso $g\ge P+P'-O(1)$ por la cuenta de grupos de masa dos.

Por lo tanto solo necesitamos los dos regímenes siguientes.

* **I.** Hay algún punto de peso tres o cuatro. Se tiene
  $R\to\infty$ y $q_4\le4R+O(1)$.
* **II.** Fuera de los pesos cinco hay solo unitarios y dobles.
  Se tiene $F\ge K/7$, $R\ge0$, $q_4\le2K+R+O(1)$, desde cierto
  término. Si $q_4$ está acotado, hay un solo peso cinco y $R\ge1$.
  En efecto con dos pesos cinco se tendría $g\to\infty$ y
  $\delta\le u$.

## 6. Alternar cortes uno con huecos

Retengamos $j=g-G$ cortes uno. Disponemos de $h_0=\delta+G$
huecos. Un conjunto de $j_0$ cortes uno, cada uno seguido de
un hueco, aporta $j_0$ tramos de ancho dos. Las caídas entre ellos
son de dos. Si siguen cortes grandes, de longitud al menos dos,
el paso al primero da una caída de uno más su longitud.

Ordenaremos los cortes grandes por tamaño. Podemos intercalar
un hueco en cada una de las primeras $l-1$ separaciones entre
ellos. Usaremos siempre un segmento inicial de esas separaciones.
El hueco agrega uno al ancho que precede y uno a la caída
correspondiente. En las corridas de cortes grandes iguales se
obtienen pares $(v,v)$ o $(v+1,v+1)$ salvo las transiciones.
Así se mantienen las condiciones geométricas del §3.

### Régimen I

Hay al menos un corte grande, el de la recta entre $p$ y un punto
de peso tres o cuatro. Tomemos inicialmente
$$
 G=\max(0,\lceil(g-\delta)/2\rceil),\qquad
 D=h_0-j=\delta+2G-g\ge0 .
$$
Usemos todos los $j$ pares alternados antes de los cortes grandes.
Si $D\le l-1$ intercalemos los huecos sobrantes como acabamos
de indicar. En caso contrario sobran solo $O(1)$ huecos después
de esas intercalaciones, por (4) y porque $D\le1$ si $g\ge\delta$.
Formemos con los sobrantes grupos de dos a cuatro y coloquémoslos
al principio de todo, extendiéndolos como en el §2. Si sobra un
solo hueco, deshagamos una intercalación para obtener una pareja.
El paso de un grupo al primer par alternado produce una caída de
uno más el tamaño del grupo.

Solo si $D=l=1$ falta una intercalación que deshacer. En tal caso
$j>0$, pues si $j=0$ se tendría $K=1$. Aumentemos $G$ en uno
y disminuyamos $j$ en uno. Los tres huecos libres forman una terna.

Se tiene $Y=q_4+O(1)$ y $Z\ge q_4+R$.
Además $Y\ge\lceil3X/2\rceil$. En efecto, si $G$ inicial es positivo,
$$
           2G\le g-\delta+1\le q_4+2-l .
$$
Para $l\ge2$ esto basta. Para $l=1$ y $D=0$ se puede quitar el
uno añadido por redondeo. En el ajuste $D=l=1$ aumentan $Y$ en
dos y $G$ en uno respecto a sus valores sin extensión, de modo
que $Y\ge2X-1$. Esto basta si $X\ge2$ y para $X=1$ se tiene
$Y=q_4+2\ge3$.

Si $Y$ está acotado, las piezas pequeñas bastan ya que
$Z\to\infty$. Si $Y\to\infty$, se tiene
$Z\ge5Y/4-O(1)$ y aplicamos el §2 con $\epsilon=1/8$.
En ambos casos sobran treses en cantidad divergente. Podemos
usarlos en los cruces cortos del §3. Completamos las edades
y el déficit como al final del §4.

### Régimen II

Si $q_4$ está acotado, tomemos $G=0$.
Si $q_4\to\infty$, tomemos
$$
                 G=\max(0,\lfloor(g-\delta)/2\rfloor-1).
$$
Se tiene $2G\le q_4$ en ambos casos por (1).
Conservaremos todas las alturas de los huecos, sin extenderlos.
Por tanto
$$
                       X=G,\qquad Y=q_4,\qquad Z=Y+R.                \tag{5}
$$

Alternemos tantos cortes uno y huecos como sea posible, antes
de los cortes grandes. Si faltan huecos hay solo $O(1)$ cortes
uno sin pareja. Esto sigue de la elección de $G$ y, para $q_4$
acotado, de $g-\delta\le q_4+1$. Si sobran huecos, los
intercalamos entre los cortes grandes hasta donde sea posible.
Quedan solo $O(1)$ por (4). Pongamos los $z_*$ índices sueltos
de cualquiera de las dos clases al principio de todo.
Si $z_*=1$ deshagamos un par alternado para pasar a tres sueltos,
o una intercalación para pasar a dos.
La única situación con $z_*=1$ sin poder realizar ninguno de
esos cambios requiere atención aparte.

Si $z_*\ge2$, sus primeras columnas forman un rectángulo de ancho
$z_*$ y altura $W-z_*$ con una parte adicional de área $O(1)$
encima. Marquemos toda esa parte. En el rectángulo usemos la regla
de los rectángulos cortos del §3, gastando déficit en lugar de
treses. Si ambos lados miden al menos cinco se puede también
usar el relleno sin déficit ni treses. Las nuevas marcas solo
pueden acortar doses a unos en la fila superior y el coste en
déficit es $O(1)$. El borde izquierdo del resto del tablero sigue
sin marcas, por lo que la yuxtaposición horizontal preserva estas
edades. Si $z_*=0$ no hay tales columnas.

El resto satisface las condiciones del §3, con una salvedad.
Si no hay cortes grandes, el último par alternado termina a
altura uno. Separemos esa pieza de dos por uno y marquemos
su celda derecha. Su borde izquierdo tiene edad uno, así que
no acorta edades en la región a su izquierda. Cuesta una unidad
de déficit y tras separarla la última altura es tres. El número
de pares tiende a infinito en este caso, pues $W\to\infty$.

### Un índice suelto

Consideremos ahora la salvedad de $z_*=1$ sin pares alternados
ni intercalaciones. Un único hueco libre sin cortes uno habría
podido intercalarse, ya que con $l\le1$ tendríamos $K\le1$.
Por lo tanto $j=1$, $h_0=0$, es decir $g=1$, $\delta=G=0$.
Hay al menos dos cortes grandes. Pongamos uno de tamaño mínimo
$c$ justo antes del único corte uno, ambos al final de la lista,
dejando ordenados los restantes. Se obtiene al final un tramo
de ancho $c$ y altura uno. Marquemos su última celda y luego cada
tercera hacia la izquierda. Las edades no superan dos y el
déficit de la pieza es a lo sumo $2\lceil c/3\rceil$.
El tablero restante cumple las condiciones del §3, con altura
final $c+1$. Para que un posible acortamiento en el contacto
quede fijado de antemano, reservemos una franja derecha del
último tramo a toda su altura. Si el ancho del tramo es menor
que cinco, reservémoslo entero. Si es al menos cinco, reservemos
un ancho entre cinco y nueve dejando un ancho nulo o de al menos
cinco. Llenemos la franja como en los rectángulos cortos del §3,
sin treses. Esta parte tiene área $O(m)$.
Solo puede cambiar de dos a uno la edad vecina al primer lugar
de la fila de altura uno. La franja tiene su borde izquierdo
positivo incluso después del cambio.

Queda un saldo de déficit de orden al menos $K$. En efecto,
$c\le K/(l-1)$. Para $l\ge7$, $2\lceil c/3\rceil\le K/9+2$,
mientras que $F\ge K/7$. Para $l\le6$, se tiene $P\le g+l+u$
acotado y hay un único peso cinco por el §5. Existen al menos
dos unitarios. Desde cada uno, las rectas que evitan $p$ cubren
masa al menos $K$ con cortes de suma a lo sumo $A\le P$.
Cada una cubre masa a lo sumo cinco más su corte. Así
$F\ge2K/5-O(1)$. La fila de ancho $c$ en realidad cuesta a lo
sumo $\lceil c/3\rceil+1$, porque cada marca salvo quizá la
primera da un uno a su izquierda. Esto deja el saldo afirmado.

### Completar en el régimen II

En todos los casos tenemos las condiciones del §3 en la parte
libre, sin gasto de treses y con saldo de déficit al menos $c_0K$
para alguna constante $c_0>0$. Todos los gastos fijos del §3 se
hacen en déficit. Si $Y$ está acotado, $X=0$ y $Z\ge Y+1$.
Usemos la pieza del §2 con $Y$ cuatros y $Y+1$ treses, cuyo
déficit es acotado en esta subsucesión.

Si $Y\to\infty$ y $R\ge Y/4$, basta el §2 con $\epsilon=1/8$,
pues $X\le Y/2$. Queda el caso $R<Y/4$. Por el §5,
$Y\le2K+R+O(1)$ implica $Y\le3K$ desde cierto término.
Tomemos la pieza fija de máximo cuatro del §2 con $v$ cuatros,
a lo sumo $v-1$ treses y déficit $f$. Usemos
$N=\lfloor\alpha Y\rfloor$ copias, con $\alpha>0$ fijo tan chico
que $\alpha v\le1/4$ y $3\alpha f<c_0/2$.

Quedan $Y'=Y-vN\ge3Y/4$ cuatros y al menos $Y'+N$ treses.
Como $X\le2Y'/3$, usemos el §2 para $X,Y'$ con
$\epsilon=\alpha/2$. No se excede el presupuesto de treses.
Las piezas de déficit positivo usaron menos de la mitad del
saldo de déficit.

Todos los parámetros de las listas finitas de piezas pueden
elegirse antes que $L,J$ en la reserva del §3. En particular
$c_0$ se puede fijar independientemente de $J$, porque los gastos
$O_J(1)$ son despreciables frente a $K$. Todas las áreas utilizadas
fuera de los rectángulos de relleno y de las piezas neutras
son $o(H)$ por $b=2$, (2) y $F=O(m)$. Completemos las cuentas
de treses y déficit con las piezas individuales de doce por seis
y ajustemos el número de marcas por el §3. Esto realiza (2) y
agota los casos. $\square$

## 7. Alcance

En el tablero ordinario de cuatro caídas con $e\to\infty$, una
sucesión de contraejemplos debe tener $F_2/H\to0$. Por el §1
esto deja como límite de $q/H$ solo $[3]^2/9$. En efecto, si
un tipo con lado dos tiene peso positivo en el límite, una cantidad
de orden $H$ de rectas de masa a lo sumo seis contiene un doble.
No se resuelve aquí la realización del límite con dos empates
simultáneos, los exteriores acotados ni los pesos mayores que cinco.


## 8. Ejemplos auxiliares

El [programa](control_cuatro_caidas_con_dobles.py) verifica las
piezas pequeñas por distancias directas y arma tres tableros
completos. Usá Python 3.10 o posterior con aserciones activas.
El [registro](cuatro_caidas_con_dobles.log) se reproduce con

~~~sh
python3 -B control_cuatro_caidas_con_dobles.py | diff - cuatro_caidas_con_dobles.log
~~~

En cada ejemplo se indican las rectas de más de dos puntos.
Las demás son parejas.

* A usa 720 dobles y tres triples. Cada triple se une a los
  dobles por ternas que corresponden a un emparejamiento perfecto
  distinto de la factorización circular. Se omiten 1 080 cortes
  uno y se agrupan los huecos en 360 cuaternas y una terna.
* I usa 720 dobles, dos triples y un peso cinco, con solo parejas.
  Se alternan 720 cortes uno y otros tantos huecos. Hay un hueco
  intercalado entre los dos cortes de longitud dos.
* II usa 721 dobles, dos unitarios y un peso cinco, con una única
  terna de dobles. Se alternan 720 pares y quedan tres índices
  sueltos al comienzo. Se verifica también la última pieza de dos
  por uno.

Se comprueban la recurrencia de edades en cada celda y todos los
coeficientes del ideal por alturas de sus columnas, contra el
numerador de la geometría. Los tres tableros suman 3 129 143
celdas. El control no interviene en la prueba.
