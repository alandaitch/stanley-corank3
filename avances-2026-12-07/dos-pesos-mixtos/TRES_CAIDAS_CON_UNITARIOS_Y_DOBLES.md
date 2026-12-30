# Tres caídas con unitarios y dobles

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado y cantidades

**Teorema candidato a mano.** Sea $N$ de rango tres sin lazos con
$u$ clases paralelas de tamaño uno y $b$ de tamaño dos, sin otros pesos.
Supongamos que los unitarios no son colineales y que cada recta deja
al menos seis puntos de la simplificación fuera. Sean $r=u+2b-3$
y $h$ el vector del complejo de independencia de $N^*$. Si
$$
              h_{r-3}\ge h_{r-4},\qquad h_{r-3}>h_{r-2},\qquad u\ge224 ,
$$
entonces $h$ es una O-sucesión pura.

Se puede sustituir $u\ge224$ por cualquiera de las dos condiciones
siguientes, con la notación de abajo.

1. $K\ge104$ y $F\ge W+K$.
2. $u\ge2K+16$.

El peso de cada punto es el tamaño de la clase paralela.
Para una recta $L$ escribimos $i_L,l_L$ para sus cantidades de unitarios
y dobles. Ponemos
$$
\begin{aligned}
 &w_L=i_L+2l_L,\quad c_L=(w_L-5)_+,\quad W=u+2b-5,\quad
 \delta=W-\sum_L c_L,\\
 &B=\max_L c_L,\quad K=W-B,\quad D=W+K,\qquad
 F=\sum_{x\text{ unitario}}(f_x-1),
\end{aligned}
$$
donde $f_x$ es el número de rectas por $x$. Tenemos $K\ge6$ si $B>0$.
Si $B=0$ y alguna de las tres hipótesis numéricas vale, también
$K\ge6$. Por [Diferencias](DIFERENCIAS.md), §2,
$\delta=h_{r-3}-h_{r-4}\ge0$. Sea
$$
 H=h_{r-3},\quad k=H-h_{r-2},\quad C=h_{r-2}-h_{r-1},\quad
 J=h_{r-1}-h_r,\quad T=h_r .
$$
El caso complementario $k\le0$ se trata por separado en los resultados
de dos caídas con estos pesos, algunos asistidos por cómputo.
Aquí demostramos directamente el caso $k>0$.

Escriba $m_j$ para el número de rectas de masa $j$ y $m_{\ge j}$ para
las de masa al menos $j$. Defina $M=J-2C+k$ y $S=T-C-M$, como en
[Contacto y tres caídas](CONTACTO_Y_TRES_CAIDAS.md), en adelante CT.
Por la fórmula de diferencias y el coeficiente de grado $r+2$ del
numerador completo,
$$
\begin{aligned}
 &k=m_{\ge5}-1-\delta,\qquad C=2k+m_4+\delta,\qquad M=m_3,\\
 &F=2T-J=M+2S+k,\qquad
 H=4C+2M+S=4C+(3M+F-k)/2 .                              \tag{1}
\end{aligned}
$$
En particular $C\ge2k$ y $M\ge0$. Para el numerador completo se usa
el conteo de Diferencias incluyendo las contribuciones de los puntos
hasta grado $r+2$. El conjunto vacío solo cambia el grado $r+3$.

### Las incidencias de unitarios

Sumamos sobre todas las rectas, incluidas las de dos puntos. Se tiene
$\sum(i_L-1)_+\ge2u-3$. En efecto, se empieza por tres unitarios
independientes y cada nuevo unitario ve a los anteriores en al menos
dos rectas distintas. Por tanto
$$
 F-M\ge \sum(i_L-1)_+-u\ge u-3.
$$
Para acotar $F-M-k$ observamos además que
$i_L-[w_L=3]-[w_L\ge5]\ge(i_L-1)_+$ salvo en las rectas sin unitarios
de masa al menos cinco. En éstas el lado izquierdo vale $-1$ y se paga
un corte positivo. Excluida una recta de corte $B$, hay a lo sumo $K$
cortes positivos. Con (1) obtenemos
$$
                 F\ge M,\qquad 2S\ge u-3-K,\qquad k-F\le K.          \tag{2}
