# Tres cajas necesarias para pasar a prefijos ideales

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Se trabaja con ideales de orden puros de monomios. Una M-partición consiste en
intervalos disjuntos que los recubren y terminan en maximales. Un *M-shelling*
es una M-partición con un orden de sus intervalos en que todo prefijo es un
ideal de orden. Un mismo vector puede realizarse tanto por un ideal que admite
ese orden como por uno que lo excluye para todas sus M-particiones, incluso si
el vector viene de una matroide. Véase [Dos ideales de grado catorce](DOS_IDEALES_DE_GRADO_CATORCE.md).

Fijado el vector, un paso de tamaño $k$ retira $k$ intervalos y pone $k$
nuevos, conservando los demás como conjuntos de monomios. El resultado debe
ser una M-partición en las mismas variables con el mismo vector de grados.
El ideal de orden puede cambiar y las cajas nuevas no tienen prescripción
alguna de formas, orígenes ni emplazamientos de sus maximales.

**Resultado candidato asistido por cómputo.** Para cada $m\ge1$ hay una
matroide de corrango tres y rango $26m-3$ con una realización de su vector
$h$ por una M-partición en tres variables que cumple lo siguiente.

- Su ideal tiene una sola M-partición. Ningún orden de ella da prefijos ideales.
- No admite ningún paso no trivial de tamaño a lo sumo dos.
- Tiene exactamente seis vecinos a distancia tres, todos con un orden de
  las cajas que da prefijos ideales. Aquí se distinguen los tres ejes.

Por tanto ni una cadena de pasos de tamaño a lo sumo dos ni una
repartición gratuita de cada ideal alcanzan para pasar a un *M-shelling*.
Tampoco ayudaría permitir cambios globales de nombres de las variables,
pues la primera jugada efectiva se podría conjugar por esa permutación.
La afirmación se refiere a cajas conservadas por entero. No se ha pedido
que solo se conserven sus maximales.

La familia infinita se obtiene por una rigidez de las M-particiones bajo
dilatación, válida en cualquier dimensión y demostrada en el §4 a mano.

## 2. Un ejemplo en grado 23

Sea $N$ de rango tres sin lazos, con puntos $0,1,\ldots,5$ de pesos
$9,5,4,3,3,2$ respectivamente. Las únicas rectas largas son
$\{1,3,5\},\{0,3,4\},\{2,4,5\}$. Se pueden tomar $3,4,5$ como vértices de
un triángulo real y $0,1,2$ en los interiores de sus tres lados respectivos.
Las masas de todas las rectas son $15,14,13,11,10,9,9,8,7$.
Los tres primeros puntos tienen cuatro rectas cada uno y los otros tres
tienen tres cada uno. Por [Diferencias](DIFERENCIAS.md), §2, el vector
de independencia de $N^*$ es
$$
 h=(1,3,6,10,15,21,28,36,45,55,66,77,87,95,101,104,103,99,91,78,60,40,21,7).
$$

Las cajas en exponentes se dan como $[b,p)=\prod_i[b_i,p_i)$ con extremos
superiores excluidos. El sitio $p$ representa el maximal $p-\mathbf1$.
Esta es la M-partición inicial.

| Caja | $b$ | $p$ |
|---|---|---|
| $R$   | $(0,0,0)$ | $(11,7,8)$ |
| $P_0$ | $(11,0,0)$ | $(14,3,9)$ |
| $Q_0$ | $(11,3,0)$ | $(13,7,6)$ |
| $P_1$ | $(0,7,0)$ | $(12,11,3)$ |
| $Q_1$ | $(0,7,3)$ | $(8,10,8)$ |
| $P_2$ | $(0,0,8)$ | $(5,9,12)$ |
| $Q_2$ | $(5,0,8)$ | $(11,5,10)$ |

Los siete sitios suman 26 cada uno. Las cajas son disjuntas y su unión
coincide con la de los intervalos $[0,p)$ de esos sitios, como comprueba
el control celda por celda. Si la partición tuviese prefijos ideales,
$R$ iría primera. Ninguna otra puede ir segunda. Para los $P_i$, tomados
en orden cíclico, los monomios de exponentes $(10,0,8),(11,6,0),(0,7,7)$
son vecinos inferiores necesarios que faltan en $R$. Para los $Q_i$
sirven $(11,2,0),(0,7,2),(4,0,8)$. La unicidad se verifica en el §3.

Un paso suficiente retira $Q_1,P_2,Q_2$ y pone estas tres cajas.

| Caja | $b$ | $p$ |
|---|---|---|
| $A$ | $(0,0,8)$ | $(6,7,13)$ |
| $B$ | $(6,0,8)$ | $(11,3,12)$ |
| $C$ | $(0,7,3)$ | $(5,9,12)$ |

