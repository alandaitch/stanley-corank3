# Promover un centro y liberar una cara

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ de rango tres sin lazos. Trabajamos en su simplificación con
los pesos de sus clases paralelas. Sea $h$ el vector del complejo de
independencia del dual. Fijemos enteros $a\ge1$, $b\ge2$.

En una recta $A$ hay un centro $p$ de peso $2b$, otros $u\ge2$
centros de peso $a$ y $t\ge0$ centros de peso $a+b$. Se distinguen
los grupos aun si coinciden algunos pesos. Todos los puntos restantes
son ordinarios de peso $b$. Hay $g$ de ellos en $A$ y $s\ge6$ fuera.

Cada centro divide los $s$ exteriores en partes por sus rectas
distintas de $A$. Sea $P_p$ la partición de $p$ y use la notación
de [Exceso de parejas](EXCESO_DE_PAREJAS.md), abreviado EP.

- $d_p=\sum_{k\in P_p}(k-1)$.
- En las $u$ filas de peso $a$ sea $B$ la suma de $k-1$ sobre todas
  las partes $k$. Por cada parte $k\ge3$ de ellas anote $q=k-2$.
- En las $t$ filas de peso $a+b$ anote $q=k-1$ por cada parte $k\ge2$.
- Sean $R$ la suma de las entradas $q$ y $o$ el número de impares.
  Se cuentan repeticiones. Sea $R_0$ la suma de $|L|-2$ sobre todas
  las rectas sin centros, contando puntos.

**Teorema candidato a mano.** Basta
$$
                         d_p+2R+R_0\le s                            \tag{1}
$$
para que $h$ sea una O-sucesión pura.

**Corolario.** Sea $r$ el rango del dual. Si $h_{r-3}\ge h_{r-4}$
y hay una recta con un punto de peso cuatro y todos los exteriores
de peso dos, entonces $h$ es una O-sucesión pura. En particular se
quita toda la salvedad del caso 2 de
[Formas de cuatro](FORMAS_DE_CUATRO.md), abreviado FC.

En efecto, por las reducciones de FC, §§2–3, solo resta un cuádruple,
con pesos uno, dos y tres en el resto de $A$, al menos seis exteriores
y al menos otros dos centros de peso uno o tres. Si no hay unitarios
se aplica FC. Si hay uno se aplica EP, caso 1. En los demás casos tome
$a=1,b=2$ y use (3) de FC, que es (1). El corolario hereda el uso de
cómputo en resultados previos.

## 2. Casos sin cambiar los centros

Para los repartos de esta sección se mantienen los pesos. Cuando
$t\ge1$ y $B\le u\lfloor s/2\rfloor$ se aplica
[Canje de rayos](CANJE_DE_RAYOS.md), abreviado CR. En particular
esto cubre $t\ge1$ y $B<s$.

Si $t=0$ y $B<s$, llame $m$ a la cantidad de entradas. Las partes
largas de los $u$ centros miden $q+2$. Hay $P=B-R-m$ doses y
$J=us-2B+R$ unos. Distribuya las largas en dos filas $V,W$ de modo
que en $W$ solo haya ternas entre las largas. Para verlo, ponga las
$l$ ternas aparte. Las demás largas miden en total a lo sumo
$2(R-l)\le s-2l$. Deje $\lceil l/3\rceil$ ternas en $W$ y ponga
las demás en $V$ con las otras largas. En $V$ caben por
$3\lfloor 2l/3\rfloor\le2l$. En $W$ caben por
$3\lceil l/3\rceil\le l+2\le s$.

Los $P$ doses caben en esas mismas dos filas, pues al llenarlas
con ellos se pierden a lo sumo dos posiciones por paridad y
$$
           2P+R+2m=2B-R\le 2s-2.
