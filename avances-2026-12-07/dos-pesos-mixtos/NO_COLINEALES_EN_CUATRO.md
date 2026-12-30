# Unitarios no colineales en cuatro caídas

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ de rango tres sin lazos con pesos uno y dos en su
simplificación. Sean $u$ el número de unitarios, $n$ el peso
total, $\rho=n-3$ y $\mathbf h$ el vector del complejo de
independencia de $N^*$. Supongamos
$$
           \mathbf h_{\rho-5}\le\mathbf h_{\rho-4}>
           \mathbf h_{\rho-3}.
$$

**Teorema NC35, candidato asistido por cómputo.**
Si los unitarios no son todos colineales, $\mathbf h$ es una
O-sucesión pura.

Por [Siete unitarios](SIETE_UNITARIOS_EN_CUATRO.md), SIETU1,
y [Prefijos impares](PREFIJOS_IMPARES.md), PIMC1, basta
$u=3,5$. Seguimos SIETU, incluidas las reducciones de su §1.
En particular la masa exterior a cada recta es al menos ocho,
hay por lo menos dos cortes positivos y no todas sus rectas
tienen un punto común. Los cortes son los excesos positivos
de las masas sobre seis, o cero. Recordemos
$$
 \begin{gathered}
 W=n-6,\quad k=\#\{F:c_F\text{ impar}\},\quad
 W-\sum c_F=2\lambda+\Delta,\quad \Delta\in\{0,1\},\\
 U=\sum_F\lfloor i_F/2\rfloor-\lfloor u/2\rfloor,\qquad
 m=M+N_5,\quad\beta=N_5+\Delta,\\
 S-h=U-2{\bf1}_{k=0},\qquad j=J-h=S-h+2M,\quad B=J+2\beta,\\
 A=12\alpha+8\beta+4\gamma+J,\quad
 D=w-1-j-2\beta\equiv2\beta\bmod4,\quad Y=\max(0,D-2\beta).
 \end{gathered}                                                     \tag{1}
$$
Aquí $i_F$ cuenta unitarios en $F$, $M,N_5$ cuentan rectas
de masas tres y cinco. Las fórmulas son las de SIETU para
el mismo orden. La igualdad de $S-h$ vale para todo $u$
impar por [Cortes](CORTES_DE_MASA_SEIS.md), CMSX, (3), (7).

Cuando $u=3$ tenemos $U=2$. Cuando $u=5$ tenemos $U=4,6,8$.
En efecto una recta con cuatro unitarios da $U=4$, y si
no existe tal recta se tiene $U=8-2r$ para $r$ rectas con
tres unitarios, donde $r\le2$. Para ver esto último, dos
ternas en cinco puntos deben compartir exactamente uno y
una tercera no puede evitar repetir una pareja.
Si $U=6$ entonces $k+m\ge1$ por la masa impar de una terna.

Así $S\ge h$. Para $D\le0$ se aplica literalmente
[Nueve unitarios](NUEVE_UNITARIOS_EN_CUATRO.md), NOVU, §1,
con su mismo control. En adelante $D>0$.

## 2. Filtros geométricos

Usamos el sufijo de SIETU, §3. Sea $c$ el mayor corte
positivo par, cero si no lo hay. Pongamos
$$
  P_o=\sum_{c_F\text{ impar}}(c_F-1),\quad
  d_0=(w+6-u+2\Delta{\bf1}_{k>0})/2,\quad
  X=M+2N_5+3k-d_0 .
$$
Como $W=w+P_o+2\Delta{\bf1}_{k>0}$, hay $d_0+P_o/2$
dobles. Cada uno pertenece a alguna recta de masa impar,
pues sus rectas reparten una cantidad impar de unitarios.
La suma de las cantidades de dobles en las rectas de masa
impar es a lo sumo $M+2N_5+3k+P_o/2$. La diferencia entre
esa cota y la suma real cuenta en cada recta de masa impar
$\lfloor i_F/2\rfloor$. Así $X\ge0$. Para $k>0$ tenemos
$$
 w-1-j-4\beta=6k-(7-u)-U-6\Delta-2X .
$$
Para $k=0$ el lado izquierdo es $- (7-u)-U-2-2X$.
Por tanto $Y>0$ exige $k\ge3$.

### Tres unitarios

Con tres, toda recta de masa impar tiene un unitario.
Los dobles sobre los lados del triángulo de unitarios pertenecen
a una sola recta de masa impar, los restantes a tres.
Por eso $X=2x$, donde $x$ cuenta esos restantes.
Cada lado contiene a lo sumo $(c+4)/2$ dobles, de modo que
$d_0-x\le3(c+4)/2$. Si $k=0$, los tres unitarios y los
$d_0$ dobles dan $W=2d_0-3\ge8$, luego $d_0\ge6$.

