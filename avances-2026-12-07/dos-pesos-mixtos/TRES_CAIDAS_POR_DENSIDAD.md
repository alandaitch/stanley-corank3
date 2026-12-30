# Tres caídas por abundancia de treses o de barras verticales

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance y dos criterios numéricos

**Teorema candidato.** Sea $N$ de rango tres sin lazos, con pesos
de uno a tres en los puntos de su simplificación y por lo menos
un triple. Sean $r$ el rango de $N^*$ y $h$ el vector del complejo
de independencia de $N^*$. En cada recta $L$ de la simplificación
sean $w_L$ su masa y $c_L=(w_L-5)_+$. Ponemos
$$
          W=r-2,\qquad B=\max_L c_L,\qquad K=W-B .
$$
Si $h_{r-3}\ge h_{r-4}$ y $K\ge2\,200\,000\,000$, entonces $h$
es una O-sucesión pura. Se usan resultados anteriores, algunos
asistidos por cómputo. Los dos criterios siguientes son a mano.

Utilizamos [Reserva de edades](RESERVA_DE_EDADES.md), RE,
[Dos diagonales](DOS_DIAGONALES_Y_EDAD_CUATRO.md), DD,
[Diagonales con unitarios](DIAGONALES_CON_UNITARIOS.md), DU,
[Mezclas en rectas largas](MEZCLAS_EN_RECTAS_LARGAS.md), MR,
y [Bandas con edades hasta dos](BANDAS_CON_EDADES_HASTA_DOS.md), BA.

El lema separa la combinatoria del tablero de las identidades de
incidencias. Para aplicarlo basta una lista de enteros positivos
llamados cortes, de suma a lo sumo $W$. Se toma $B$ máximo de la
lista o cero si es vacía, $K=W-B$ y $\delta=W-\sum c$. Se parte
del triángulo de celdas enteras $x,y\ge0$, $x+y<W$. Sobre intervalos
disjuntos $[a,a+c)$ de cada corte $c$ se dejan las columnas a
altura $W-a-c$. Los lugares libres son huecos. Usamos uno de los
dos tableros siguientes, con el orden que elegiremos en el §2.

* **A.** Omitir todos los cortes de tamaño uno, en cantidad $G$.
  Poner los $\delta+G$ huecos en grupos de dos y a lo sumo un
  grupo de tres. En cada grupo tomar la altura de su primera columna
  para todas. Si $\delta+G=1$, dejar el hueco aislado a su altura
  original.
* **B.** Conservar todos los cortes y todos los huecos sin extender
  nada. En este caso $G=0$.

Cada marca tiene edad cero y las demás celdas tienen como edad la
mínima cantidad de pasos arriba o a la derecha hasta una marca.
Sea $A$ el área del tablero elegido, sea A o B. Suponga dadas
frecuencias enteras no negativas
$$
          (T,J,C_*,k_*,G),\qquad T+J+C_*+k_*+G=A,
$$
para las edades de cero a cuatro. Definimos $F=2T-J$ y
$\xi=4T-A+2k_*$.

**Lema candidato a mano.** Suponga $K\ge1000$. Sean $s,L_0,V$ enteros
no negativos y $X$ entero con $X\ge-1$. Pida
$$
        |A-6k_*-X/2-2L_0-3s-4V|\le10K .                            \tag{1}
$$
En cada tablero se pueden realizar las frecuencias dadas bajo las
siguientes hipótesis adicionales.

* En A basta
$$
      k_*\ge5000K,\qquad F=X+s+L_0\ge0,\qquad
      |\xi-3X/2-2L_0-s|\le10K .                                     \tag{2}
$$
* En B basta
$$
      s\ge25000K,\quad |C_*-2k_*-s-V|\le10K,\quad
                       |J-2k_*-s-2V-L_0|\le10K .                    \tag{3}
$$

En particular no se imponen condiciones sobre los tamaños relativos
de $W$ y $K$ ni una cota inferior para $X$ distinta de $-1$.
La idea de la prueba es que basta gastar área proporcional a $K$
para permitir contactos sin afectar el interior de los bloques.
En B se colocan muchas copias contiguas de los ajustes de BA,
incluso a lo ancho.

## 2. Una parte fija de área a lo sumo $50K$

Usamos los índices de RE, §3. En A se toma un índice por pareja o
terna de huecos, seguido en la lista por los de cortes restantes.
En B se toma un índice por hueco individual y se sigue por todos los
cortes. En ambos ordenamos los cortes de modo creciente. Cada índice
tiene ancho y alto iguales a su longitud. Los anchos se leen desde la
izquierda, los altos desde arriba. Solo en A si hay un hueco aislado
se coloca tras el primer corte y se suma uno al primer ancho y al
segundo alto, sin formar un índice nuevo. En ese caso hay al menos
dos cortes utilizados por la cota de $K$.