$$
Complete con unos. Ponga en el eje $X$ primero $p$ y luego $W$, en
el eje $Y$ primero $V$ y luego todas las filas de unos. Desde $p$
se admiten tamaños a lo sumo tres porque su peso es $2b$.
Las demás transiciones son refinamientos. Se usa el núcleo de EP,
§3, con las mismas partes originales y coste a lo sumo
$2d_p+3R+2R_0$. Si $R=0$, no hay coste de las $u$ filas y el coste
es estricto frente a $2s$ si hay alguna larga visible por $p$.
Así también en ese caso rige la construcción de FC, §§3–4, con
dilatación $b$.

Queda $B\ge s$. Si $s$ es impar y $o\le u$, se usa el reparto de EP,
§2, caso 3. Precisamos la extensión a $t=0$ y a $B$ que no exceda
$u\lfloor s/2\rfloor$. Todas las entradas se ponen en las $u$ filas,
lo que requiere $B\ge R+m$ y $us-2B+R\ge u-o$. Lo primero se sigue
de $B\ge s\ge2R$. Lo segundo vale porque al menos $u-o$ filas
originales requieren un uno y el cambio solo agrega unos. Se ponen
las largas pares y la mayor impar, si existe, en la primera fila.
Las demás impares van en orden decreciente, una por fila. Se completa
como en EP, con refinamientos en $Y$. El eje $X$ lleva $p$ y luego
las $t$ filas de unos. Para $t=0$ no crece ninguna parte. Para
$t\ge1$ podemos suponer $B>u\lfloor s/2\rfloor$, como en EP, §3.

Si $s$ es par y hay a lo sumo una entrada, use EP o CR cuando $t\ge1$.
Para $t=0$ ponga la única larga si existe en una fila de $Y$ que
quedará sola. Las demás filas van en $X$ después de $p$ por cantidad
no creciente de doses. Caben los doses porque a lo sumo una fila
pierde una posición por paridad y la cantidad de unos disponible
tiene la paridad debida. Rige el mismo argumento del núcleo.

## 3. Cambio de pesos con la misma serie

En adelante $B\ge s$ y hay al menos dos entradas. Si $s$ es impar
tenemos $o>u$. Quite a $p$ como centro y cuéntelo como un ordinario
de $A$. Promueva un centro de peso $a$ a peso $a+b$. Las cantidades
nuevas son
$$
                g'=g+1,\quad u'=u-1,\quad t'=t+1 .
$$
Se mantiene la masa de $A$. Tome las listas numéricas siguientes.

1. En la primera de las $t'$ filas de peso $a+b$ ponga todas las
   partes $q+1$ y complete con unos. Las otras filas son de unos.
   Se puede porque $\sum(q+1)\le2R\le s$.
2. En las $u'$ filas de peso $a$ ponga $B-s$ doses en total y
   complete con unos. En efecto $2B\le us+R$ por la cuenta original
   de unos, de modo que $2(B-s)\le (u-2)s+R$. Si $s$ es par basta
   $R\le s$. Si es impar se tiene $u<o\le R\le s/2$, de modo que
   $R+u-1\le s$. Así $B-s\le (u-1)\lfloor s/2\rfloor$.
3. Conserve todas las longitudes de al menos tres de las rectas sin
   centros y agregue una longitud libre $k+2$ por **cada** parte
   $k\in P_p$, incluidos los unos.

No se exige una geometría nueva. Probaremos que basta construir un
núcleo simple de $d=s+g'$ puntos con las siguientes longitudes de
al menos tres, con repeticiones. Use $g'$ si corresponde, las partes
largas de las nuevas filas y las longitudes libres del paso 3. La
serie del núcleo se prescribe por el numerador
$1-\sum_K y^{d-K}$ hasta el grado $d-3$. Luego se dilata por $b$ y
se insertan las nuevas filas.

