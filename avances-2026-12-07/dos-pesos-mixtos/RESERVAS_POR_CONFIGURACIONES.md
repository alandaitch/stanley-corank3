# Reservas por configuraciones de columnas

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ un matroide de rango tres sin lazos. En su simplificación
tomamos pesos iguales a las multiplicidades. Los puntos de una
recta fija son los centros y los otros $e\ge2$ puntos son los
exteriores. Sean $b_i$ los pesos exteriores, $K=\sum_i b_i$,
$a=\min_i b_i$ y $b=\max_i b_i$. Supongamos $a=1$ o $2$.
Tomemos $c\ge2$ y fijemos un índice $i_0$ con $b_{i_0}=a$.
Suponemos $\max(c,b)\ge3$ si $a=2$.

Una configuración es un vector $v=(n_i)$ de enteros no negativos
con
$$
                  W_v=K-\sum_i n_i b_i\ge0,\qquad c\mid W_v.
$$
Permite repetir un peso incluso si solo hay un exterior con ese
peso. Las repeticiones cuentan por índice, distinguiendo los
exteriores de pesos iguales.

**Teorema candidato RPC1, a mano.** Basta que haya suficientes
centros de peso $c$ para que el vector $h$ de independientes de
$N^*$ sea una O-sucesión pura, bajo las siguientes hipótesis.

* Hay una distribución racional de probabilidad en las
  configuraciones con
  $$
                   \mathbb E n_i\le1,\qquad \mathbb E n_{i_0}<1.     \tag{1}
  $$
* Para alguna configuración con probabilidad positiva se puede
  escribir $W=W_v=A+s$, donde $a\mid A$, $s\ge0$, $c\mid s$ y
  $s>0$ si $W<K$. El ancho $A$ cumple
  $$
  A\ge
  \begin{cases}
    \max(c,b)+1 & a=1,\\
    \max(8,c+2,b+2) & a=2,\ c\text{ par},\\
    \max(8,2c+2,b+2)& a=2,\ c\text{ impar}.
  \end{cases}                                                       \tag{2}
  $$

La cantidad suficiente depende solo de los pesos exteriores y de
$c$. Se permiten pesos arbitrarios en el resto de los centros.
En el caso excluido $a=b=c=2$ se puede aplicar
[Rotar por diagonales](ROTAR_POR_DIAGONALES.md), RPDG2.

Si $K$ es múltiplo de $a$ y $c$ y cumple (2), se puede tomar la
configuración vacía, con $A=K$. El criterio también admite muchos
casos sin esas divisibilidades. Por ejemplo, con pesos $2,3,3,6$
y $c=4$, tomemos con igual probabilidad las listas $(2)$ y
$(3,3)$. Usamos la primera con $W=12$, $s=4$, $A=8$.
Con pesos $2,3,4,8$ y $c=3$ sirven $(2)$ y $(4,4)$ con igual
probabilidad, esta vez con $W=15$, $s=3$, $A=12$.
En este último caso se usan dos copias del mismo índice en una
lista y ninguna en la otra.

## 2. Un ancho donde ajustar las cuentas

Escribimos $[d]=1+\cdots+z^{d-1}$, $[0]=0$ y
$$
 R_d=[a][d],\quad M=A/a,\quad D=c+a-2,\quad
 L=\max(c,b),\quad B=L+a-2.
$$
Marcamos celdas en tableros y medimos la edad por la distancia
mínima hasta una marca avanzando arriba o a la derecha.
Su histograma es el polinomio de las cuentas por edad.

**Lema RPC2.** Para $J=D$ o $B$ consideremos los cambios enteros
hasta la edad $J$ que tienen suma cero y, si $a=2$, cumplen
$v_1=2v_0$. Sean $\alpha,\gamma$ múltiplos no negativos de $M$.
En ancho $A$ se pueden obtener los histogramas
$$
                  \alpha R_c+\gamma R_L+v                            \tag{3}
$$
con edades a lo sumo $B$, en las siguientes condiciones.

1. Si $v$ es fijo hasta $D$, basta que $\alpha$ sea
   suficientemente grande. Aquí se permite $\gamma=0$.
2. Para un cambio hasta $B$, podemos fijar primero las entradas
   $D<j\le B$ y tomar $\gamma$ suficientemente grande en función
   solo de ellas y de los parámetros fijos. Después, fijado el
   resto del cambio, basta tomar $\alpha$ suficientemente grande.

