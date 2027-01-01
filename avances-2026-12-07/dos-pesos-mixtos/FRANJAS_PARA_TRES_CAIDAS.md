# Franjas para tres caídas desde veinte unitarios

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

**Teorema candidato asistido por cómputo.** Sea $N$ de rango tres sin
lazos con $u$ clases paralelas de tamaño uno y $b\ge3$ de tamaño dos,
sin otros pesos. Suponga que los unitarios no son colineales y que
toda recta deja al menos seis puntos de la simplificación fuera.
Sea $r=u+2b-3$, sea $h$ el vector del complejo de independencia del dual
y sea $W=u+2b-5$. Si
$$
 h_{r-3}\ge h_{r-4},\qquad h_{r-3}>h_{r-2},\qquad
       \big(u\ge20\ \text{o bien}\ u\ge16,\ W\ge70\big),
$$
entonces $h$ es una O-sucesión pura.

Usamos [Tres caídas con unitarios y dobles](TRES_CAIDAS_CON_UNITARIOS_Y_DOBLES.md),
abreviado TC. Conservamos su notación y recordamos las cantidades más
usadas. Sean $Q(x)=x(x-1)/2$, $T(x)=Q(x+1)$,
$c_L=(w_L-5)_+$ para las masas $w_L$ de las rectas y
$\delta=W-\sum c_L\ge0$. Ponemos
$$
 B=\max c_L,\quad K=W-B,\quad D=W+K,\quad
 H=h_{r-3}=T(W)-\sum T(c_L),
$$
$$
 k=H-h_{r-2}>0,\quad C=h_{r-2}-h_{r-1},\quad M=m_3,\quad
 F=\sum_{x\text{ unitario}}(f_x-1),\quad 2S=F-M-k ,
$$
donde $m_j$ cuenta rectas de masa $j$ y $f_x$ las incidentes en $x$.
En particular $K\ge6$, $W\ge21$ y por TC
$$
 \begin{gathered}
 k=m_{\ge5}-1-\delta,\qquad C=2k+m_4+\delta,\qquad
 2H=8C+3M+F-k,\\
                F-M\ge u-3,\qquad 2S\ge u-3-K .                    \tag{1}
 \end{gathered}
$$
El tablero, las piezas, las edades y los criterios por colores y
dominós se usan como en TC, §§2 y 3. Un corte máximo queda a la derecha.
Sean $q$ el número de cuadrados completos alineados de dos por dos,
$L=H-4q$ y $a$ la cantidad de cuadrados incompletos de cardinal impar.
Se tiene $L\le D$ y $8(C-q)=2L+k-F-3M$. En el orden de
[Ajustes de sombras](AJUSTES_DE_SOMBRAS.md), AS, §2, se tiene además
$2a\le K+2$.

## 2. El caso $F<D$

La primera parte del §6 de TC solo necesita $u\ge16$ para concluir
que la recta $A$ de una cantidad máxima $i$ de unitarios tiene
$v=1$ unitario exterior. En efecto, si $i\le8$ entonces
$4F\ge(u-i)W\ge8W$. Si $i\ge9$, se usa la desigualdad allí demostrada
$$
 F\ge(i-1)K_A/4+v(i+l-1),
$$
con $l$ dobles en $A$ y masa exterior $K_A$. Si $v\ge2$ la derecha
alcanza $W+K_A\ge D$.

Luego $i\ge15$, $l>(i-9)K_A/4+4\ge3K_A/2+4$.
La recta tiene masa máxima pues cualquier otra tiene masa a lo sumo
$K_A+2$. Se tiene $K=K_A$, el número de dobles exteriores es
$z=(K-1)/2$ y el de puntos exteriores $d=z+1\ge6$.
Así $K$ es impar y al menos once. Por TC, (8) y (9), usando solo los
conteos antes de sustituir umbrales,
$$
 \begin{aligned}
 F&\ge\max\big(id-Q(d),(i-1)K/4\big)+i+l-1\ge W/2+3K,\\
 M&\ge l-d+1,\qquad k\le Q(d),\qquad C\ge lz-Q(d),\\
 l&\ge l_0=\max\big(\lfloor3K/2\rfloor+5,15d-Q(d)-2K+5\big).
 \end{aligned}                                                       \tag{2}