Escribamos $R=k+m$ y $r=\lfloor R/3\rfloor$.
Contando las rectas de masa impar por cada unitario, el
menor de los tres recuentos es a lo sumo $r$. El producto
de los dos menores está acotado por $r\lfloor(R-r)/2\rfloor$.
En efecto si el primero es $p$ se usa $p\lfloor(R-p)/2\rfloor$,
que no disminuye hasta $p=r$ pues $R\ge3r$.
Cada uno de los $x$ puntos requiere una intersección distinta.
Así
$$
                       x\le r\lfloor(R-r)/2\rfloor .                \tag{2}
$$

Llamamos completo al caso $Y>0$, $j=2$ y $\beta=0$.
Solo puede ocurrir con $u=3$, $k$ impar y $m=0$.
Entonces $Y\ge8$. De lo contrario $Y=4$ y $w=7$,
$k\le7$. Resulta $4x=6k-10$, imposible por (2)
para $k=1,3,5,7$.

### Una recta de corte par

Si $c>0$ sea $a$ el número de unitarios de una recta de
corte $c$, con $a$ par, $0\le a<u$. Sea
$$
 z=u-a,\qquad d=(c+6-a)/2,\qquad
 C=a/2+\max(a\lceil z/2\rceil,az-\tbinom z2)-\lfloor u/2\rfloor,
 \qquad T_0=\min(z(z-1),2(U-C)).
$$
Se tiene como en SIETU, (4),
$$
       d\le k+m,\qquad zd\le k+m+T_0,\qquad
                        X\ge(z-1)d-T_0 .                           \tag{3}
$$
En efecto las rectas distintas de la dada por los $d$ dobles
de ella cuentan $zd$ incidencias con unitarios. Al sustituir
los números de unitarios por sus paridades se pierden a lo
sumo $T_0$ incidencias. Es la cuenta de SIETU por contribuciones
a $\Lambda$ y parejas exteriores. El exceso de incidencias
de masa impar sobre una por doble no pasa de $X$.

Si $z=1$ se cumple $U=a$ y se tiene una mejora importante.
Para $p=d-m>0$,
$$
                 k-p\ge2a+{\bf1}_{a=2,\ p\ge3}.                   \tag{4}
$$
En efecto, por el único unitario exterior pasan $d$ rectas
distintas con los dobles de la recta dada. Al menos $p$
tienen corte impar. En cada una de éstas hay otros dos
dobles como mínimo. Cada uno de esos dobles ve a cada
unitario interior en una recta de masa impar que no contiene
al unitario exterior. Desde cada unitario interior esas
rectas son al menos dos, por una sola de las $p$ rectas.
En total quedan $k+m-d=k-p$ rectas de masa impar para ello.
Si $a=2$ y $p\ge3$ se necesitan al menos seis intersecciones
entre los dos haces. Dos rectas por haz solo darían cuatro.

### Dos cortes pares

Si hay segundo corte par positivo $c'$ exigimos
$c+c'\le w-4$ cuando $k=0$ y $c+c'\le w-7$ cuando $k=1$.
La primera cota sale de contar la unión y la segunda de
agregar la única recta de corte impar, de corte $W-w+1$,
usando la cota de tres cortes de NOVU, §1.