El orden $R,A,B,P_0,Q_0,P_1,C$ tiene prefijos ideales, como puede verse
comprobando en cada caja que todas las celdas de sus caras inferiores
tienen sus vecinos anteriores en el prefijo si existen.
Para $[a]=1+t+\cdots+t^{a-1}$, una caja de lados $a,b,c$ terminada en
grado 23 aporta $[a][b][c]$ a la serie invertida $t^{23}H(1/t)$.
El paso respeta el vector por la identidad
$$
 [5]\big([8][3]+[9][4]+[6][2]\big)
 =[5]\big([6][7]+[3][4]+[2][9]\big),
$$
que se comprueba al multiplicar por $(1-t)^3$.

## 3. Exhaustividad del control en grado 23

Para la unicidad hay que recubrir los siete maximales, cada uno con una
sola caja. En toda M-partición, cada coordenada positiva $b_i$ de un origen
debe figurar como coordenada $i$ de otro sitio. En efecto, la caja que
contiene $b-e_i$ ha de detenerse allí en esa dirección, pues no contiene $b$.
Además, toda celda dominada por un solo maximal tiene que pertenecer a la
caja de ese maximal. Estas dos condiciones dejan respectivamente
$27,4,8,4,8,4,8$ alternativas para las cajas de la primera tabla.
Al tomar una por sitio, exigiendo disjunción y cubrimiento, solo sobrevive
la tabla misma.

Para los pasos se enumeran los $98\,280$ intervalos $[b,p)$ con $|p|=26$,
$p_i\ge1$ y $0\le b_i<p_i$. Sus aportes a la serie invertida dan 514
polinomios distintos. Para compararlos se evalúan en $4096$. Los coeficientes
en cualquier suma de hasta tres aportes no exceden
$3\binom{25}{2}=900$, por lo que los dígitos en esa base determinan los
coeficientes sin acarreo.

Elegidas las $k$ cajas retiradas, $1\le k\le3$, se prueban todas las listas
no decrecientes de $k$ aportes con la misma suma. Para cada lista se
corresponden los aportes con cajas geométricas que los realizan.
Se excluyen las cajas retiradas para medir exactamente $k$ cambios y se
exige disjunción con las conservadas y entre las nuevas. El orden de
la búsqueda se fija como sigue. Sean $U$ la unión de las cajas ya fijadas
y $D$ la unión de sus intervalos completos $[0,p)$.

1. Si $D\setminus U$ no es vacío, se elige una de sus celdas. Toda
   completación tiene que cubrirla con una de las cajas pendientes.
   Se prueban todas las que la contienen.
2. Si $U=D$ y faltan cajas, se prueban todas las que tengan los vecinos
   inferiores de su origen ya en $U$. Esto basta porque, en cualquier
   completación, una celda de menor grado fuera de $U$ será el origen
   de alguna caja pendiente y tendrá todos esos vecinos en $U$.
3. Al terminar se exige $U=D$. Como los sitios suman 26 y son distintos,
   la unión es un ideal puro con la M-partición buscada.

Descartando duplicados se obtienen 0, 0 y 6 vecinos para los tres tamaños.
Los seis retiran las mismas tres cajas y se verifica un orden de prefijos
ideales para cada uno. El primer orden indicado en el §2 es uno de ellos.

## 4. Descenso exacto de las M-particiones

**Lema.** Sea $H$ un polinomio de grado $r$ y $q,m$ enteros positivos.
Multiplicar por $m$ todas las coordenadas de todos los extremos de las
cajas es una biyección entre las M-particiones de ideales de orden puros
en $q$ variables con serie $H(t)$ y las de tales ideales en $q$ variables
con serie
$$
                       [m]^q H(t^m).
$$
Conserva los órdenes con prefijos ideales y la cantidad de cajas en común
entre dos particiones.

**Demostración.** La ida sustituye cada celda por un cubo de lado $m$.
Para la vuelta, invirtamos la serie dilatada en su grado $mr+q(m-1)$
y multipliquemos por $(1-t)^q$. Si los lados de una caja $B$ se denotan
por $a_{B,i}$, resulta
$$
       \sum_B\prod_{i=1}^q(1-t^{a_{B,i}})
       =(1-t^m)^q\,t^{mr}H(t^{-m}).
$$
Si algún lado no fuese múltiplo de $m$, el menor lado $a$ con esa propiedad
aparecería con coeficiente estrictamente negativo en la izquierda.
En efecto, las sumas de dos o más lados que dieran $a$ usarían solo
lados menores, todos múltiplos de $m$. La derecha tiene coeficiente
cero en ese grado, lo que es imposible.