Como en RE, el tablero es la unión de los cruces entre el ancho de
un índice y el alto de cada índice posterior, incluidos también los
cruces de un índice de hueco o grupo de huecos consigo mismo.

Agrupamos según las longitudes anteriores a los posibles aumentos.

1. Entre las menores que seis cerramos cada grupo al alcanzar por
   primera vez una suma de al menos seis. Si sobra algo, se añade
   al último grupo pequeño. Si no hubo ninguno se deja el sobrante
   como grupo inicial.
2. Cada longitud de seis o más forma un grupo de por sí, salvo que
   un grupo inicial de longitud total menor que seis se une a la
   siguiente longitud grande $l$. En este supuesto hay por lo menos
   dos longitudes grandes por $K\ge1000$ y $l\le K$ porque hay un
   máximo posterior.

En particular cada grupo suma al menos seis en anchos y en altos.
En los grupos de pequeñas ambas sumas valen a lo sumo $10+5+1=16$.
Hay al menos dos grupos. En cada uno fijaremos los cruces internos,
incluidos los propios de los índices de huecos. Estos cruces suman
área a lo sumo
$$
                     16(K+5)+6(K+1).                               \tag{4}
$$
En efecto la suma de los anchos de índices pequeños es a lo sumo
$K+5$, separando el máximo si $B\ge6$ y usando $W\le K+5$ en
el resto. En la unión inicial solo se agregan los cruces de los
índices pequeños con el alto de la longitud $l$. La suma de sus
anchos no excede seis, incluido el eventual aumento por el hueco
aislado.

El resto se divide en franjas apoyadas en la base. La franja de
un grupo tiene el ancho total de ese grupo y como alto $v$ la suma
de altos de los grupos posteriores. Se omite la última vacía. Toda
franja tiene ambas dimensiones al menos seis. La suma de sus anchos
es a lo sumo $K+5$, por la misma separación del máximo de (4).

En cada franja se fijan también las $h$ filas de arriba. Elija el
menor $h\ge6$ congruente con $v$ módulo doce y, si el grupo
inmediatamente posterior tiene cruces internos, pida además que
$h$ sea al menos el alto de ese grupo. En esta situación el grupo
posterior es de pequeñas, de alto a lo sumo dieciséis. Por tanto
$$
                            h\le\min(v,27).
$$
Las filas de arriba y los cruces internos forman la parte fija.
Por (4) su área $E$ satisface
$$
               E\le43(K+5)+6(K+1)\le50K .                           \tag{5}
$$
La parte restante de cada franja se divide en bandas de doce filas,
subdividiendo el ancho en enteros de seis a once. Esto es posible
porque a los grupos de seis se puede añadir el resto menor que seis
en el último. Se obtienen bloques de altura doce y ancho $n$ con
$6\le n\le11$. Sus bases tienen ordenada múltiplo de doce.

**Bordes.** Los únicos contactos directos entre estos bloques y los
cruces internos podrían ser con los del mismo grupo o con los del
grupo siguiente. Los primeros están separados por las filas de arriba.
Si hay cruces en el grupo siguiente, la altura que tiene su franja
es al menos $v-h$ por la elección de $h$. Así tampoco hay de estos
contactos. En el sentido contrario, ninguna
celda fija tiene una sucesora en un bloque. En efecto, para dos
franjas consecutivas con altos $v,v'$ y restos $h,h'$, sea $b=v-v'$
el alto del segundo grupo. Se cumple $b\ge6$ y $h\le b+11$. Así
$h-b-h'\le11$ y es múltiplo de doce. Esto prueba
$v-h\ge v'-h'$, como se necesitaba.

Las filas fijas de cada franja se cubren dividiendo cada lado en
longitudes de cinco a nueve, posibles para cualquier entero a partir
de cinco. En cada cruce se usan los cuadrados ordinarios si ambos
lados son pares y las piezas de DD, §4, para cinco a nueve en los
otros casos. Tienen edades a lo sumo dos, con los bordes inferior e
izquierdo positivos.

En A los cruces internos se dividen en lados de dos y tres, usando
las piezas básicas de DD, §4. No hay cuatros. Toda la parte fija tiene
$F=0$ y conserva sus edades porque las sucesoras de otras piezas
son positivas y las edades en los bordes superior y derecho no pasan
de dos. Hay a lo sumo $E/6$ treses y el aporte a $\xi$ no supera $E$
en valor absoluto. Esto último sale también de $F=0$ y de expresar
$\xi$ como marcas menos doses más treses.