$$
La última cota usa $F<D=i+2l+2K-5$. También
$$
  8(C-q)\le 2D+k-F-3M
   \le k+i+4K+3d-12-(i-1)K/4\le k+2K+5 .                              \tag{3}
$$
Para el último paso la cota decrece al crecer $i$ y basta $i=15$.

### Elección de piezas

Use el orden de AS y tome
$$
 p=\max\big(\lceil k/9\rceil,\lceil(k+2K+5)/24\rceil\big)
$$
piezas de ocho por ocho de TC, (7), con un total de $k$ treses,
usando múltiplos de tres hasta nueve y una posible pieza con el resto.
Su aporte a $F$ es $k\bmod3\le2$ y a $M$ es $-8p+\lfloor k/3\rfloor$.
Al descontar las piezas, queden $C',M',S',q',F'$. Se cumple
$$
  q'-C'=q-C+3p\ge0,\qquad F'\ge W/2+3K-2,\qquad
                        2S'=F'-M'.
$$
Tome como en TC, §6,
$j=\lceil(M'-F'+2a)_+/8\rceil$ piezas de ocho por catorce con
$C=25,M=8,S=-4$ cada una. Se tiene $F'\ge2a+8$ y
$4F'\ge2L+6a+24$ por $K\ge11$. Con $8(q'-C')=F'+3M'-2L$ se deducen
$8j\le M'$ y $3j\le q'-C'$ para $j>0$, también válidas si $j=0$.

Por $F-M\ge13$ y (4) de TC se tiene
$$
 j\le J_0=\left\lceil
 \big(8p-\lfloor k/3\rfloor-13+2+2\lfloor(K+2)/2\rfloor\big)_+/8
 \right\rceil .
$$
Para terminar por TC, (6), basta entonces
$$
 \begin{aligned}
 19p+25J_0&\le l_0z-Q(d),\\
 8p+14J_0&\le\lfloor K/8\rfloor(10+2l_0-13).
 \end{aligned}                                                        \tag{4}
$$
La primera deja suficientes unidades de $C$. Para la segunda usamos
el rectángulo completo de ancho $K$ y alto $B\ge10+2l_0$.
Se llenan consecutivamente franjas de ancho ocho con piezas de alturas
ocho y catorce. Una franja que se deja por no caber la siguiente
pieza desperdicia a lo sumo trece filas. Así (4) garantiza la colocación.
Se conservan los alineamientos porque todas las dimensiones son pares.

### Verificación de (4)

Para $11\le K<104$ se recorren los impares y $1\le k\le Q(d)$,
sin ningún otro parámetro. Para $K\ge104$, $Q(d)=(K^2-1)/8$ da
$$
 p\le K^2/72+1,\qquad
 8p-\lfloor k/3\rfloor\le\max(5k/9,(2K+5)/3)+9
                   \le5K^2/72+9,\qquad
 J_0\le5K^2/576+K/8+1 .
$$
En la primera se usa $(K^2/8+2K+5)/24\le K^2/72$.
Los lados derechos de (4) alcanzan respectivamente
$5K^2/8$ y $(K-7)(3K+5)/8$ por $l_0\ge3K/2+4$.
Al sustituir las cotas en los lados izquierdos, las dos diferencias
son cuadráticas con coeficiente principal positivo y valor y derivada
positivos en 104. Se cumple (4) y queda probado este caso.

## 3. Franjas y cuadrados de ocho por ocho para $F\ge D$

