# Columnas de cuatro y tres caídas

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

**Teorema candidato a mano.** En un matroide $N$ de rango tres sin
lazos demos a sus puntos simplificados los pesos de sus clases
paralelas. Supongamos que los pesos no superan cuatro. Sean $h$
el vector del complejo de independencia de $N^*$ y $r$ su rango.
Sea $w_L$ la masa de cada recta, incluidas las de dos puntos. Ponga
$$
 W=r-2,\quad c_L=(w_L-5)_+,\quad B=\max c_L,\quad K=W-B .
$$
Llame $R$ a la cantidad de rectas formadas por un cuádruple y un
unitario, sin más puntos. Basta que
$$
       h_{r-3}\ge h_{r-4},\qquad K\ge6,\qquad R\ge10^7 K
$$
para que $h$ sea una O-sucesión pura.

La novedad respecto de [Bandas con edades hasta dos](BANDAS_CON_EDADES_HASTA_DOS.md)
es poder corregir individualmente tres frecuencias de edades,
incluida la de treses. Las nueve piezas del §3 funcionan también en
tableros de ancho seis. En las uniones de regiones se permite que
las edades se acorten. Se cuenta el error y se corrige después.

## 2. Identidades hasta peso cuatro

Llamamos pesados a los triples y cuádruples. Sean $m$ su cantidad
y $e_L$ su número en $L$. Sea $F_i$ la suma del número de rectas
por punto menos uno sobre los puntos de peso $i$, y sean $m_j$ y
$m_{\ge j}$ las cantidades de rectas de masa $j$ y de masa al menos
$j$, respectivamente. Ponemos
$$
\begin{gathered}
  H=h_{r-3},\quad k=H-h_{r-2},\quad C=h_{r-2}-h_{r-1},\quad
  J=h_{r-1}-h_r,\quad T=h_r,\quad F=2T-J,\\
  s=\#\{L:w_L=4,\ e_L=1\},\qquad V=m_4-s,\\
  L_0=m_3+\#\{L:w_L=5,\ e_L=0\},\quad
  D_+=\#\{L:c_L>0,\ e_L=0\},\\
  \tau=1-m+\sum_L(e_L-1)_+,\qquad
  X=F-s-L_0-R,\qquad \delta=h_{r-3}-h_{r-4}.
\end{gathered}
$$

Por [Diferencias](DIFERENCIAS.md), §2, y el numerador de incidencias,
$$
\begin{aligned}
 \delta&=W-\sum c_L,\qquad H=\binom{W+1}2-\sum_L\binom{c_L+1}2,\\
 k&=m_{\ge5}-1-\delta,\qquad C=2k+s+V+\delta-F_4,\\
 J-C&=m_{\ge3}-1-F_3-F_4=L_0+V+D_+-\tau,\qquad F=F_1 .
\end{aligned}                                                        \tag{1}
$$
En efecto se usan las diferencias para $z=5,4,3,2$. En $z=3$
aparece el término de puntos $F_4$, en $z=2$ aparece $F_3+2F_4$.
Para la última identidad, el coeficiente de grado $n-1$ con $n=r+3$
en el numerador es a la vez $3T-h_{r-1}$ y $F_1$. La corrección
del conjunto vacío solo interviene en grado $n$.

Se tienen
$$
 0\le\delta,\tau\le K,\qquad 0\le D_+\le K+1,\qquad
 X\ge-1,\quad -1\le F_4-R\le2K+1,\quad k-R\ge-1-K .                \tag{2}
$$
Las cotas para cortes se obtienen apartando una recta de corte
máximo, tras lo que queda suma de cortes a lo sumo $K$. Para
$\tau$ se usa conexión de los pesados y $e_L-1\le c_L$ si
$e_L\ge2$. En el máximo se quita a lo sumo $m-1$ si $m>0$.
El mismo argumento vale para $\tau_4$ contando solo cuádruples.
Entonces $F_4-R$ es la cantidad de rectas de corte positivo con
cuádruple más $\tau_4-1$. Para $X$, con $i_L$ unitarios en $L$ y
$u$ en total, cada recta contada por $s,L_0,R$ contiene algún
unitario y son conjuntos disjuntos. Como
$F=\sum_L i_L-u$ y $\sum_L(i_L-1)_+\ge u-1$, se sigue la cota.
El último término de (2) se lee de (1).