El alto es $(\alpha c+\gamma L)/M$. Se pueden dejar bandas
ordinarias de altura $c$ arriba y abajo, con el ancho $A$
dividido en parejas si $a=2$ y en columnas sueltas si $a=1$.
Se marca cada esquina superior derecha. El aporte de una banda
ordinaria de altura $d$ es $MR_d$.

Probamos primero que para cada $d\in\{c,L\}$ y $J=d+a-2$,
partiendo de muchas repeticiones del par de bandas ordinarias
de alturas $c,d$, se puede hacer cualquier cambio fijo hasta $J$.
Usamos la prueba por cono y retículo de
[Pulsos de pares](PULSOS_DE_PARES.md), PDP, §§2 y 6.

Tomamos bloques de ancho $A$, con edades a lo sumo $J$, fila
superior de edad a lo sumo uno y, si $a=2$, con $q_1=2q_0$.
Se apilan sumando sus histogramas $q$. Para el cono consideremos
un funcional $w$ no positivo sobre los bloques y nulo en
$R_c+R_d$. Es nulo en cada sumando por las bandas ordinarias.

* Para $a=1$, en [Pulsos](PULSOS_EN_LA_TIRA.md), PET2,
  tomamos dos alturas $d,d$. Como $A\ge d+1$ podemos hacer
  los pulsos de cambio $\pm(z^j-1)$ para $1\le j\le d-1$.
  En el signo positivo iniciamos con una fila de marcas y en
  el negativo con una banda ordinaria de altura $d$.
  Ambos admiten un número arbitrario de repeticiones del
  mismo pulso. Por división y paso al límite $w$ se anula en
  cada cambio elemental y por $w(R_d)=0$ es cero.
* Para $a=2$, primero los §§2–5 de PDP aplicados a $c$
  anulan $w$ hasta la edad $c$ en el subespacio de
  $q_1=2q_0$. Si $d>c$, usamos el §3 de PDP con altura $d$.
  Para esos pulsos basta $A\ge d+2$.
  Ya tenemos $w(R_2)=0$, de modo que (7) de PDP anula
  $w(R_{2i})$ para $2i\le d$. El §5 de PDP termina la
  prueba sin necesitar la condición de ancho del §4 para $d$.

Tomemos los cambios de bloques con altura múltiplo de $c+d$
frente al mismo alto de pares ordinarios. El cono generado
es todo el espacio real de cambios. En efecto se puede repetir
cualquier bloque $c+d$ veces, y restar al funcional un múltiplo
del área para anularlo en $R_c+R_d$, como en PDP, §6.
El grupo generado es todo el retículo de cambios.
Para $a=2$ sirven las mismas diferencias del §6 de PDP, añadiendo
a ambas opciones las bandas de altura dos y tres necesarias para
completar un múltiplo de $c+d$. Si $c=d=2$ bastan las de dos.
Para $a=1$ comparamos bloques con y sin un pulso PET2 del mismo
signo, conservando la preparación elegida y completando el alto
común con filas de marcas. Así obtenemos los cambios elementales.

La conclusión para cambios enteros por apilamiento se sigue de
PDP, §6. En particular tomando $d=c$ resolvemos el primer caso
de (3). Para el segundo prolongamos las entradas $D<j\le B$
a un cambio de suma cero añadiendo solo la entrada de índice $a$,
que cumple $a\le D$. Para ese cambio usamos pares de alturas
$c,L$. La diferencia pendiente se apoya hasta $D$ y se realiza
con el primer caso. Los productos restantes se ponen en bandas
ordinarias. Esto prueba RPC2. $\square$

## 3. Tablero y parte excepcional

Usamos [Pulsos](PULSOS_EN_LA_TIRA.md), PET, §3.
Un centro es simple si cada recta distinta de la principal
que lo contiene tiene solo otro punto.
Elegimos como $p$ un centro simple y reservamos además $R$
centros simples de peso $c$, con $R$ grande a precisar.
Se puede hacer porque hay a lo sumo $\binom e2$ no simples.

El tablero tiene una tira de ancho $K$ y alto igual a la masa de
los centros salvo $p$. Encima hay una escalera de área acotada,
con un rectángulo de lados $b_i,b_j$ por cada pareja exterior.
Basta hacer que el histograma sea
$$
             q=\sum_{U\not\ni p} T(U),\qquad
             T(U)=\frac{|U|-1-\sum_{x\in U}z^{a_x}+z^{w_U}}
                         {(1-z)^2},                               \tag{4}