Sea $h_x$ la altura de la columna $x$ numerando desde uno por la
izquierda. Podemos usar cotas inferiores no crecientes en su lugar.
Sea $P$ la cantidad garantizada de cuadrados completos alineados de
ocho por ocho. Una cota inferior se obtiene sumando
$\lfloor h_x/8\rfloor$ sobre los múltiplos de ocho hasta $K$.
También se tiene $P\ge\lceil(H-7D)/64\rceil$ en el sentido de TC, §4.
Siempre usamos el mayor de estos dos límites.

Se agrupan las columnas desde la izquierda en franjas de cuatro.
Con $x=4,8,\dots,4\lfloor K/4\rfloor$ se permite la altura
$t_x=2\lfloor h_x/2\rfloor$. Podemos garantizar una capacidad
$$
        R=\max\left(\sum_{4\mid x}(t_x-2)_+,\,
                           \left\lceil(H-3D)/4\right\rceil\right).    \tag{5}
$$
En efecto, al tomar los anchos completos de cuatro se pierden a lo
sumo tres celdas por fila, pues toda celda que puede avanzar tres
columnas a la derecha está en un grupo completo. Al redondear la
altura y reservar dos filas de cada franja se pierden a lo sumo tres
celdas más por columna. Cuando se usa esta segunda cota, las operaciones
se hacen con las alturas reales.

### Solo franjas

Si $k\le R$ se pueden colocar $k$ treses ocupando un ideal de orden
con costo en $C$ a lo sumo $2k$, salvo el caso $k=1$ que detallamos
aparte. Se reparten de izquierda a derecha llenando cada franja hasta
su capacidad $(t_x-2)_+$ antes de seguir a la siguiente.

Para una franja que toma un número par $j\ge2$ use la pieza de TC,
§3, de cuatro por $j+2$. Si toma un número impar $j\ge3$ use cuatro
por $j+3$. Las columnas de esta última, antes de transponer, leídas de
derecha a izquierda y cada una de arriba abajo, son
$$
 0101,\quad1212,\quad\underbrace{0123,\ldots,0123}_{j-2},
                     \quad1230,\quad0121,\quad1230.
$$
Cada entrada positiva es una unidad más el mínimo de sus sucesoras
y ambos bordes tienen entradas a lo sumo uno. Da
$C=j+3$, $M=S=0$ y $j$ treses. Para uno se usa la de cuatro por cuatro
de CT citada en TC, §3, con $C=4,M=S=0$.
En los tres casos la altura usada no supera $t_x$ y solo la última
franja no vacía puede quedar incompleta. Si $k\ge2$ y la última toma
uno, la primera ha tomado al menos cuatro, pues su altura par es de al
menos seis. Esto sale del triángulo de lado $K$ si $K\ge9$ y del
rectángulo de alto $B$ si $K\le8$ por $W\ge21$. Se compensa así el
consumo de cuatro en la última.

Si $k=1$ y $C\le3$ se usan las piezas de tres por tres y eventualmente
un cuadrado ordinario a la derecha como en TC, §4. Entran en el triángulo
o en el rectángulo mencionados. De esta manera basta
$$
             k\le R,\qquad C\le q,\qquad
             k-F\le 2-D-2[k=1].                                     \tag{6}
$$
En efecto, salvo el caso especial de tres por tres, las piezas usadas
ocupan exactamente tantos cuadrados completos como unidades de $C$
consumen. Se extiende el ideal elegido con cuadrados ordinarios hasta
llegar a $C$. Las piezas aportan $M_0=0$, $F_0=k$, o bien $F_0=3$ en el
caso especial. Se termina con los colores por TC, (5).

### Solo piezas de ocho por ocho y alternativa para $C$ pequeño

Con $j,p$ dados por
$$
 \begin{aligned}
 j&=\max\big(0,\lceil(C-q)/3\rceil,\lceil(k-F+D-2)/9\rceil\big),\\
 p&=\max(j,\lceil k/12\rceil),
 \end{aligned}                                                       \tag{7}