Al sumar las frecuencias queda
$$
 H=6(k-R)+4R+X/2+2L_0+3s+4V+
       \tfrac52(\delta+R-F_4)+\tfrac32(D_+-\tau).                   \tag{3}
$$
En el tablero B de [Reserva](RESERVA_DE_EDADES.md), §2, con los
cortes en orden creciente tras los huecos, basta obtener las
frecuencias $(T,J,C,k)$ de edades cero a tres. Esto sigue valiendo
con cuádruples porque el primer término del numerador debido a
puntos está en grado $r-1$, después de $r-3$. En detalle se parte
del triángulo $x,y\ge0$, $x+y<W$ y se dejan a altura $W-a-c$ las
columnas de cada corte de ancho $c$ en $[a,a+c)$. Queda área $H$.
Cada marca $(x,y)$ genera el maximal $(x,y,r-x-y)$. Una celda
tiene edad igual al mínimo de pasos arriba o a la derecha hasta una
marca. En grado $r-j$ se cuentan las de edad a lo sumo $j$ con
$x+y\le r-j$. Para $j\le3$ esta restricción de la suma es automática,
y para $j>3$ se obtiene directamente el coeficiente por las rectas.

## 3. Nueve piezas

El fondo en una banda horizontal de altura 24 consiste en columnas
de edades $0,1,2,3$ repetidas seis veces, leídas de arriba abajo.
En un trozo de seis columnas se puede sustituir ese fondo por una
pieza de la tabla. Cada fila del texto da el nombre, la variación
de las cantidades $(J,C,k)$ de unos, doses y treses respecto de
$(36,36,36)$ y las 24 filas de arriba abajo, con dígitos de
izquierda a derecha.

~~~text
a (-5,-3,-2) 000000 001111 112222 223333 333210 321021 321032 321003 032100 132100 232100 332100 003211 000322 100033 211110 322221 033332 132103 232100 332100 321000 321000 321000
b (-4,-3,-2) 000000 111111 222222 333333 003210 113210 223210 333210 000321 000032 111103 222210 333321 321032 321003 321000 321000 321000 321000 321000 032100 132101 232102 332103
c (-3,0,1) 000000 111111 222222 333333 003210 113210 223210 333210 000321 000032 111103 222210 333321 321032 321003 321000 032111 003222 110333 221210 332321 321032 321003 321000
d (-3,2,1) 000000 001111 112222 223333 333210 321021 321032 321003 032110 003221 110332 221210 332321 321032 321003 321000 032111 003222 110333 221210 332321 321032 321003 321000
e (-1,0,1) 000000 111111 222222 333333 003210 113210 223210 333210 000321 000032 111103 222210 333321 321032 100003 211110 322221 033332 132103 232100 332100 321011 321022 321033
f (1,2,2) 000000 111111 222222 333333 321000 032111 103222 210333 321100 032211 103322 211033 322110 033221 100332 211103 322210 033321 132102 232103 332100 321011 321022 321033
g (2,2,2) 000000 111111 222222 333333 321000 032111 103222 210333 321100 032211 103322 211033 322110 033221 110332 221103 332210 103321 213210 323210 033210 132101 232102 332103
h (7,-5,-4) 100000 011111 122222 233333 332100 321011 321010 321010 032110 132101 232100 332100 003211 110322 100033 211110 322221 033332 132103 232100 332101 321010 321010 321010
i (13,-2,-5) 101010 011021 110132 221103 332210 103321 211032 322110 033221 110332 221103 332210 103321 013210 110321 221100 332211 103322 211033 322110 033221 110332 101103 211010
~~~

Se comprueban los valores contando dígitos. Cada celda positiva
tiene una sucesora dentro de la pieza y vale uno más el mínimo de
las edades sucesoras internas. La primera fila tiene edades a lo
sumo uno. En la fila de índice $i$ desde arriba y desde cero, sea
$d=i\bmod4$. La entrada izquierda es al menos $d-1$ y la derecha
a lo sumo $d+1$. Por ello, dejando al menos una columna de fondo
entre piezas, se conservan las edades de piezas y fondo por la
regla local. También se admite un borde lateral del tablero sin
vecinas. La columna intermedia puede proteger a la vez ambos lados.
El borde superior de otra banda de fondo o piezas nunca requiere
protección de la banda de encima.