**Identidad.** Escriba $n$ para la masa total, $w_A$ para la masa de
$A$, $X=x^b$ y $P(x)=x^n(1-x^{-1})^3H(x^{-1})$ para una serie final
$H$. Trabajamos módulo el **espacio vectorial** de los polinomios en
$X$ de grado a lo sumo dos, sin multiplicar congruencias. Tanto para
los datos originales como para la construcción, por CR, §3, resulta
$$
 P(x)\equiv x^n-x^{w_A}-\sum_{K\ {\rm libre}} X^K
               -\sum_{\rm centros\ v} x^{a_v}
                             \sum_{k\in P_v}(X^k-1).                 \tag{2}
$$
En efecto, al telescopar (4) de CR se cancela el término inicial
del núcleo y se agrega el término del grupo común que cancela su
longitud. Por cada parte se cancela también el término $-X^k$ del
núcleo cuando $k\ge3$. Los términos restantes del núcleo tienen
grado a lo sumo dos en $X$. No hace falta imponer una cuenta de
parejas nueva. Para los datos originales también se obtiene (2)
directamente de las masas de rectas y las incidencias de puntos.

En (2) las nuevas longitudes $k+2$ sustituyen la contribución de
$p$ salvo términos en $X^2$. Para las dos clases de pesos $a,a+b$,
la suma antes del signo negativo es $x^a$ por
$$
 (us-2B)(X-1)+B(X^2-1)+Xts(X-1)
       +\sum_q X\big(X^{q+1}-1-(q+1)(X-1)\big).                     \tag{3}
$$
Esto se comprueba expandiendo. En una parte de tamaño $q+2$ del
primer peso, el término corrector de la suma es
$X^{q+2}-1-(q+1)(X^2-1)+q(X-1)$. La fórmula es válida aun si
$us-2B<0$. Las filas nuevas dan (3) con $u-1,t+1,B-s$ en lugar de
$u,t,B$. La diferencia es
$s((X-1)-(X^2-1)+X(X-1))=0$.

Por tanto la diferencia entre los dos polinomios $P$ tiene grado
a lo sumo dos en $X$. Se anula con sus dos primeras derivadas en
$x=1$ porque ambas series son polinomios. Como $x^b-1$ tiene raíz
simple en uno, la diferencia es cero.

## 4. La cara liberada

Todas las filas se insertarán en $Y$. Su primera composición es el
grupo $g'$ seguido de las partes de la primera fila de peso $a+b$.
Use las variables de exponentes $X,Y,Z$ para el núcleo simple,
independientes de la notación polinómica del §3. Trabajamos hasta
el grado $d-3$. Cada longitud $K\ge3$ pide excluir los múltiplos de
un generador de grado $d-K$, en un cono de ancho $K-2$.

En la cara $Y=0$ use los generadores $X^c Z^{d-c-K}$ por las partes
largas de la composición, donde $c$ es la suma de las partes previas.
Se incluye el grupo común $g'$ si es largo. Sea
$$
       r_*=\max_q(q-1),\qquad M=\max P_p .
$$
Salvo el grupo común, los múltiplos de esos generadores tienen
exponente de $Y$ menor que $r_*$. Tenemos $R\ge r_*+2$ porque
hay al menos dos entradas.

Las dos caras restantes se usan para los conos libres. Para colocar
un ancho $k$ en una cara a partir de la abscisa $c$ use exponentes
$c,d-c-k-2$ en el eje de abscisas y el otro eje de la cara.
Las abscisas de los múltiplos son $c,\ldots,c+k-1$ dentro de
$0,\ldots,d-3$.

- En $X=0$ coloque consecutivamente con abscisa $Y$ desde $g'+r_*-1$
  el prefijo más largo de anchos de $P_p$ que quepa, en orden no
  creciente. La capacidad es $s-1-r_*$. El primer ancho cabe por
  $M\le d_p+1\le s-2R+1$. No caben todos porque suman $s$.
- En $Z=0$ coloque consecutivamente con abscisa $X$ desde $M+1$ los
  anchos restantes y los de las rectas sin centros originales.
  Reserve las últimas $r_*$ posiciones, para tener $Y\ge r_*$
  en todo múltiplo.