$$
basta $p\le P$ y $19p\le C$. Se usa TC, (7), y se completa un ideal
con cuadrados ordinarios como en TC, §4. Valen las mismas conclusiones
si en (7) se sustituyen $C-q$ y $k-F$ por cotas superiores.

Cuando $p\le P$ y falta asegurar la segunda condición, en la rama
$C\le19p-1$ se intenta (6) de nuevo con la mejora
$$
                      4F\ge2H-8(19p-1)+k
$$
por (1) y $M\le F$.

### Las dos construcciones juntas

Si $0<12j\le k$ y $j\le P$, elija $j$ piezas de ocho por ocho
en un ideal de la cuadrícula, con doce treses en cada una. Quedan
$k-12j$ treses a distribuir en franjas de cuatro columnas sobre ellas
y en el resto del tablero. Mostramos dos condiciones suficientes
alternativas de espacio.

En cada franja que termina en la columna $x$ haya $s_x$ filas ocupadas
por las piezas de ocho por ocho. Son múltiplos de ocho no crecientes.
Se recorre de izquierda a derecha con $z=W$ al comienzo. En la franja
de índice $x$ se usa $t=\min(z,t_x)$. Si $t-s_x\ge4$, la capacidad
adicional es $t-s_x-2$ y se actualiza $z=t$. En otro caso la capacidad
es cero y se pone $z=s_x$. Por inducción $t\ge s_x$. Las capacidades
permiten llenar un ideal de orden por el mismo procedimiento que en
(6), deteniéndose al repartir todos los treses. Las franjas a la derecha
de la última usada conservan solo las piezas iniciales.

- Una primera cota suficiente es
  $$
                R\ge k+4j+2(\lfloor K/4\rfloor-1).                   \tag{8}
  $$
  Se usan alturas reales. Tras cada franja se cumple $z\ge t_x-2$
  y, si $z<t_x$, $z$ es múltiplo de ocho. En efecto, si $t=t_x$ se
  sigue de la regla y la paridad. Si $t<t_x$, por inducción el valor
  anterior de $z$ es múltiplo de ocho y alcanza $t_x-2$, por lo que
  $t-s_x$ es cero o al menos ocho y no se pierde más altura.
  Así la capacidad que se pierde frente a $(t_x-2)_+$ no pasa de
  $s_x$ más dos, sin ese sumando dos en la primera franja.
  La suma de los $s_x$ es $16j$, y queda capacidad para $k-12j$
  por (8).
- También podemos llenar las columnas de la cuadrícula de ocho por
  ocho, por orden desde la izquierda, usando en cada una el mayor
  número de piezas que permitan las alturas garantizadas y el total
  pendiente. Basta que entren las $j$ piezas y que las capacidades
  adicionales de la regla sumen al menos $k-12j$.

Las piezas de ocho por ocho consumen $19j$ unidades de $C$, ahorrando
$5j$ frente a dos por tres. Las franjas consumen a lo sumo dos por tres
más dos, ya que solo la última puede tomar uno. Por tanto no se excede
$C$. Se ganan $3j$ unidades de $C$ en comparación con los cuadrados
ocupados y se puede completar con ordinarios porque $C-3j\le q$.
Se termina por TC, (5), usando $F_0=k-9j$ y $M_0\le0$.

## 4. Reducción finita y órdenes de los cortes

Seguimos con $F\ge D$. Por TC podemos suponer $K\le103$ y $u<2K+16$.

### Si $W\ge21K$

Fije una recta $A$ de corte $B\ge20K$, con $i,l$ unitarios y dobles,
$v,z$ exteriores y $d=v+z$. Se tiene $v\ge1$, $d\ge6$,
$i\le2K+15$ y $l\ge(B-2K-10)/2$. Por TC, (8),
$$
              k\le K(K-1)/4,\qquad M\ge l-d+1\ge(B-4K-8)/2.