En B los cruces internos se marcan íntegramente. En las filas fijas
pueden cambiar doses a unos ante marcas externas. El borde entrante
de cada rectángulo de filas fijas sigue siendo positivo y no hay
treses ni cuatros en toda la parte fija. Esta queda completamente
determinada antes de usar los bloques libres.

## 3. Bloques libres

Se recorren por franjas de izquierda a derecha. En cada franja se
toman las bandas de abajo arriba y en cada banda los bloques de
izquierda a derecha. Una sucesora en otro bloque siempre está en uno
posterior. La regla local de la edad positiva es uno más el mínimo
de las edades de sus sucesoras presentes.

Aplicamos los cinco tipos de RE, §4, por segmentos consecutivos en
el orden siguiente. Cada fila de la tabla da el área y los aportes
de una unidad. El bloque se llena con el equivalente de tantas
unidades como indique su área.

| Tipo | Unidad | Área | Unos | Doses | Treses | $F$ | $\xi$ |
|---|---|---|---|---|---|---|---|
| 1 | Marca | 1 | 0 | 0 | 0 | 2 | 3 |
| 2 | Dominó | 2 | 1 | 0 | 0 | 1 | 2 |
| 3 | Barra vertical | 3 | 1 | 1 | 0 | 1 | 1 |
| 4 | Cuadrado | 4 | 2 | 1 | 0 | 0 | 0 |
| 5 | Barra de dos por tres | 6 | 2 | 2 | 1 | 0 | 0 |

Los tipos 2 y 3 son verticales con marca superior y se alinean
en todo el tablero por la ordenada inicial múltiplo de doce.
Cada bloque admite en su ancho $n$ una casilla de doce filas y
$w$ columnas con $w=6$ o $7$ según su paridad, y un resto de
ancho par. El tipo 4 puede usar en la casilla la pieza de DD con
$F=\xi=0$ sin treses ni cuatros y en el resto cuadrados ordinarios
de dos por dos. En el tipo 5 basta dividir el ancho en doses y
treses y orientar las barras para llenar el alto.

Los tipos 4 y 5 y las variantes de casillas de DD, DU y MR usadas
abajo tienen edades positivas abajo y a la izquierda y edades a lo
sumo dos arriba y a la derecha. Estos bordes conservan las edades
al unir las piezas entre sí o con las filas fijas del §2. El tipo 3
ante 4 o 5 queda protegido por la misma positividad. Los tipos 1
y 2 solo tienen edades cero y uno. Por ello basta controlar los
cambios del tipo 3 en B al unirlos a otros bloques de su tipo.

**Ajuste local en B.** En un bloque de tipo 3 podemos colocar dos
ajustes independientes en las seis columnas derechas, uno en cada
mitad de seis filas. Las columnas sobrantes conservan las barras
verticales. Cada mitad admite los cambios de BA, §3, con respecto
a esas barras, para las cantidades de doses y unos en ese orden,
$$
          (0,0),\quad a=(0,-1),\quad b'=(1,1),\quad c=(-2,1).
$$
Para $a$ se usan cinco columnas, dejando la sexta de la izquierda
con barras. Para $b'$ se usan seis y para $c$ se cambian solo las
dos columnas derechas en tres filas de una terna completa. Los
ajustes se pueden usar también dentro de una banda, sin tocar el
borde derecho del tablero. En efecto, para cada opción, contando
las filas desde abajo, el borde izquierdo tiene edad positiva en
las filas cero y tres. El borde derecho tiene edad a lo sumo uno
salvo en esas mismas filas, donde puede llegar a dos. Los bordes
superiores tienen edades a lo sumo uno. La regla local prueba la
afirmación incluso entre dos bloques con cambios arbitrarios.
Las sucesoras en las filas fijas o en los tipos 4 y 5 tienen edad
positiva.

Por BA, cada corrección unitaria de una coordenada se hace con
a lo sumo cinco de estos ajustes. En concreto las combinaciones para
aumentar y disminuir los doses y luego para aumentar y disminuir
los unos son
$$
             b'+a,\quad b'+c+2a,\quad 2b'+c+2a,\quad a .
$$
Cada bloque ofrece dos posiciones y cada cambio mantiene el área
y la ausencia de treses y cuatros.

## 4. Prueba del lema en A

Reparta los cuatro tipos iniciales por las áreas
$$
                \lfloor X/2\rfloor,\quad 2L_0,\quad 3s,\quad 4V .