$$
Si la recta excluida tiene unitarios se gana uno en la segunda cota.

## 2. El tablero y dos formas de completarlo

Construimos el tablero $E$ del §2 de
[Nueve unitarios](NUEVE_UNITARIOS.md), abreviado NU, con los presentes
$W,c_L,\delta$. Del triángulo de celdas enteras no negativas $x+y<W$
se quitan los subtriángulos $x\ge a$, $y\ge W-a-c_L$ para intervalos
$[a,a+c_L)$ disjuntos en $[0,W)$. Se deja un corte máximo a la derecha
si hay alguno. Las cantidades por grado son las diferencias de $h$
hasta $r-3$, aplicando Diferencias. Se tiene
$$
 H=|E|=\binom{W+1}2-\sum_L\binom{c_L+1}2\ge WK/2
$$
porque $c_L\le B$ y $\sum c_L\le W$. El ancho no excede $K$, la altura
no excede $W$ y están completos tanto el triángulo $x+y<K$ como el
rectángulo $x<K,\ y<B$.

Llamamos edad de una celda al número mínimo de pasos hacia arriba o
hacia la derecha necesarios para alcanzar una marca. El argumento de
sombras de Diferencias, §3, muestra que basta realizar el histograma
$$
              (T,J,C,k)=(C+M+S,\ 2C+M-k,\ C,\ k).
$$
En efecto, a cada marca $(x,y)$ se le asocia un maximal con exponentes
$(x,y,r-x-y)$. Hasta tres aplicaciones de la sombra corresponden a
las celdas de edad a lo sumo cero, uno, dos y tres respectivamente,
y se llega al tablero entero. Más abajo se recuperan los grados por el
cierre hacia abajo del tablero.

Las cantidades $C,M,S,k,F$ son aditivas para cualquier unión de piezas
cuyas edades se conserven. Llamaremos protegida a una pieza rectangular
si sus bordes superior y derecho solo tienen edades cero o uno, y sus
edades se realizan con las marcas internas. Una celda de edad uno ya
tiene una marca vecina. Para edades dos o más están dentro las dos
sucesoras, de modo que por inducción no hay cambios al añadir marcas
exteriores.

Usamos la cuadrícula de cuadrados de dos por dos con ambos orígenes
pares. Sean $q$ la cantidad de cuadrados completos, $L=H-4q$ la pérdida
y $a$ la cantidad de cuadrados incompletos con una o tres celdas.
Tenemos
$$
        L\le D,\qquad 8(q-C)=F-k+3M-2L.                              \tag{3}
$$
La primera cota sale por parejas de filas, sumando las diferencias de
anchos y a lo sumo dos celdas por pareja. La segunda es (1).
Para las pruebas que usen $a$ elegimos el orden de
[Ajustes de sombras](AJUSTES_DE_SOMBRAS.md), AS, §2. Si $o$ es
el número de cortes impares,
$$
        2a=|o-\delta-(W\bmod2)|\le K+2,                               \tag{4}
$$
pues $o+\delta\le K+1$. Una celda suelta marcada aporta una unidad
de $S$, un dominó con la celda superior o derecha marcada una de $M$
y un cuadrado completo con la superior derecha marcada una de $C$.
Las otras cantidades entre $S,M,C,k$ valen cero en cada caso.

### Completar con colores

Supongamos realizadas todas las edades tres y dos en un ideal de orden
$I\subseteq E$ usando piezas protegidas. Denotemos por $M_0,F_0$ las
sumas de esos parámetros en $I$. Basta que
$$
                         M\ge M_0,\qquad F-F_0\ge D-2 .               \tag{5}
$$
En efecto, falta realizar $J'=M-M_0$ edades uno y $T'$ marcas con
$2T'-J'=F-F_0$. En $E\setminus I$ se pueden marcar las celdas de un
color $x+2y\bmod3$ y luego las no cubiertas en un paso. Sumando en
los tres colores se usa a lo sumo $|E\setminus I|+D$ marcas, pues solo
falta alguna sucesora en el extremo de una fila o columna, con a lo
sumo una adición por extremo. Eligiendo el mejor color no se pasa de
$T'$ por (5) e integridad. Se puede marcar hasta llegar a $T'$ ya que
$J'\ge0$.