En efecto, si $k$ es el primer ancho que no cupo y $Q$ la suma que
queda de $P_p$, entonces $Q\le r_*+k$. Como
$d_p\ge M+k-2$, la capacidad neta del segundo paso después de
reservar $R_0$ es
$$
 d-2-(M+1)-r_*-R_0
  \ \ge\ d_p+2R-2-M-r_*
  \ \ge\ k+2R-4-r_* .
$$
Esto alcanza porque $R\ge r_*+2$.

**Separación y pureza.** Los conos de cada cara son disjuntos por
sus abscisas. Los de $Y=0$ fuera del grupo común tienen $Y<r_*$
en sus múltiplos, mientras que en las otras caras se exige $Y\ge r_*$
pues $g'\ge1$. Los de $X=0$ tienen $X\le M-1$, frente a $X\ge M+1$
en $Z=0$. Si hay grupo común, sus múltiplos satisfacen $Y\le g'-3$,
separado por al menos dos de los de $X=0$. Frente a los de $Z=0$,
su generador $Z^s$ tiene mínimo común múltiplo con el de longitud
$K$ de grado $s+d-K\ge d-1$. En efecto $K\le s+1$ tanto para
$K=k+2$ por la cota de $M$ como para las demás por (1).

Si un monomio permitido de grado menor que $d-3$ no pudiera crecer,
sus tres productos por las variables caerían en tres conos distintos.
Un generador que dividiera dos productos dividiría el monomio.
Dos productos no pueden caer en los conos de $Y=0$ porque hay al
menos dos posiciones entre sus intervalos de abscisas. Si el producto
por $Z$ cae en el grupo común, no puede haber otro en $X=0$ ni en
$Z=0$ por las separaciones anteriores. En el segundo caso el mínimo
común múltiplo debería tener grado a lo sumo $d-2$.

En otro caso el producto por $Z$ tampoco puede caer en $Z=0$, pues
el generador ya dividiría el monomio. Si cae en un cono de $Y=0$,
el producto por $X$ no puede caer en esa misma cara ni en las otras
porque conserva el exponente $Y<r_*$. Si cae en un cono de $X=0$,
el producto por $X$ no puede caer en $X=0$, cuyo generador no usa
$X$, ni en $Z=0$ por el margen en $X$. Tampoco en $Y=0$ porque
conserva el exponente $Y\ge g'+r_*-1$. Esto prueba la pureza.

Por la disjunción se obtiene la serie prescrita del núcleo.
Las ventanas de [Tres unitarios colineales](TRES_UNITARIOS_COLINEALES.md),
§5, dan la inclusión de la proyección en la primera escalera por los
conos de $Y=0$. Dilate por $b$. Inserte en $Y$ las $t'$ filas de
peso $a+b$ en el orden dado y luego las $u'$ de peso $a$ por cantidad
no creciente de doses. Son refinamientos salvo quizá la transición
desde el último peso $a+b$ al primero de peso $a$, con tamaños de
llegada a lo sumo dos. Para esa transición basta el peso de salida
al menos $b$, como en CR, §3. El ideal resultante es puro y por la
identidad del §3 tiene la serie buscada. $\square$

## 5. Control auxiliar

El [programa](control_promover_un_centro.py) construye 648 ideales
en la rama que cambia los pesos. Usa dos centros de peso $a$ y
cero o uno de peso $a+b$ antes de la promoción. Varía $14\le s\le22$,
$g\in\{0,1,3\}$ y $(a,b)\in\{(1,2),(2,2),(1,3),(4,2)\}$.
Prueba tres elecciones de las partes largas y de los rayos de $p$.
Construye rectas originales sin repetir parejas y completa con
las de dos puntos. Controla la disjunción de conos, las inclusiones
al insertar y las alturas de las columnas generadas por los maximales
finales. Por esas columnas compara los 35 721 coeficientes de los
numeradores con las masas e incidencias originales.

El [registro](promover_un_centro.log) se reproduce con Python 3 y
las aserciones activas. Es un control, independiente de la prueba.