$$
Si $X=-1$ use cero para la primera y reste una unidad de $L_0$ o
de $s$ entre las positivas. Esto es posible por $F=X+s+L_0\ge0$.
La corrección inicial cuesta menos de cuatro
en área y deja un déficit de cero o uno en $F$.

Para cada tipo tome el prefijo más largo de los bloques disponibles
que no exceda el área solicitada. Se pierden menos de 132 celdas
por tipo. Hay espacio por (1), (2) y (5). Destine todos los bloques
restantes al tipo 5 y deje sin llenar una casilla de ancho seis o
siete en cada uno de ellos. Si hay $M$ casillas, de anchos $w_i$,
tenemos
$$
             132M\ge6k_*-60K-4,\qquad M\ge225K .
$$
En efecto cada bloque tiene área a lo sumo 132.

Sea $b_3$ el número de treses fuera de esas casillas y $F_b,\xi_b$
los parámetros ya realizados. No hay cuatros todavía. Se tiene
$$
 \begin{aligned}
      &0\le F-F_b\le529,\qquad |\xi-\xi_b|\le62K,\\
      &\left|k_*-b_3-\sum_i2w_i\right|\le20K .
 \end{aligned}                                                       \tag{6}
$$
Para la primera cota, solo los tres primeros tipos aportan a $F$,
con pérdida por redondeo menor que $132(2+1+1)$. Para $\xi$ el
error no supera $10K+12+9\cdot132+E$, usando la tabla del §3.
Para los treses imagine todas las casillas llenas de barras de dos
por tres. El área usada por el tipo 5 difiere de $6k_*$ en a lo
sumo $10K+4+4\cdot132+E$. Divida por seis y añada el posible aporte
de $E/6$ treses de la parte fija.

Hacemos el ajuste de MR, §3. En $G$ casillas usamos la opción de DD
con un cuatro y dos treses, con $F=\xi=0$. En $F-F_b$ casillas se
usa la de DU, §4, con $F=1$ y $|\xi|\le4$, sin treses ni cuatros.
Se ocuparon menos de $2K$ casillas en total, porque $G\le K+1$ al
separar el máximo. Por (6) faltan $k_*-b_3-2G>0$ treses. Cada
casilla restante permite $2w_i+2$ treses sin cuatros, con $F=\xi=0$,
por MR, §2. La capacidad sobrante es al menos
$$
                  2M-20K-16\cdot2K\ge398K .
$$
Use estas opciones hasta antes de superar la meta. Quedan a lo sumo
quince treses por realizar y más de $24K$ casillas libres. Cada tres
suelto se paga en una casilla por DD, con $\xi=2$ y $F=0$.

Contando las casillas que quedan con la opción neutra de DD, se
alcanzaron el área, $F$ y las cantidades de treses y cuatros.
La diferencia en $\xi$ es múltiplo de cuatro y su valor absoluto
no supera $62K+4\cdot529+30\le65K$. Menos de $17K$ casillas
bastan para corregirla con las opciones de $\xi=\pm4$ de DD.
Como $\xi$ determina $T$ y $F$ determina entonces $J$, quedan
ajustadas todas las frecuencias.

## 5. Prueba del lema en B

Tome las áreas de referencia
$$
            A_1=\max(X,0)/2,\quad A_2=2L_0,\quad A_3=3s,\quad
            A_4=4V,\qquad A_5=6k_* .
$$
En la lista de bloques libres, desde el principio tome prefijos para
los tipos 1 y 2. Desde el final, retrocediendo, tome sufijos para los
tipos 5 y 4 en ese orden. En cada caso redondee hacia abajo perdiendo
menos de 132 de área. La meta de treses queda corta en una cantidad
$r_0$ entre cero y 21. Antes del segmento reservado para 4 y 5 tome
$r_0$ bloques adicionales. Cada uno lleva en su casilla de seis o siete
columnas la opción de DD con un tres y sin cuatros, y en las columnas
restantes cuadrados ordinarios.

Queda un segmento central de área $m$ para el tipo 3. Hay espacio
para lo anterior y se cumple
$$
              |m-3s|\le64K,\qquad m\ge74936K .                    \tag{7}
$$
En efecto por (1), (3) y (5) basta usar
$10K+1+50K+4\cdot132+21\cdot132\le64K$. La misma cota da espacio
antes de los redondeos y para los bloques adicionales.

Para el momento llene todos los bloques centrales con barras
verticales sin cambios. Los treses son ya exactamente $k_*$. Las
áreas de referencia aportan en conjunto $2k_*+s+V$ doses y
$2k_*+s+2V+L_0$ unos. En ambas cuentas la diferencia respecto de la
meta no excede
$$
         10K+E+4\cdot132+21\cdot132+64K/3\le100K ,