### Completar con dominós

Supongamos realizadas todas las edades tres en piezas protegidas que
ocupan cuadrados completos. Tras descontar las piezas, queden cantidades
$C',M',S'$ y $q'$ cuadrados completos. Basta
$$
             0\le C'\le q',\qquad M'\ge0,\qquad S'\ge a.              \tag{6}
$$
Se toman $C'$ cuadrados ordinarios. Lo restante se divide en dominós
salvo $a$ sueltas, una por cada cuadrado de cardinal impar. Se desarman
dominós hasta llegar a $S'$ sueltas, lo cual permiten la paridad y el
área restante $2M'+S'$.

## 3. Piezas

La tabla contiene trece piezas protegidas de ocho por ocho. Se dan las
filas de edades de arriba abajo, con marcas en los ceros. Todas dan
$C=19$ y por ello ganan tres unidades de $C$ frente a sus dieciséis
cuadrados ordinarios. Para comprobarlas, cada entrada positiva es uno
más el mínimo de sus vecinas superior y derecha, ignorando las ausentes.
Los bordes superior y derecho tienen entradas a lo sumo uno.

| $k$ | $F$ | $M$ | Filas |
|---:|---:|---:|---|
| 0 | 0 | -8 | 10101010 21212121 21021010 10110121 21221210 21021021 10110110 21221221 |
| 1 | 1 | -8 | 10101010 21212121 32210210 21021021 10110110 21221221 10101010 21212121 |
| 2 | 2 | -8 | 10101010 21211021 32210110 32101221 21012210 21021021 10110110 21221221 |
| 3 | 0 | -7 | 10101010 21212121 32103210 21011021 32122110 21021021 10110110 21221221 |
| 4 | 1 | -7 | 10101010 21212121 32210210 32101321 32102210 21011021 10110110 21221221 |
| 5 | 2 | -7 | 10101010 21212121 32210210 32101321 32102210 21011021 32110110 21021221 |
| 6 | 0 | -6 | 10101010 21212121 32210210 32101321 21011010 32122121 21010210 32121321 |
| 7 | 1 | -6 | 10101010 21212121 32210210 32101321 32102210 21013321 10110210 21221321 |
| 8 | 2 | -6 | 10101010 21212121 32210210 32101321 32102210 32103321 21011010 32122121 |
| 9 | 0 | -5 | 10101010 21212121 32321010 32102121 21013210 32110321 21021210 32132321 |
| 10 | 1 | -5 | 10101010 21212121 32210210 32101321 21012210 32123321 21033210 32110321 |
| 11 | 2 | -5 | 10010010 21121121 32232210 32103321 21013210 32110321 21021210 32132321 |
| 12 | 3 | -5 | 10101010 21212121 32323210 32100321 21011210 32122321 03233210 13210321 |

De aquí sale la flexibilidad que se usará dos veces. Para $p$ piezas
y cualquier $0\le k\le12p$ se pueden conseguir en conjunto
$$
               C_0=19p,\quad -8p\le M_0\le-5p,\quad
               F_0=\max(k\bmod3,k-9p).                              \tag{7}
$$
Si $k\le9p$, se usan múltiplos de tres hasta nueve y una pieza con el
resto añadido cuando haga falta. Si $k>9p$ se parte de nueve por pieza
y se reparte el exceso con capacidad tres por pieza.

Otras piezas que usaremos son las tres primeras de CT, §6.
En cuatro por cuatro se obtiene $k=1,2$ con $C=4$ y en cuatro por seis
se obtiene $k=3$ con $C=6$, siempre con $M=S=0$. La cuarta pieza de CT
da $k=4$ y $C=6$ también con $M=S=0$. La pieza de tres por tres de esa
nota, de filas $100,210,321$, da $k=1,C=2,M=0,S=1$.