Si $k=3$ y $c'\ge6$, ponemos $d'=(c'+4)/2$. Exigimos
$$
 k+m+6\ge3(d'+{\bf1}_{u=3})
 \quad\text{o bien}\quad
 u=3\text{ y } k+m\ge(c+4)/2+d'.                                 \tag{5}
$$
Para $u=3$, si uno de los cortes no tiene unitarios, basta
(3) con $z=3$ y $d\ge d'+1$. Si ambos tienen dos unitarios,
son lados distintos y los dobles en ellos ven al unitario
opuesto por rectas de masa impar todas distintas.
Para $u=5$ al menos una de las dos rectas tiene cero o dos
unitarios. Con dos usamos (3) y $z=3$. Con cero usamos
$5(d'+1)\le k+m+20$ y $d'\ge5$.

### Cotas de uso general

Para $c>0$,
$$
 B-h\ge c+6-2k,\qquad
 B-h\ge c+6\ (k\le2),\qquad B-h\ge c+2\ (k\le8)                  \tag{6}
$$
salvo en la última cota que se admite $B-h=c$ para
$u=3$, $c=2$, $k=7$, $m=0$.
La primera se sigue de $U\ge a$ y (3).
Si $z=1$ las otras se deducen de (4) y
$B-h-c=6-2(d-m)+2\Delta{\bf1}_{k>0}$.
Para $z=3,5$ usamos como en SIETU
$$
                 B-h\ge zc+C+z(6-a)-2k-3\tbinom z2 .
$$
Esto basta desde $c=10$ por sustitución de $(u,a)=(3,0)$,
$(5,0),(5,2)$. Hasta ocho el control recorre esos tres pares,
$0\le k\le8$, $U$ de la lista del §1 y $0\le m\le7$,
reteniendo $zd\le k+m+T_0$. Verifica (6) sustituyendo
$B-h=U+2m+2\Delta{\bf1}_{k>0}$. Para $m\ge8$ es inmediato.

## 3. Adaptación de las piezas

Seguimos SIETU, §§3–4, con $w\ge7$. En efecto si $k>0$
entonces $j\ge2$ y basta (1), y para $k=0$ usamos $w=W$.
Escribimos $q$ para las parejas ocupadas por piezas,
$F=2q-Y$ y $C_p$ para su área menos $F$.
La primera elección es la de SIETU, con el cambio siguiente
en el caso completo. Usamos al final una pieza de esta tabla,
precedida por $(Y-Y')/8$ piezas de ancho ocho y altura nueve
de NOVU. Elegimos $Y'\equiv Y\bmod8$.

| $Y'$ | alturas por parejas | copias de $\alpha$ |
|---|---|---|
| 8 | 9, 7, 5, 3, 1 | de cero a cuatro |
| 12 | 9, 9, 9, 7, 5, 3, 1 | de cero a siete |

La última pieza consume dos copias de $S$, completando con
$\gamma$ como en SIETU. Así $q=Y/2+1$, $F=2$, $C_p=9Y-24$
en el caso completo. Son posibles todas las cantidades de
$\alpha$ hasta $C_p/12$. El [certificado](marcas_no_colineales_en_cuatro.txt)
da $Y'$, copias de $\beta$, copias de $\alpha$ y la cadena
de marcas en el orden de SIETU. Las primeras trece filas
son las de la tabla por cantidades crecientes de $\alpha$.
Se cumplen los mismos requisitos de bordes y primera columna
que en SIETU. En las demás primeras elecciones se conserva
$C_p=9Y-12$ si $Y>0$ y $q=F=C_p=0$ en otro caso.

### Cabida

Para $Y>0$ tenemos $S-h=U\ge2$ y quedan $j+4\beta-2$
columnas de altura común impar después de las piezas.
Son cero en el caso completo y al menos dos en otro caso.
En los unos finales las alturas alcanzan como en SIETU,
pues en el caso completo los pies desde el final son
$1,3,5,7,9,9,\ldots$ hasta donde corresponda.
Antes de los unos finales se dispone de altura al menos nueve
si $k\ge9$. Con $k\le8$ se procede como en SIETU. Si quedan
$l'$ columnas de altura común impar desde una pareja, su
altura en un paquete es al menos $l'+1$ y en un camino par
al menos $l'+1-c$. En este último caso por (6) quedan desde
el final de las piezas al menos $c$ columnas, salvo en la
excepción, que es completa con $c=2$. Por tanto la altura
bajo la pieza, a $i$ parejas de su final contando desde uno,
es al menos $2i+1$, o en la excepción $2i-1$. Esto basta.

Cuando $Y>0$, $k\ge3$ y hay lugar sin repetir para altura
tres por $j+4\beta-2\ge4\beta$. Para $Y=0$ y $k\ge3$
sirve la misma cuenta de SIETU. Para $k\le2$ y $Y=0$
si faltan $\eta>0$ parejas, el último camino par tiene
longitud $r>j+D\ge2$, sin paquetes. Como $B-h\ge c+6$ se
tiene $c\le w-9$ y hay camino anterior. Se conserva
$4\eta\le2\beta-D$ y las primeras $\eta$ parejas tienen
altura suficiente. En efecto si $r\ge6$ sirve SIETU, y
si $r=4$ entonces $j+D=2$, $\eta=1$ y la primera pareja
tiene altura $w-c\ge9$.

Para altura cuatro se mantienen las reglas y la condición
suficiente SIETU, (5), que repetimos
$$
               12T+C_p+11\ge A_s+L-h-j-8\beta-4\lambda .           \tag{7}
$$
La base de residuo dos en el prefijo solo se usa con
$w\ge11$ por las alturas elegidas. Esto se comprueba también
para las segundas opciones.

### Segundas opciones

Si falla (7) y $\alpha>C_p/12+T$ usamos la tabla siguiente,
en el orden de las filas restantes del certificado. La pieza
indicada, de ancho $2q'$ dado por la lista de alturas, se
precede por $n$ piezas de ancho ocho y altura nueve de NOVU,
cada una con seis copias de $\alpha$. Se indican las copias
de $\alpha,\beta$ de la pieza final. Ésta consume dos
unidades de $S$ y cero de $\gamma$. Todas las piezas finales
cumplen los requisitos de bordes y primera columna de SIETU.

| $Y$ | $n$ | alturas | $\alpha$ | $\beta$ |
|---|---|---|---|---|
| 4 | 0 | 9, 7, 3 | 3 | 0 |
| 4 | 0 | 9, 9, 7 | 4 | 0 |
| 4 | 0 | 11, 7, 7 | 4 | 0 |
| 4 | 0 | 7, 7, 5 | 3 | 0 |
| 8 | 0 | 7, 5, 5, 1, 1 | 3 | 0 |
| 8 | 0 | 9, 7, 3, 3, 3 | 4 | 0 |
| 12 | 0 | 11, 11, 9, 3, 1, 1, 1 | 6 | 0 |
| 16 | 0 | 11, 11, 11, 11, 7, 3, 3, 3, 1 | 10 | 0 |
| 20 | 1 | 9, 9, 9, 1, 1, 1, 1 | 5 | 0 |
| 24 | 1 | 9, 9, 9, 9, 9, 7, 3, 3, 3 | 10 | 0 |
| 28 | 2 | 9, 9, 9, 9, 9, 5, 5 | 9 | 0 |
| 4 | 0 | 11, 9, 7, 5, 3 | 5 | 1 |

Sea $b_0$ el valor de la última columna. Requiere
$\beta\ge b_0$. La opción con $b_0=1$ incluye en la pieza
una copia de $[2][3]+[2]$. El número de parejas ocupadas
es $4n+q'=q+2b_0$. Para la parte restante se colocan
$\beta-b_0$ rectángulos de altura tres. La cuenta de
cuadrados de NOVU, §4, sigue siendo exacta porque
$2(q+2b_0)-2=Y+4b_0$. En efecto al descontar $8b_0$ de
área se pierden $2b_0$ plazas, pero se recuperan $b_0$ por
las columnas ocupadas y $b_0$ por los rectángulos retirados.
Para (7) se conserva $\beta$ original, se usa $C_p$ igual a
doce veces la cantidad total de $\alpha$ en las piezas y se
recalculan $T,L$.

## 4. Áreas y anchos grandes

Sea $l=w-c$ y $G$ el de SIETU, §5. Para la primera elección
vuelve a bastar
$$
                          A_s\ge G+C_p+2\beta.                      \tag{8}
$$
Sirve la misma prueba para $12\alpha+4\gamma\ge C_p$ y (7).
En el caso completo hay una diferencia en las pérdidas.
No hay rectángulos de altura tres. En el paso $1\to0$ no se
pierde ninguna candidata pues a la derecha queda la pareja
final vacía. En $3\to1$, $5\to3$, $7\to5$ y $9\to7$ las
pérdidas son a lo sumo uno, dos, tres y cuatro respectivamente
por el mismo argumento de SIETU, (7). El doble del costo
adicional es a lo sumo $2(9+40)=98$ en vez de 96. Al
triplicar se tiene $3\cdot98+3F\le306$ como se necesitaba.

Tomemos $B_0=0$ si $c=0$, y en otro caso
$B_0=\max(0,c+6-2k)$, elevado a $c+6$ si $k\le2$.
Así $B-h\ge B_0$ y
$$
      C_p+2\beta\le\max(w,9(w-1-B_0)).
$$
Para $w\ge701$ y $l\ge w/4$ basta la cuenta de SIETU,
§5, con $A_s\ge w(w-4)/8$. Para $11\le l<w/4$
tenemos $L_0=0$, $k\le l+1$ y $9(w-1-B_0)\le27l$.
Alcanza
$$
                     (w-l)l\ge10w+67l/2+307 .
$$
Para $l\ge13$ vale en 13 y la diferencia crece hasta $w/4$.
Si $l=11$ se usa $\max(w,27l)=w$ y basta la desigualdad
$(w-l)l\ge10w+13l/2+307$, que se cumple desde $w=701$.

Si $l\le9$ tenemos $k\le10$, $c\ge692$. La cota de $B-h$
usada tras (6) impide $z\ge3$ porque $B-h\le w-3$.
Así se aplica (4). Si $l\le5$ entonces $k\le6$ y
$B-h-c\ge4$ por (4), contrario a $D>0$.
Si $l=7$ tenemos $k\le8$, $D\le4$ por (6).
Si $l=9$ tenemos $D\le10$, pues (4) da
$d-m\le4+\Delta$ para $k\le10$ cuando $a=2$, y una cota
aún mejor para $a=4$. Por tanto $q\le5$ y las piezas
requieren a lo sumo 60 unidades para $C_p$, lo que se tiene
por el área de la meseta de $c$ columnas e (1).

Usamos la cuenta final de SIETU, §5. Para (7) basta
$$
       \sum_{i=0}^{(w-3)/2}(12t_i-2b_i+2+6r_i)\ge D+L .
$$
Para $l=9$ se repite la estimación de SIETU, con a lo sumo
diez excepciones que cuestan a lo sumo 16 cada una y los
demás sumandos al menos dos. Para $l=7$ se tiene prefijo
no vacío porque $W-c\ge8$. Por tanto en (7) podemos usar
la pérdida con signo $L=2b_*-12T_*$ de la última pareja
del prefijo. En efecto esa pareja existe y se cuentan todas
sus posiciones, como en NOVU, §5. Es la pareja de prueba
si $\Delta=1$, y si $\Delta=0$ el último camino impar
termina con $3,2$, dando altura $w-1$. Por NOVU, §6,
$L\le3l-w+24$. En la meseta cada pareja fuera de las
primeras $q$ y la última admite la base cero por la regla 2,
con lo que aporta al menos cero. Las demás parejas son a lo
sumo siete, con costo a lo sumo 12 cada una. La pérdida con
signo basta.

## 5. Barrido

Se recorren $7\le w\le699$ impares, $0\le k\le w+1$,
$\Delta$ de paridad opuesta a $k$ y $0\le c\le w-v$ par,
con $v=k-\Delta$ salvo $v=1$ si $k=0$.
Se pide $c>0$ para $k<2$ y $B_0\le w-3$. Se usa (8) con
la cota de $C_p+2\beta$ y la cota inferior SIETU, (8),
para omitir perfiles. Se reconstruyen los sufijos restantes
como en SIETU, §6, con $c$ máximo par elegido y los filtros
de dos cortes para $k\le1$ del §2. Se vuelve a aplicar
(8) con el área efectiva.

Se procede como en SIETU, §6, con estos cambios.

* Si $k\le2$ solo se prueba $Y=0$. Siempre se usa $B_1=B_0$.
  Se aplica (8) con $C_p\le\max(0,9Y-12)$ antes de buscar
  el menor $j$ admisible.
* Para admitir $j$ se prueba alguno de los cuatro valores de
  $U$ del §1, con $M\ge0$, $X\ge0$, $k+m\ge1$ si $U=6$,
  las restricciones de tres unitarios del §2 para $U=2$
  y (5) cuando procede. Si $c>0$ se requiere algún $a$ como
  en el §2 que cumpla (3) y (4), con $a=4$ solo para $U=4$.
* Elegimos las piezas del §3. Se verifica la cabida y el
  gasto de área como en SIETU. Para $Y>0$, $j$ está fijado.
  Para $Y=0$ el menor $j$ sirve tanto en (7) como para acotar
  el apilamiento por el máximo de $D$. Ante un fallo de (7)
  se busca en la segunda tabla una opción con las copias
  de $\beta$ disponibles y con a lo sumo $C_p/12+T+1$
  copias de $\alpha$ de acuerdo con la primera elección.
  Se verifica la cabida, se recalculan las posiciones y se
  comprueba (7) con la nueva elección.

El barrido siempre obtiene la capacidad. Esto prueba NC35.
$\square$

## 6. Reproducción

El [programa](control_no_colineales_en_cuatro.cpp) verifica
25 piezas con 1 762 celdas y 757 cotas de incidencia del §2.
En el §5 recorre 5 809 562 sufijos, 247 582 776 ensayos y
40 389 516 controles de posiciones. El [registro](no_colineales_en_cuatro.log)
se reproduce con aserciones activas.

~~~sh
c++ -O3 -std=c++17 control_no_colineales_en_cuatro.cpp -o control_no_colineales_en_cuatro
./control_no_colineales_en_cuatro | diff - no_colineales_en_cuatro.log
~~~