$$
sumando las rectas indicadas, con pesos $a_x$ y masa $w_U$.
La suma de coeficientes de $q$ da el área del tablero.
Cada centro simple de peso $d$ distinto de $p$ pide
$[d]\sum_i[b_i]$.

En el resto de la prueba las cotas son uniformes respecto de los
centros que quedan fuera de la reserva. Las coordenadas de las
piezas empiezan en cero con $y$ hacia arriba.
Para $a=2$ llamamos déficit a $2q_0-q_1$. Para déficit cero
se requieren los triángulos iniciales internos disjuntos de PDP.
Si se unen piezas con triángulos internos, aunque en alguna se
superpongan, los déficits se suman.

**Rellenos.** Para $a=1$ marcamos todas las celdas.
Para $a=2$ completamos cualquier rectángulo de lados al menos
dos sin déficit y con edad máxima tres, como en
[Tiras](TIRAS_CON_SEIS_EXTERIORES.md), TSX, §4.
Esto se usa también en la escalera.

**Protecciones.** Para $u\ge a+1$ la protección de parámetro
$u$ ocupa el ancho $K$. Si $a=1$ es una banda ordinaria de
altura $u$ con toda la fila superior marcada. Si $a=2$ tiene
altura $u-1$, y anchos dos y tres con marcas en las esquinas
superiores derechas. En ambos casos el máximo es a lo sumo
$u+a-2$ y desde la fila superior del tramo que queda debajo
cuesta al menos $u-1$ salir por arriba hacia una marca.
En efecto la fila inferior de la protección necesita avanzar
al menos su altura menos uno hasta una marca en ella o sobre
ella, entendiendo la protección como banda completa.

Para todos los centros simples no reservados salvo $p$ ponemos
al pie del tablero bandas de sus alturas $d$, con una misma
partición en anchos $b_i$ y las marcas de esquina superior derecha.
Ponemos encima de este conjunto una protección de parámetro $L$.
Así la edad dentro de cada rectángulo es la distancia a su marca,
porque al subir se conservan los cortes o se llega a la protección.
Esto da exactamente la cuenta de estos centros.

**Rectas de centros no simples y rectas libres.**
Cada una, salvo la principal, tiene exteriores de masa $w$ y
centro de peso $d$, tomando $d=0$ si no hay centro.
El número de estas rectas está acotado en función de $K$.
En (4) para $j>B$ su contribución es
$$
             \min\{w,(l+1-j)_+\},\qquad l=w+d-2.                  \tag{5}
$$
Se sigue al desarrollar el numerador desde las potencias altas
porque $B\ge b-1$. Si $a=2$ el déficit de su contribución vale
uno si $d=1$ y cero en otro caso.

Para $a=1$ tomamos las bandas de PET, §5, para estas rectas.
Para $a=2$ detallamos la adaptación de TSX, §5.
Si $d\ge2$, reunimos todas las rectas del mismo centro en una
banda de altura $d+K$, con sus anchos $w$, que suman $K$.
En cada ancho tomamos $x_0=1$ si $w$ es par y $x_0=2$ si es
impar. Usamos en abscisas $x=x_0,x_0+2,\ldots,w-1$ las marcas
$$
        (x,l-x+2i)\qquad 0\le i\le(x-x_0)/2 .
$$
El alto ocupado es $H=l-x_0+1$ y la menor ordenada es
$d-1\ge1$. Rellenamos encima con altura $d+K-H\ge2$.
La primera abscisa de marca a la derecha o en la misma columna
está a distancia horizontal a lo sumo dos. Si la celda está
debajo de la marca inicial de esa abscisa, la edad propia es
$l-x'-y'$ en coordenadas $(x',y')$ de la celda, pues alcanza la
diagonal de suma $l$. En otro caso la edad es a lo sumo tres.
Las sumas de coordenadas de las marcas del relleno superior
son al menos $H+1\ge l$.
La diagonal del grupo siguiente sin tener en cuenta su abscisa
inicial tiene suma $w'+d-2$ con $w'\ge2$. Al contar la traslación
por $w$, su suma queda por encima de $l$.
Tampoco acortan las distancias altas las bandas superiores
porque $d+K>l$. Contando las diagonales bajo el nivel $l-B$
se obtiene (5) y los triángulos iniciales son internos disjuntos.