Las siguientes sumas dan los cambios unitarios en cada sentido,
usando posiciones distintas. Se leen como sumas de vectores, sin
producto.

$$
\begin{array}{c|l}
 (1,0,0)&b+2g+h+2d\\
 (0,1,0)&3e+f+a+2d+i\\
 (0,0,1)&b+e+2g+h+2d\\
 (-1,0,0)&g+f+h+a+2d\\
 (0,-1,0)&3e+c+f+a+d+i\\
 (0,0,-1)&c+f+2h+4d
\end{array}
$$

En particular se necesitan a lo sumo ocho posiciones por unidad.
Se hallaron las piezas por programación dinámica, generando las
filas desde arriba y cada fila desde la derecha. Solo se admite
un cero o el valor positivo si existe y cumple los bordes. Se
maximizaron varias combinaciones lineales de las tres cuentas,
reteniendo para cada fila final un prefijo óptimo. Después se
buscaron sumas enteras de las variaciones obtenidas. Para la prueba
bastan la tabla, la regla local y las seis sumas.

## 4. Cómo cubrir el tablero

Denotemos $k_0=\max(0,k-R)$, $x=\max(0,X)$. Las áreas de referencia
para seis tipos de piezas son las de la tabla. Las últimas tres
columnas dan el aporte por celda.

| Tipo | Área | Unos | Doses | Treses |
|---|---|---|---|---|
| Marcas | $x/2$ | 0 | 0 | 0 |
| Dominós | $2L_0$ | $1/2$ | 0 | 0 |
| Barras de tres | $3s$ | $1/3$ | $1/3$ | 0 |
| Cuadrados | $4V$ | $1/2$ | $1/4$ | 0 |
| Barras de dos por tres | $6k_0$ | $1/3$ | $1/3$ | $1/6$ |
| Columnas de cuatro | $4R$ | $1/4$ | $1/4$ | $1/4$ |

Las cuentas obtenidas con estas áreas difieren de las metas en
a lo sumo $30K$ para el área y $12K$ por coordenada para $(J,C,k)$.
En efecto se aplican (1) a (3), con
$0\le k_0-(k-R)\le K+1$ y $0\le x-X\le1$.

### Bandas completas

El ancho del tablero es a lo sumo $K$ pues se dejó el corte máximo
al final. Bajo las columnas de abscisa menor que $K$ hay un
rectángulo de ancho $K$ y alto $B$ si $B>0$. La altura total es a
lo sumo $W=B+K$. Agrupe las filas de abajo arriba de a 24 y use
en cada grupo el rectángulo con el ancho de su fila más alta.
Si el ancho no alcanza seis, descarte el rectángulo. Se dejan
aparte menos de $60K$ celdas. En efecto por columna sobran a lo
sumo 23, contando también el último grupo incompleto. Los
rectángulos de ancho menor que seis tienen juntos un alto a lo
sumo $K+24$, pues no caben enteros en las primeras $B$ filas.
Esto da $23K+5(K+24)\le48K$.

En orden desde **arriba** use las bandas completas para los
primeros cinco tipos, redondeando cada área hacia abajo al mayor
prefijo que quepa. Cada redondeo pierde menos de $24K$ celdas y
hay espacio para todos por $4R\ge4\cdot10^7 K$. Las bandas de
abajo quedan para columnas de cuatro, con una diferencia de área
de a lo sumo $210K$ respecto de $4R$. Marque todas las celdas
apartadas.

Los dominós y las barras de tres son verticales, de marca superior.
Para los dos tipos siguientes se usa
[Reserva](RESERVA_DE_EDADES.md), §4. Para los cuadrados, en ancho
impar se cubren siete columnas con dos copias de la segunda pieza de doce
por siete de [Dos diagonales](DOS_DIAGONALES_Y_EDAD_CUATRO.md),
§4, de histograma igual al de 21 cuadrados por copia. Para las
barras de dos por tres se divide el ancho en doses y treses y se
orientan las barras de acuerdo con ello. Los bordes superior y
derecho de estas piezas tienen edades a lo sumo dos y los bordes
inferior e izquierdo son positivos. Por eso se conservan las
edades al apilarlas con otras de su tipo. La última región se
llena primero enteramente con el fondo del §3.