Finalmente, en cuatro filas y $j+2$ columnas, $j\ge2$, usamos de derecha
a izquierda las columnas siguientes, cada una leída de arriba abajo.
$$
             0101,\quad 1212,\quad
             \underbrace{0123,\ldots,0123}_{j-1},\quad 1230 .
$$
El mismo criterio local de la tabla comprueba la protección. Por conteo
se tiene $k=j,C=j+2,M=S=0$. Se permite transponer las piezas.

## 4. Si $K\ge104$ y $F\ge D$

Ponga
$$
 p=\max\left(
       \left\lceil k/12\right\rceil,\,
       \left\lceil(C-q)/3\right\rceil,\,
       \left\lceil(k-F+D-2)/9\right\rceil
       \right).
$$
De (2) y (3),
$$
 p\le\max(\lceil k/12\rceil,\lceil D/6\rceil),
$$
pues $(C-q)/3\le(2D+K)/24$ y $K\le D/2$. Hay por lo menos
$p$ cuadrados completos de ocho por ocho con orígenes en la cuadrícula
de paso ocho. En efecto, cada celda a la que se pueda avanzar siete
lugares a la derecha y siete arriba permaneciendo en $E$ pertenece a
uno completo. Se pierden a lo sumo $7D$ celdas. Además
$$
       H\ge KD/4\ge26D,\qquad H\ge15k/2,
$$
la segunda por (1). Entonces $H-7D\ge64p$. Para el término en $k$ basta
$13H/45\ge7D+64$, que se sigue de $D\ge208$.

Si $C\ge19p$ elegimos $p$ de esos cuadrados formando un ideal y usamos
(7). Completamos el ideal con $C-19p$ cuadrados ordinarios, agregando
en cada paso uno mínimo disponible. Hay espacio porque $C-3p\le q$.
Ahora (5) se cumple por la definición de $p$, por $F\ge D$ y porque
$M_0\le0$. Esto da el resultado.

Si $C<19p$, necesariamente $p=\lceil k/12\rceil$. En caso contrario
alguno de los dos últimos términos que definen $p$ es positivo, luego
$F\le2D+k$ por (3). Usando $M\le F$ y $k\le C/2$,
$$
 H\le4C+2F-k/2\le19C/4+4D
    <(19/4)\cdot19(D/6+1)+4D<26D,
$$
imposible. Así $2k\le C<19(k+11)/12$, de donde $k\le41$, $p\le4$
y $C\le75$. En particular $F\ge H/2-2C\ge D+k+3$ y $q>C$.

Para $k\ge2$ use las piezas de cuatro filas de CT en una misma franja
desde el origen. Tome $\lfloor k/4\rfloor$ piezas con cuatro treses y
una del resto si hay resto. Ocupan a lo sumo 66 columnas y entran en
el triángulo de lado $K$. Gastan a lo sumo $2k$ unidades de $C$, pues
si el resto es uno hay una pieza de cuatro que ahorra dos. Prolongue
el ideal con cuadrados ordinarios hasta llegar a $C$. Se tiene
$F_0=k,M_0=0$. Para $k=1$ basta la pieza de tres por tres si $C=2$,
y si $C=3$ se agrega un cuadrado ordinario a la derecha apoyado en el
eje horizontal. Si $C\ge4$ se usa la pieza correspondiente de cuatro por
cuatro y se completa como antes. Se cumple (5) en todos los casos.

## 5. Si $u\ge2K+16$

Hay un corte positivo pues de otro modo $u\le W+5=K+5$. Fije una
recta $A$ de corte $B$ y escriba $i,l$ para sus unitarios y dobles,
$v,z$ para los exteriores. Sea $d=v+z\ge6$ el número de puntos
exteriores. Entonces
$$
 v\ge1,\quad K=v+2z,\quad i\ge2K+16-v,\qquad D=i+2l+2K-5 .
$$
Usamos las cotas
$$
\begin{aligned}
 k&\le\min\left(\binom d2,K(K-1)/4\right),\\
 F&\ge\max\left(id-\binom d2,(i-1)K/4\right)+v(i+l-1),\\
 M&\ge v(l-d+1).