Si $a=2$ y $d=0,1$, para (5) solo hacen falta las rectas con
$l>B$. Para cada una reservamos una banda de altura $K+2$ y
usamos en el borde derecho el mismo procedimiento en ancho
$w'=\max(2,l-B)$ en vez de $w$, sin cambiar $l$.
Cumple $w'\le l$, $w'\le K-2$ y $w'\ge l-B$.
El primer hecho asegura ordenadas de marca al menos uno,
el segundo permite rellenar a la izquierda, y el tercero da
todas las diagonales requeridas. Para el déficit de cada recta
con $d=1$, incluida cualquiera con $l\le B$, usamos además una
banda de altura dos con marcas en $(1,1),(2,1)$ en las tres
primeras columnas y relleno en el resto. Es el procedimiento
de TSX, §4.

Estas bandas se colocan bajo la escalera.
Se obtienen todas las cuentas sobre $B$ y los déficits pedidos
por esta parte de (4). La altura usada menos la masa de los
centros no simples está acotada por una constante y es no
negativa. Para $d=1$ lo garantizan las bandas de déficit.
Las diferencias en las edades hasta $B$ también son acotadas,
incluso si $d$ es arbitrariamente grande. En efecto los
coeficientes de (4) hasta $B$ se acotan por el número de puntos
de las rectas y $B$. Como las cuentas altas ya son exactas y la diferencia de áreas
es acotada, también está acotada la suma de las cuentas bajas
de las bandas.

## 4. Separar productos de peso máximo

De los productos de la reserva de $R$ centros de peso $c$,
si $b>c$, separaremos $\beta$ copias de $[c][b]$ de un índice de
peso $b$. A cambio incorporaremos $\gamma$ copias de $R_b$
al ancho de ajuste de RPC2. Para que esto sea posible, en un
espacio auxiliar de ancho $K$ ponemos otras piezas cuyo histograma,
sumado a $\gamma R_b$, coincida con $\beta[c][b]$ en las edades
mayores que $D$. Las piezas no llevan déficit si $a=2$.
Si $b\le c$ tomamos $\beta=\gamma=0$ y omitimos este paso.

En casi todos los casos tomamos $\beta=\gamma$ y usamos
$$
           [c][b]=R_b+[c-a][b+a]-[c-a][a].                         \tag{6}
$$
Basta separar $[a]+z^a[c-a]$ en el primer factor.
El término restado tiene grado a lo sumo $c-2$ si no es nulo.
Cuando $c=a$ no hace falta hacer nada más.
Para $c-a\ge a$ ponemos por cada copia a la derecha del tablero
un rectángulo con ancho $c-a$ y altura $b+a$, con una marca en
la esquina superior derecha. A la izquierda se usa relleno y
encima una protección de parámetro $c$. El ancho restante es
al menos dos si $a=2$ por (2). El rectángulo conserva sus edades,
y relleno y protección usan solo edades hasta $D$.

Queda $a=2,c=3$, donde tomamos $\beta=2\gamma$.
Pongamos $F=b+1\ge5$. Por cada dos copias de $[3][b]$ usamos
una pieza de ancho seis a la derecha y una copia de $R_b$ en
RPC2. La pieza tiene en las edades $F,F-1$ cuentas $2,3$ y en
cada edad de cuatro a $F-2$ cuenta cuatro, sin edades mayores.
Junto con $R_b$ da sobre tres exactamente las cuentas de
$2[3][b]$.

La pieza es la de (10) de PDP para $F$ par. Para $F$ impar
aumentamos el alto de $F+2$ a $F+5$, conservando las marcas
$(2,3),(3,1),(5,2),(5,F+1)$, y poniendo las de abscisa uno
en todas las ordenadas impares excepto tres en el nuevo alto.
En las cuatro últimas columnas las tres filas añadidas llevan
las dos marcas $(3,F+4),(5,F+4)$.
Para ambas paridades, en $2\le x\le5$, $3\le y\le F+1$ la
esquina superior derecha da las edades salvo por la marca
$(2,3)$, como en PDP. Sus diagonales dan $2,3,4,\ldots,4$
en las edades indicadas. Las demás edades no superan tres.
En el caso par incluimos encima de la pieza una banda de
altura dos y ancho seis ordinaria. En efecto en la parte
superior del rectángulo de cuatro columnas las edades propias
son $3,2,1,0$. Las dos filas nuevas para $F$ par y las tres
ya añadidas para $F$ impar dan costes de salida al menos
$3,2,3,2$ desde esas cuatro celdas. A la izquierda usamos relleno.

## 5. Configuraciones y alturas