$$
En particular $3M\ge D=B+2K$. Por (3) de TC,
$8(C-q)\le k$ y en (7) basta $p=\lceil k/9\rceil$.
Si $K\ge8$, hay por lo menos
$$
       \lfloor K/8\rfloor\lfloor B/8\rfloor
             \ge (K/15)(20K-7)/8\ge k/9
$$
emplazamientos. Por tanto basta considerar $C<19p$ en ese rango.
Pero entonces
$$
           F\ge H/2-2C\ge BK/2-38(K^2/36+1)\ge2D+k .
$$
La última desigualdad se comprueba sustituyendo $B=20K$ y
$k=K(K-1)/4$. Para $K=6,7$ tenemos $v\ge5$ y directamente
$F\ge5(i+l-1)\ge5(B+3)/2\ge2D+k$.
Con $F\ge2D+k$ basta (6), ya que $L\le D$ y
$4R\ge BK-3D\ge4k$.

### Los dos órdenes en el resto del cálculo

Para $W<21K$ probamos las siguientes dos disposiciones, en ambas con
el corte máximo a la derecha.

**Primera.** Orden de AS, con $h_x\ge\max(B,K-x+1)$ y
$$
   L\le L_*=
   \begin{cases}
        W+\lfloor(K+2)/2\rfloor & W\text{ par},\\
        W-\beta+\lfloor K/2\rfloor & W\text{ impar},
   \end{cases}
   \qquad
   \beta=\begin{cases}B&B\text{ impar},\\1&B\text{ par}.\end{cases}
$$
Para $W$ par basta $L\le W+a$ por AS, (3).
En el caso impar, AS, §2, da para $o$ cortes impares verdaderos y
$e=(o+\delta-1)/2$ la expresión
$L=U+2V+e+\delta-4\min(e,\delta)$. Aquí $U$ suma las longitudes
pares y $V$ las $e$ menores longitudes impares, incluidas entre éstas
las $\delta$ posiciones libres de longitud uno.
Entre $2e+1$ impares la mayor mide al menos $\beta$, por lo que
$U+2V\le W-\beta$. Si $\delta\le e$, el sumando que queda es
$e-3\delta\le K/2$. Si $\delta>e$, vale $\delta-3e\le1$ pues
$\delta\le2e+1$.

**Segunda.** Colocamos a la izquierda las posiciones libres y luego
todos los cortes en orden no decreciente de longitud. Se usa $L_*=D$
y una cota de $h_x$ a veces mejor. Si $B>0$, para $1\le x\le K$
sea $e_x$ el máximo de $x-1$ y los números $y$ con
$$
 x\le y\le\min(K,x+B-1),\qquad
        \left\lceil\frac{K-y}{B}\right\rceil
             \le\left\lfloor\frac{K-y}{y-x+1}\right\rfloor .
$$
Entonces $h_x\ge W-e_x$. En efecto, si en esa columna no hay corte
se tiene la altura $W-x+1$. Si se entra en un corte que termina en
$y$ su longitud es al menos $y-x+1$, y $K-y$ se parte en longitudes
entre ésta y $B$. Esto da la condición, también si $K-y=0$.
La altura es $W-y$. Los $e_x$ son no decrecientes pues un $y\ge x+1$
admisible para $x$ también lo es para $x+1$.

## 5. El barrido

Se recorren $6\le K\le103$, $\max(21,K)\le W<21K$.
Tomamos $u_0=16$ si $W\ge70$, $u_0=20$ en otro caso.
Escribimos $H_-\le H\le H_+$ con
$$
 H_+=T(W)-T(B),\qquad
 H_-=T(W)-\lfloor W/B\rfloor T(B)-T(W\bmod B)