Al fijar todas las coordenadas salvo una, las celdas del ideal en la
recta resultante forman un segmento inicial, dividido en intervalos de
longitudes múltiplos de $m$. Cada extremo de cada intervalo es por ello
múltiplo de $m$. Recorriendo todas las rectas en cada dirección se obtiene
la divisibilidad de todos los extremos de las cajas. Dividiendo por $m$
se recupera una M-partición de un ideal puro de grado $r$. La serie de
este ideal es $H$ por la fórmula de la ida. La dilatación y su inversa
preservan la propiedad de ser ideal para toda unión de cajas y respetan
la igualdad de intervalos. Esto prueba las demás afirmaciones. $\square$

El lema usa la existencia de la M-partición. Para ideales puros sin esta
hipótesis, véase el obstáculo en [Descenso](../../continuacion-ponderada/geometry/DESCENSO.md).

**Corolario en cualquier corrango.** Se parte del §6 de
[Orígenes y subconjuntos](ORIGENES_Y_SUBCONJUNTOS.md), abreviado OS.
La instancia revisora de esta nota sugirió incluir la recíproca en
términos de sumas, con la multiplicidad de las masas irreducibles.

Sea $N$ una matroide simple de rango $q\ge1$, con pesos enteros
positivos $a_p$. Sea $H$ la serie $h$ del complejo de independencia
del dual de su expansión por esos pesos. Si hay una M-partición en $q$ variables con
serie $H$, los lados de sus cajas y los pesos de los puntos generan
el mismo monoide aditivo, es decir, dan las mismas sumas con repeticiones
y con la suma vacía. En particular tienen el mismo máximo común divisor,
también igual al de todas las coordenadas de los extremos de las cajas.

Para un valor positivo $a$ de este monoide que no sea suma de otros dos
valores positivos del monoide, el número de apariciones de $a$ entre
todos los lados, con multiplicidad, es
$$
                  \sum_{p:\ a_p=a} h_{|N|-q}((N/p)^*).
$$
Aquí $|N|$ es el número de puntos de la simplificación, y el vector en
la derecha se toma para el complejo de independencia, sin usar pesos.

**Demostración.** Sea $n=\sum_p a_p$ y $P=(1-t)^qt^{n-q}H(t^{-1})$.
Por OS, (9), con $D$ recorriendo los conjuntos generadores de $N$,
$$
 P=\sum_B\prod_{i=1}^q(1-t^{a_{B,i}})
   =(-1)^q\sum_D\prod_{p\in D}(t^{a_p}-1).
$$
Los exponentes del soporte de $P$ son sumas de lados y también sumas
de pesos. Recíprocamente, todos los lados son sumas de exponentes de
ese soporte. Si hubiese una excepción, el menor lado excepcional no
podría ser suma de dos o más lados, por la minimalidad. Por tanto
aparecería en el soporte con coeficiente estrictamente negativo.

Lo mismo vale para los pesos. Al elegir un solo factor no constante,
el punto $p$ contribuye al coeficiente de su peso con
$$
 (-1)^q\sum_{D\ni p}(-1)^{|D|-1}=-h_{|N|-q}((N/p)^*)<0 .
$$
En efecto, los $D\setminus\{p\}$ que se suman son exactamente los
generadores de $N/p$. Se aplica la fórmula de OS con rango $q-1$,
todos los pesos uno y tomando el término constante de la serie
invertida después de multiplicar por $(1-t)^{q-1}$. El coeficiente
final es positivo porque $N/p$ no tiene lazos, como $N$ es simple.
Esto incluye $q=1$, cuando $N/p$ es vacío. Por tanto el menor peso
que no fuese suma de exponentes del soporte también aparecería
con coeficiente estrictamente negativo, contradicción.

Los tres monoides coinciden. En un valor irreducible solo contribuyen
los factores individuales de las dos expresiones de $P$, lo que prueba
la multiplicidad indicada. La afirmación sobre los extremos se sigue
del argumento de las rectas del lema y de que cada lado es diferencia
de coordenadas. $\square$

Finalmente al multiplicar los pesos del ejemplo por $m$, el numerador
directo se obtiene evaluando el polinomio original en $t^m$. La serie pasa a $[m]^3H(t^m)$.
El lema transporta íntegramente el cálculo del §3 a grado $26m-3$.

## 5. Reproducción

El [control](control_tres_cajas_necesarias.py) calcula también la serie por
conteo de conjuntos generadores según las clases paralelas que tocan.
El [registro](tres_cajas_necesarias.log) se reproduce con Python 3.10 o
posterior y las aserciones activas.

~~~sh
python3 -B control_tres_cajas_necesarias.py | diff - tres_cajas_necesarias.log
~~~