El espacio auxiliar ocupa $\lambda c$ filas del alto de la
reserva. Contiene los suplementos de altura del §3, las piezas
del §4 y las protecciones de parámetro $L$ encima de las bandas
de centros simples no reservados y de cada tramo del que hablamos
a continuación. Ponemos las bandas excepcionales del §3 arriba
del todo y los centros simples no reservados al pie del tablero.
En medio tenemos las piezas del §4, los tramos, sus protecciones
y las filas para completar el espacio auxiliar. Elegimos
$\lambda$ suficientemente grande una vez fijado $\beta$.
Para completar las filas sobrantes usamos relleno de edad a lo
sumo $D$, dejando un número de filas suficientemente grande.
Si $a=c=2$ se usa para ello
[Dos marcas por bloque](DOS_MARCAS_POR_BLOQUE.md), DMB1,
pues $K\ge8$ y todo rectángulo de lados al menos cinco admite
edad máxima dos sin déficit.

Quedan $U=R-\lambda$ bandas de altura $c$, es decir $Uc$ filas.
Para cada configuración de probabilidad positiva $p_v$ usamos
un tramo de altura $U_v=Uc p_v$.
A la izquierda conservamos las columnas de esa configuración,
cada una con ancho $b_i$ y marcas en la esquina superior derecha
en cada capa de altura $c$.
La anchura restante es $W_v=m_v c$.

Usamos el asterisco para la configuración elegida con $W=A+s$,
y ponemos $m=W/c$. Separamos en la parte inferior de su tramo
un alto
$$
               T=tU,\qquad 0<t<cp_*,\qquad mt<a(1-\mathbb E n_{i_0}),
$$
para un racional fijo $t$ suficientemente pequeño.
En ese alto, junto a las columnas conservadas, ponemos $s/c$
columnas de ancho $c$, repartidas en rectángulos de altura $a$.
Las otras $A$ columnas, a la derecha, son el rectángulo de
ajuste de RPC2.

En el resto de cada ancho $W_v>0$ usamos capas de altura $b_i$
con $m_v$ rectángulos de ancho $c$ por capa, todos con marca
en la esquina superior derecha. Son los productos que se dan
vuelta, como en [Reserva parcial](RESERVA_PARCIAL_DE_PULSOS.md).
En el tramo elegido ponemos estas capas encima del alto $T$.

### Cantidades

Sea $Z$ la cantidad de copias de $R_c$ que apartamos en el
índice $i_0$ antes de las capas con productos dados vuelta.
Tomemos
$$
          Z=\frac{mT+\lambda K-\beta b}{a},\qquad
          \alpha=\frac{AT-a\gamma L}{ac}.                           \tag{7}
$$
Separamos asimismo las $\beta$ copias del §4 de un índice de
peso máximo si $\beta>0$. Ese índice puede tomarse distinto
de $i_0$ porque $b>c\ge a$ en tal caso.
La cantidad usada del índice $i$ en las columnas conservadas
es $U\mathbb E n_i\le U$. Queda por tanto margen para $\beta$
si $\lambda\ge\beta$. Para $Z$ el margen excede a $Z$ para
$U$ grande por la elección de $t$.

El área de las capas con productos dados vuelta, dividida por
$c$, es
$$
         \sum_v m_v U_v-mT
       = RK-U\sum_i b_i\mathbb E n_i-aZ-\beta b ,
$$
exactamente la suma de pesos $b_i$ de los productos que sobran.
El espacio de ajuste tiene el área correcta para (3) por (7).
Las columnas de ancho total $s$ aportan $sT/(ac)$ copias de
$R_c$. Las diferencias en el total de copias de $R_c$ tras
usar estas columnas y (3) satisfacen
$$
             Z-\frac{sT}{ac}-\alpha
                  =\frac{\lambda K-\beta b}{a}+\frac{\gamma L}{c}.   \tag{8}
$$
En particular no dependen de $U$.

### Divisibilidad

Elegimos sucesivamente $\gamma,\lambda,U$ entre múltiplos de
un mismo entero suficientemente divisible que solo depende
de los datos fijos. Si $b\le c$ la primera elección es cero.
Todos los recuentos indicados, incluidas las cantidades usadas
por tramo y las de (7), son formas lineales racionales en esas
variables. Podemos pedir que sean enteros e incluso múltiplos
de cualquier entero fijo, en particular $U_v,T$ múltiplos de
$a,c$ y $\alpha,\gamma$ múltiplos de $M$.