$$
para $B>0$ y con los dos iguales a $T(W)$ si $B=0$.
Se usó que la mayor suma de áreas de cortes con longitudes totales
a lo sumo $W$ y máximo $B$ se alcanza llenando cortes de tamaño $B$
y uno de resto si hace falta, por convexidad.

### Cota de $F$ sin etiquetar la recta máxima

Si $B=0$, $4F\ge u_0 W$ sumando en cada unitario las masas que ve
en sus rectas. Si $B>0$ se usa como cota inferior $f_*$ el mínimo
de las cantidades siguientes para $2\le i\le\min(u_0-1,B+5)$.
Se redondean las cotas inferiores hacia arriba.

* Si $i<5$, usamos $(u_0-i)W/4$.
* Si $i\ge5$, usamos el máximo de $(u_0-i)W/4$ y el menor de los dos
  valores, en $x=K$ y en $x=W+5-i$, de
  $$
          (i-1)x/4+(u_0-i)(W+3+i-x)/2.
  $$

Para verlo tome $i$ máximo de unitarios por recta. Se tiene siempre
$4F\ge uW-\sum i_Lc_L\ge(u-i)W$. Para $i\ge5$, una recta que contiene
esos unitarios tiene masa exterior $x$ entre los extremos indicados.
La cota sigue del conteo del comienzo del §2, usando que la expresión
es afín en $x$. Si $i>u_0-1$, aún queda al menos un unitario exterior.
Por el mismo conteo vale
$F\ge(i-3)x/4+(W+3+i)/2$, creciente en $i$ y en $x$.
Sirve entonces el caso $i=u_0-1$, pues también $u-i\ge1$.

### Primer ensayo

Se recorre
$$
        1\le k\le(2H_+-u_0+3+K)/16,\qquad
        k\le K(K-1)/4\quad\text{si }B>0 .
$$
La primera cota viene de (1) con $C\ge2k$, la segunda de TC, (8).
Se usan como cotas inferiores $f,m,s,c$ de $F,M,2S,C$ respectivamente
$$
                   f=f_*,\qquad m=0,\qquad s=u_0-3-K,\qquad c=2k .
$$
Con estos valores se intenta la primera disposición del §4 y los
criterios del §3 como sigue.

1. Se calcula $x=\max(f,k+s+m,D)$ y se usan
   $$
      k-F\le d_0=k-x,\quad C-q\le r_0=\lceil(2L_*+d_0-3m)/8\rceil,
      \quad H\ge\max(H_-,8k+\lceil(3m+x-k)/2\rceil).
   $$
   La última cota se emplea para $R$ y $P$. Se prueba (6).
2. Con $d_0,r_0$ en lugar de $k-F,C-q$ se calcula (7).
   Si $0<12j\le k$ y $j\le P$, se prueban (8) y luego la otra
   condición de espacio del final del §3.
3. Se exige $p\le P$. Si $c\ge19p$ se termina. Si no, se intenta
   otra vez (6) para la rama $C\le19p-1$, aumentando $x$ al menos
   hasta $\lceil(2H_- -8(19p-1)+k)/4\rceil$ y recalculando $d_0,r_0$.

### Datos de la recta de corte máximo

Cuando no basta el primer ensayo se exige $B>0$. Se recorren entonces
$i,l,v,z$ enteros no negativos que representen los unitarios y dobles
de una recta de corte $B$ y los unitarios y dobles exteriores.
$$
 \begin{gathered}
 i+2l=B+5,\quad v+2z=K,\quad v\ge1,\quad d=v+z\ge6,\\
 u_0\le u=i+v<2K+16,\quad b=l+z\ge3,\quad k\le Q(d).
 \end{gathered}
$$
Sean $j'=\min(v+1,B+5)$ y $A=Q(u)-Q(i)$, $G=ub-il$, $Z=Q(b)-Q(l)$.
En las restantes rectas $j'$ acota los unitarios por la intersección
de a lo sumo un punto y la masa máxima. $A,G,Z$ cuentan en ellas las
parejas de unitarios, las mixtas y las de dobles.