### Recuento del error

Si se contaran las edades por separado en cada banda rectangular,
las diferencias en cada frecuencia positiva serían a lo sumo
$400K$ por la tabla y los redondeos. Todas las celdas apartadas
son marcas. Al reunir el tablero, solo pueden bajar las edades.
Un descenso exige un camino hacia una marca de longitud a lo sumo
dos, pues ninguna edad interna supera tres.

Señalemos las celdas rectangulares con sucesora inmediata marcada
en la parte apartada, a lo sumo $120K$, y las de la fila superior
de cada banda que limita por arriba con otra de tipo distinto,
a lo sumo $5K$. Si no se respetara la regla local de edades al
reunir las bandas, con las edades internas, tendría que ser en
una celda señalada. Los contactos entre bandas del mismo tipo son
válidos, y en las celdas positivas sigue habiendo un camino
interno que realiza su edad. Por ello todo camino que acorta una
edad pasa por una celda señalada. A distancia a lo sumo dos hacia
abajo o a la izquierda de cada una hay a lo sumo seis celdas
incluida ella misma. Las diferencias reales en $J,C,k$ son pues
a lo sumo $1200K$ por coordenada.

## 5. Capacidad de corregir

En una banda del fondo de ancho $w\ge10$, reserve a la derecha
las tres últimas columnas sin alterar. Desde la izquierda use
trozos de ancho seis separados por una columna. Caben al menos
$\lfloor(w-3)/7\rfloor\ge w/20$ trozos. Si $6\le w\le9$ y toda
la banda llega al borde derecho del tablero en las 24 filas, se
usa un trozo inicial, con las demás columnas de fondo. Si alguna
de las filas tiene celdas a la derecha del rectángulo, descartamos
esa banda para los ajustes de ancho menor que diez. Las bandas así
descartadas tienen área total a lo sumo $9(K+24)$, pues tampoco
caben en las primeras $B$ filas.

Las modificaciones tienen exactamente los efectos del §3, también
con las edades ya acortadas fuera de las piezas. En efecto la
región del fondo va desde la base sin interrupciones. Dentro de
sus bandas, un acortamiento previo solo puede venir por la derecha
pues los bordes superiores tienen edades a lo sumo uno. Desde un
trozo protegido por tres columnas no se llega al exterior derecho
en dos pasos. La columna de fondo contigua al trozo tampoco puede
acortarse por ese borde. A la izquierda, si hay otra columna de
fondo, queda protegida como en el §3. Por debajo, las filas
superiores de las bandas anteriores no necesitan protección.
Ninguna celda situada fuera de los trozos adquiere ni pierde un
camino más corto. Los bordes derechos sin vecinas tampoco imponen
condiciones. Se pueden elegir todas las piezas simultáneamente.

Hay al menos
$$
          \frac{4R-210K-9(K+24)}{20\cdot24}
                   > 8\cdot3\cdot1200K
$$
posiciones. Se corrige cada diferencia unitaria con las sumas del
§3. Por el área, el número de marcas queda ajustado también. Esto
prueba el teorema. $\square$

## 6. Control auxiliar

El [programa](control_columnas_de_cuatro_y_tres_caidas.py) lee las
nueve piezas y los seis cambios del §3, reconstruye sus distancias
y verifica las sumas. Se ensayaron 6715 trozos en 1 262 278 celdas,
con bordes derechos completos o con prolongaciones de marcas.
Las prolongaciones causaron 7675 acortamientos antes de sustituir
los trozos. Se comprobó que ninguna sustitución cambió edades
fuera de sus seis columnas y 24 filas. También se contrastaron las
identidades de incidencias con el numerador en 1560 geometrías, sin
exigir la hipótesis de las tres caídas para las identidades.

El [registro](columnas_de_cuatro_y_tres_caidas.log) se reproduce
con Python 3.12 y aserciones activas desde la carpeta de la nota.

~~~sh
python3 -B control_columnas_de_cuatro_y_tres_caidas.py | diff - columnas_de_cuatro_y_tres_caidas.log
~~~

Las comprobaciones son auxiliares. No intervienen en la prueba.