\end{aligned}                                                       \tag{8}
$$
Cada recta de masa al menos cinco distinta de $A$ tiene masa exterior
al menos tres y dos o más puntos exteriores. Usa al menos una pareja
exterior y al sumar los productos de los pesos de sus parejas exteriores
se obtiene al menos dos. Las dos cotas de $k$ siguen de (1).
Por cada unitario de $A$, los $d$ exteriores se reparten en sus rectas
distintas de $A$. Cada pérdida de un grupo frente a $d$ se cobra a una
pareja exterior y no se repite entre los unitarios de $A$. También la
masa de cada grupo es a lo sumo cuatro más el corte de su recta. Las
rectas externas por los unitarios de $A$ pagan en total a lo sumo $K$
en cortes. Esto da las dos alternativas de la segunda línea.
Por cada unitario exterior hay por lo menos $i+l$ rectas hacia $A$ y
de las que van a dobles a lo sumo $d-1$ tienen un segundo exterior.
Esto completa (8).

**Margen de cuadrados.** Se tiene $F-k+3M-2D\ge32$. Para $v\ge4$,
por (8) y $M\ge0$ el lado izquierdo alcanza
$$
       (i-K-16)K/4+(v-2)i+(v-4)l-v+10\ge32 ,
$$
pues $i\ge K+16$. Para $v\le3$ el lado izquierdo alcanza
$$
 i(d+v-2)+(4v-4)l-d(d-1)-v(3d-2)-4K+10
 \ \ge\ 3d^2-13d+3\ \ge\ 32 .
$$
En la primera desigualdad de esta línea se usaron $i\ge4d+7$,
$K\le2d$ y $d\ge6$. En consecuencia $q\ge C+4$ por (3).
Por (2) y (4), $S\ge a+6$, pues $A$ tiene unitarios. Si $k=1$
tenemos incluso $S\ge(u-4)/2\ge a+8$ por $F-M\ge u-3$.

**Colocación.** En $x<K,\ y<B$ hay $\lfloor K/4\rfloor$ franjas
verticales de cuatro columnas, cada una de altura par
$h_0=2\lfloor B/2\rfloor\ge K+10$. Así
$$
      \lfloor K/4\rfloor(h_0-2)\ge(K-3)(K+8)/4\ge k .
$$
Para $k\ge2$ repártalo en este orden, llenando cada franja hasta
$h_0-2$ antes de usar la siguiente. Una franja que toma $j\ge2$ usa
la pieza transpuesta del final del §3. Si $j$ es impar marque además
la siguiente fila de cuatro celdas para completar la alineación. Solo
la última franja puede requerir esto. Si esa última toma uno, use la
pieza de cuatro por cuatro de CT con $C=4$. Siempre se consumen a lo
sumo $2k$ unidades de $C$, pues en el último supuesto hubo una franja
anterior con $j\ge4$. Los cuadrados completos ocupados no exceden en más
de uno el consumo de $C$ y se usan a lo sumo cuatro unidades de $S$.
Si $k=1$, use en un cuadrado de cuatro por cuatro la pieza de tres por
tres y marque sus siete celdas complementarias. Consume $C=2,S=8$
y ocupa cuatro cuadrados. En todos los casos se completa por (6).

## 6. Si $u\ge224$

Basta considerar $K\ge104$ y $F<D$, por los §§4 y 5.
Elija ahora $A$ con un número máximo $i$ de unitarios. Escriba $l,v,z$
como en el §5 y sea $K_A=v+2z$. Si $i\le8$, contando masas exteriores
a cada unitario se tiene
$$
            4F\ge uW-\sum_L i_L c_L\ge(u-i)W ,
$$
que contradice $F<D$. Tenemos por tanto $i\ge9$ y la recta tiene
corte positivo. Como en (8),
$$
 F\ge(i-1)K_A/4+v(i+l-1).
$$
Si $v\ge2$, la diferencia entre esta cota y $W+K_A$ es
$$
        (i-9)K_A/4+(v-1)i+(v-2)l-v+5\ge0,