$$
por (3) y (7). Se incluyeron todas las celdas de la parte fija y de
los bloques adicionales. El segmento de tipo 3 tiene por lo menos
$m/132$ bloques, de modo que la cantidad de posiciones cumple
$$
                   2m/132>1000K=5(100K+100K).
$$
Así los cambios del §3 ajustan exactamente ambas coordenadas.
Las marcas quedan también determinadas y se prueba el lema.

## 6. Aplicación a los pesos de uno a tres

Queda demostrar el teorema del §1. Usamos las letras de MR, §1.
Sean $t\ge1$ la cantidad de triples, $h_L$ la cantidad en cada
recta, $k=h_{r-3}-h_{r-2}$ y $C=h_{r-2}-h_{r-1}$. Sean $T=h_r$,
$J=h_{r-1}-h_r$ y $H=h_{r-3}$. Por
[Dos caídas](DOS_CAIDAS_EN_CORRANGO_TRES.md) y DU basta atender
$$
                     k>0,\qquad t>K/30000-1 .
$$

Sean $s,V$ las cantidades de rectas de masa cuatro con y sin
triple respectivamente. Sea $L_0$ la cantidad de rectas de masa
tres más la de masa cinco sin triple. Escriba $D_+$ para la
cantidad de cortes positivos sin triple. Por MR, §1, y BA, §2,
$$
 \begin{aligned}
   &\delta=h_{r-3}-h_{r-4}\ge0,\quad
   \tau=1-t+\sum(h_L-1)_+\in[0,K],\quad D_+\le K+1,\\
   &C=2k+s+V+\delta,\qquad J=C+L_0+V+D_+-\tau,\qquad
   X=F-s-L_0\ge-1,\qquad F=2T-J\ge0,\\
   &H=6k+X/2+2L_0+3s+4V+5\delta/2+3(D_+-\tau)/2 .
 \end{aligned}                                                       \tag{8}
$$
En particular $\delta\le K$.

**Alternativa.** Por DU, (3), si $F_3$ suma la cantidad de rectas
por punto menos uno sobre los triples,
$$
          2F_3=tW+s-\sum h_L c_L,\qquad
          k\ge F_3-\tau-s-\delta .
$$
A lo sumo una recta contiene más de $(t+1)/2$ triples. Por tanto
$$
          \sum h_Lc_L\le (t+1)W/2+(t-1)B/2,\qquad
          k+s/2\ge (t-1)K/4-2K .
$$
El último miembro supera $17500K$ porque
$K/120000-5/2>17500$. Así $k\ge5000K$ o $s\ge25000K$.

Si $s\ge25000K$ use el tablero B con $A=H$, $k_*=k$ y $C_*=C$.
Las fórmulas (8) dan (1) y (3). Si $k\ge5000K$ use el tablero A.
Con las letras de RE, §2, sean $\epsilon=[\delta+G=1]$ y
$2p+3q=\delta+G-\epsilon$ con $p\ge0$ y $q\in\{0,1\}$.
Ahora
$$
      A=H+G+p+3q,\qquad C_*=C+q,\qquad k_*=k+p+2q .
$$
Por RE, (2), el doble del error de área en (1) es
$3(D_+-\tau-G-q)+5\epsilon$ y el doble del error de $\xi$ en (2)
es $D_+-\tau-G-q-\epsilon$. Ambos cumplen las cotas del lema
pues $G,D_+\le K+1$.

En ambos tableros, como en RE, §2, las marcas $(x,y)$ dan los
maximales $(x,y,r-x-y)$. Los divisores de grado $r-i$ se cuentan
con edades a lo sumo $i$ y suma de coordenadas a lo sumo $r-i$.
En A se descuentan $q$ celdas en grado $r-2$ y $p+3q$ en grado
$r-3$, y desde $r-4$ hacia abajo ya no se ven las celdas añadidas.
Esto recupera el vector pedido y termina el argumento. $\square$

## 7. Control auxiliar

El [programa](control_tres_caidas_por_densidad.py) y su
[registro](tres_caidas_por_densidad.log) usan Python 3 con
aserciones. Se comprobaron 672 pares de ajustes en 68 544 celdas.
Se ensayaron mil agrupamientos en ambos tableros en conjunto,
incluidos ejemplos con una longitud de cien millones, mediante
recuentos de áreas y posiciones sin desplegar los bloques.
Se contrastaron las cotas sobre 4 036 valores de $K$. La prueba
de los dos criterios y de la reducción no usa esos ensayos.