Para justificar la distribución de los productos dados vuelta,
sea $Q$ un múltiplo positivo común de todos los $m_v b_i$ para
$m_v>0$. Podemos pedir que las cuentas sobrantes de cada índice
sean múltiplos de $Q$, y que todas las alturas de estas capas
sumadas por tramo, $U_v$ o $U_*-T$, sean también múltiplos de
$Q$ cuando el ancho sea positivo. En unidades de área dividida
por $c$, hacemos paquetes de tamaño $Q$ de productos de un
índice, con $Q/b_i$ copias por paquete.
Cada paquete en el ancho $W_v$ usa $Q/(b_i m_v)$ capas
completas de altura $b_i$. La capacidad de cada tramo es
múltiplo de $Q$ y el total coincide, así que se reparten
los paquetes en cualquier orden.

## 6. Contactos y cierre

En las columnas conservadas se mantienen los cortes.
Para entrar horizontalmente en las capas de productos dados vuelta
se necesita al menos $c$ de distancia desde la columna contigua
de la izquierda hasta la primera abscisa de marca de esas capas.
Lo mismo vale para las columnas de ancho total $s$ en el alto $T$.
En efecto si hay columnas conservadas en ese tramo se exigió
$s>0$. Una salida horizontal no puede acortar el avance vertical
de a lo sumo $c-1$ en el borde derecho de la parte conservada.
Si además se sale por arriba del tramo se paga la protección.
Las capas de productos dados vuelta mantienen sus cortes de ancho
$c$, protegidos en lo alto. Las columnas de ancho total $s$
siguen esos mismos cortes y sus pasos verticales propios en
la última columna son a lo sumo $a-1\le1$, así que tampoco
hay acortamiento por la derecha. En el ancho de ajuste no hay
vecina derecha y se usa la protección propia de RPC2.
Los contactos con las protecciones de parámetro $L$ son válidos
porque todos los anchos mencionados son a lo sumo $L$, salvo
el rectángulo de ajuste que se calcula por separado.

Consideremos ahora el histograma de partida, tomando $v=0$
en RPC2. Sea $v$ la diferencia del histograma requerido menos el
de partida. Su suma es cero por el área del tablero.
Cuando $a=2$ cumple $v_1=2v_0$. Para verlo, en las bandas de
centros simples se conservan exactamente las edades propias,
incluso con centros unitarios. Las piezas de déficit del §3
hacen la diferencia requerida en las demás rectas y todos los
otros triángulos de la construcción son internos disjuntos.

Las entradas mayores que $B$ son cero por los §§3–4 y los
productos exactos. Las de índices $D<j\le B$ están acotadas
independientemente de $\gamma,\lambda,U$.
En efecto, fuera de las partes exactas, el §3 y las protecciones
de parámetro $L$ intervienen un número acotado de veces, con
diferencias acotadas. El §4 da la igualdad de las cuentas en
esas edades al incluir $\gamma R_L$ y el relleno que completa
el espacio auxiliar no llega a ellas. La modificación de la
cantidad de $R_c$ de (8) tampoco llega a ellas.
Por último, fijados $\gamma,\lambda$, las cuentas restantes
están acotadas independientemente de $U$, por (8) y el tamaño
fijo del espacio auxiliar junto con la cota del §3.

Por tanto podemos fijar $\gamma$ suficientemente grande para
RPC2 cuando $b>c$, tomando el máximo de las cantidades suficientes
para una lista finita de cambios en las edades mayores que $D$.
Si $b\le c$ no hay tales edades que ajustar. Fijamos después
$\lambda$ como en el §5, dejando sitio para todos los suplementos.
Finalmente tomamos $U$ suficientemente grande para que $\alpha$
cubra el ajuste restante por RPC2, de nuevo sobre un número finito
de cambios posibles. Se cumplen a la vez las condiciones de
divisibilidad del §5. Hemos obtenido exactamente (4), con lo que
se prueba RPC1. $\square$

## 7. Control auxiliar

El [programa](control_reservas_por_configuraciones.py)
verifica por recurrencia las edades de piezas de los §§3–6.
Ensaya 330 conversiones de productos, 500 listas de grupos
con pesos de centro hasta 300 y 20 tramos con configuraciones
de pesos. Se recorren 745 653 celdas.
También se comprueban las condiciones aritméticas de 600
asignaciones en los tramos, incluidos los dos ejemplos del §1.
Los ensayos cubren componentes de la construcción. El paso de
cono y retículo de RPC2 se demuestra en el texto.

El [registro](reservas_por_configuraciones.log) se reproduce
con Python 3.12 y aserciones activas.

~~~sh
python3 -B control_reservas_por_configuraciones.py | diff - reservas_por_configuraciones.log
~~~