$$
también imposible. Como los unitarios no son colineales, $v=1$.
Así $i=u-1$ y
$$
                    l>(i-9)K_A/4+4>53K_A .
$$
Ninguna otra recta puede tener masa mayor que $K_A+2$. Entonces $A$
es de masa máxima, $K=K_A$, $d=(K+1)/2$, $z=(K-1)/2$ y
$$
   k\le\binom d2\le K^2/8,\qquad
   C\ge lz-\binom d2>20K^2,\qquad
   F\ge(i-1)K/4+i+l-1\ge W/2+50K.                                   \tag{9}
$$
Para la cota de $C$ contamos rectas hacia los dobles de $A$ desde los
dobles exteriores. La pérdida al agrupar se cobra a parejas exteriores
y cada recta tiene masa al menos cuatro. En (1) se cuenta por lo menos
$m_{\ge4}-1$ en $C$ porque $k>0$.

**Dos tipos de piezas.** Con $p=\lceil k/9\rceil$ use (7) para realizar
$k$ con $F_0\le2$. Tras descontar estas piezas, queden
$C',M',S',F'$ y $q'$ cuadrados completos. Se tiene
$$
  M'\le M+8p,\quad M'\ge0,\quad F'\ge W/2+50K-2,\quad
 2S'=F'-M',\quad 8(q'-C')=F'+3M'-2L .
$$
Para subir el saldo $S'$ hasta $a$ basta usar
$$
                j=\left\lceil (M'-F'+2a)_+/8\right\rceil
$$
piezas que aporten cada una $M=8,S=-4,k=F=0$. Se obtiene tal pieza
en ocho por catorce con el rectángulo de seis por doce de AS, §3, abajo
a la izquierda y cuadrados ordinarios en la franja restante de dos
filas y dos columnas. El rectángulo interno tiene 19 marcas y 15 edades
dos, y la protección de AS vale con los diez cuadrados añadidos. Es
una pieza protegida con $C=25$ que ocupa 28 cuadrados.

Por (4), (9) y $L\le D$ se tiene $F'\ge2a+8$ y
$4F'\ge2L+6a+24$. Si $j>0$ resulta
$$
             8j\le M',\qquad 3j\le q'-C' .
$$
Si $j=0$, la primera sigue siendo cierta. Para la segunda hace falta
ver que $q'\ge C'$. En este caso usamos
$$
 F'+3M'-2L\ge F-2+3(l-d+1)-2D
          \ge (i-1)K/4-i-3d-4K+10>0
$$
por (8), con $v=1$, y $i\ge223,\ K\ge104$.

Hay espacio para todo. En efecto
$$
 p\le K^2/72+1,\qquad j\le p+(2a+2)/8+1,\qquad
                         p+j\le K^2/20 .
$$
La segunda cota usa $F\ge M$. Hay al menos
$\lfloor K/8\rfloor\lfloor B/14\rfloor\ge K^2/20$ emplazamientos
disjuntos de ocho por catorce alineados, pues $B=i+2l-5>106K$.
Se puede usar uno por pieza. El consumo $19p+25j$ no pasa de $C$
por (9). Quedan $M'-8j\ge0$, $S'+4j\ge a$ y
$0\le C'-25j\le q'-28j$. El criterio (6) termina la construcción y
la prueba. $\square$

## 7. Control auxiliar

El [control](control_tres_caidas_con_unitarios_y_dobles.py) lee directamente
la tabla del §3 y verifica las edades, incluidas las protecciones.
También comprueba los 60 701 repartos de (7) con hasta cien piezas,
las franjas hasta $j=400$, las otras piezas y muestras de las
desigualdades de enteros en los §§4 a 6. Las muestras son de parámetros
numéricos y no requieren realizabilidad por una matroide. El programa
no interviene en la prueba. Se puede reproducir el
[registro](tres_caidas_con_unitarios_y_dobles.log) desde la carpeta
de la nota con Python 3.10 o posterior y las aserciones activas.

~~~sh
python3 -B control_tres_caidas_con_unitarios_y_dobles.py | diff - tres_caidas_con_unitarios_y_dobles.log
~~~