Usamos ahora
$$
\begin{aligned}
 m&=v(l-d+1)_++z(i-d+1)_+,\\
 c&=\max(2k,k+lz-Q(d)),\\
 s&=\max\big(u-2-K-[i=0],\
             i-u+\lceil(2A-\max(5,j'-1)K)/5\rceil\big).
\end{aligned}
$$
La primera cuenta parejas mixtas ordinarias en ambas direcciones, como
en TC, (8). La segunda usa $C=k+m_{\ge4}-1$ y las parejas entre dobles
de ambos lados, cobrando cada pérdida de recta a una pareja exterior.
La primera cota de $s$ sale de (2) de TC. Para la otra, en una recta
restante con $I$ unitarios y $w$ de masa vale
$$
 5(I-[w=3]-[w\ge5])\ge 2Q(I)-\max(5,j'-1)(w-5)_+ .
$$
Para $I>0$ basta $I-1$ en el paréntesis de la izquierda, separando
$I\le5$ e $I>5$. Para $I=0$ la única pérdida es si $w\ge6$.
Al sumar se usa $2S=F-M-k$ con $k$ de (1), omitiendo $\delta\ge0$.

Como $f$ usamos el máximo de $D,f_*$ y
$$
\begin{aligned}
 &(uW-iB-j'K)/4,\\
 &v(i+l-1)+\max(id-Q(d),(i-1)K/4),\\
 &k+i-u+\big(2(A+G-2Z)-(B-6)_+K\big)/(B+6).
\end{aligned}
$$
La primera cota usa la suma $4F\ge uW-\sum i_Lc_L$.
La segunda usa (8) de TC. Para la tercera, en cada recta restante
con $I$ unitarios, $J$ dobles, $w=I+2J\le B+5$ usamos
$$
 (B+6)(I-[w\ge5])\ge
     2\big(Q(I)+IJ-2Q(J)\big)-(B-6)_+(w-5)_+ .
$$
Para $w<5$ basta $I(w-1)\le(B+6)I$. Para $w\ge5$ e $I>0$ basta
$$
     (w+1)(I-1)-I(w-1)+2J(J-1)=I-1+2J(J-2)\ge0 ,
$$
pues $J=1$ implica $I\ge3$. Para $I=0$ se tiene $J\ge3$ y
$2J(J-1)+(B-6)_+(w-5)\ge B+6$. La suma de estas desigualdades y
$k=m_{\ge5}-1-\delta$ dan la cota.

Se exige con $x=\max(f,k+s+m,D)$
$$
        8c+3m+x-k\le2H_+,\qquad
        15k+3m+x\le2(H_+-K).
$$
Para la segunda, las demás rectas pagan al menos $K-\delta$ de área
y se usa $C\ge2k+\delta$ en (1). Con los nuevos datos se repiten los
tres pasos del primer ensayo, probando la segunda disposición si la
primera no basta.

## 6. Resultado y reproducción

El [control C++17](control_franjas_para_tres_caidas.cpp) usa aserciones
activas. El [registro](franjas_para_tres_caidas.log) se reproduce con

~~~sh
c++ -O3 -std=c++17 control_franjas_para_tres_caidas.cpp -o control_franjas_para_tres_caidas
./control_franjas_para_tres_caidas | diff - franjas_para_tres_caidas.log
~~~

El §2 verificó 23 406 pares de $K,k$. En el §5 se ensayaron
137 685 053 ternas de $K,W,k$. De ellas, 7 075 necesitaron el desglose
por contenidos de la recta de corte máximo. En ese desglose hubo 600 754
ensayos después de aplicar las cotas, de los que 1 032 usaron la segunda
disposición. No quedó ninguna opción pendiente. Con los argumentos
anteriores esto completa la prueba candidata. $\square$
