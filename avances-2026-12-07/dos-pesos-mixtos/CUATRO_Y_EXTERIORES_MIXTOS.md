# Una recta larga con cuádruples y pocas incidencias unitarias

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

**Teorema candidato.** Sea $N$ de rango tres sin lazos. Los puntos de
la simplificación se ponderan por las multiplicidades de las clases
paralelas. Supongamos que el peso máximo es cuatro. Escriba $r$ para
el rango de $N^*$ y $h$ para el vector de su complejo de independencia.
Para cada recta $L$ de la simplificación, incluidas las de dos puntos,
denote su masa por $w_L$. Fije una recta $A_0$ de masa máxima y ponga
$$
 \begin{gathered}
 W=r-2,\quad c_L=(w_L-5)_+,\quad B=c_{A_0},\quad K=W-B,\\
 H=h_{r-3},\quad k=H-h_{r-2},\quad T=h_r,\quad J=h_{r-1}-T,
 \quad F=2T-J .
 \end{gathered}
$$
Si se cumple
$$
 \begin{gathered}
 K\ge6,\qquad W\ge10^{25}K^4,\qquad
 \delta=H-h_{r-4}\ge0,\\
             0<k\le10^{12}K,\qquad F\le H/100 ,
 \end{gathered}                                                     \tag{1}
$$
entonces $h$ es una O-sucesión pura.

La prueba es a mano para exteriores mixtos. Se usa un resultado previo
con intervención de cómputo cuando todos los exteriores son dobles.
El margen se ha elegido amplio. No se necesitan cotas adicionales
sobre los números de rectas de tipos $31$ y $41$.

## 2. Las masas exteriores

En (1) tenemos $B>0$ y masa exterior a $A_0$ igual a $K$.
Escribimos $m_i$ para el número de rectas de masa $i$, y $F_j$
para la suma del número de rectas por punto menos uno sobre los
puntos de peso $j$. De [Diferencias](DIFERENCIAS.md), §2, tenemos
$$
 \begin{gathered}
 H=\binom{W+1}{2}-\sum_L\binom{c_L+1}{2}\le2WK,\qquad
 \delta=K-\sum_{L\ne A_0} c_L,\\
 k=m_{\ge5}-1-\delta,\qquad F=F_1 .
 \end{gathered}
$$
Para la cota de $H$ basta descontar el término de $A_0$.
Para $F$ se toma el coeficiente de grado $r+2$ del numerador.
La fórmula de ese apartado alcanza este grado porque solo se pierde
la contribución del vacío, en grado $r+3$.

Un punto de $A_0$ es simple aquí si cada recta por él distinta de
$A_0$ contiene un solo exterior. Sea $N_j$ la cantidad de esos puntos
de peso $j$ y $N_*=\sum N_j$. Cada pareja de exteriores descarta
a lo sumo un punto de $A_0$ al buscar los simples. En consecuencia
$$
     N_*\ge(B+5)/4-\binom K2\ge W/5,\qquad F\ge N_1K/4 .
$$
En particular, si todos los exteriores fueran unitarios, se tendría
$F\ge K(N_*-1)$ por las rectas de cada exterior con los simples,
contradiciendo (1). En ese caso también cada simple de peso tres
aportaría $K$ rectas de tipo $31$, y cada simple de peso dos, $K$
rectas de masa tres.

Ahora $N_1\le2W/25$, de modo que hay al menos $3W/25$ simples de
peso dos o más. No puede haber un exterior de peso al menos tres,
pues con él darían otras tantas rectas de masa al menos cinco y
solo hay $k+\delta$ fuera de $A_0$. Si todos los exteriores pesan
dos, ya tenemos el resultado por el corolario de
[Promover un centro](PROMOVER_UN_CENTRO.md).

Nos queda el caso mixto con unitarios y dobles fuera. Fije un doble
exterior. Cada triple o cuádruple de $A_0$ da con él una recta de masa
al menos cinco, y los cuádruples dan incluso masa al menos seis.
Tales rectas son distintas, aun para centros no simples. Hay así
a lo sumo $k+\delta$ triples y cuádruples en total, de los cuales
a lo sumo $K$ son cuádruples. En particular
$$
                        N_2\ge W/12 .                               \tag{2}
$$

## 3. Objetivos de las edades

Sean $s$ y $R$ los números de rectas de tipos $31$ y $41$. Sea
$V=m_4-s$, y sea $L_0$ la suma de $m_3$ y el número de rectas de
masa cinco sin triples ni cuádruples. Sea $D_+$ el número de
rectas de masa al menos seis sin triples ni cuádruples. Por (2),
usando tanto un exterior unitario como uno doble, y por las cotas
de los centros en el §2,
$$
 \begin{gathered}
 V,L_0\ge W/12,\qquad s\le K(k+\delta),\qquad R\le K^2,\\
 0\le D_+\le K,\qquad F_4\le R+K .
 \end{gathered}                                                     \tag{3}
$$
En efecto $F_4$ cuenta las rectas distintas de $A_0$ que contienen
un cuádruple. Cada una
es de tipo $41$ o tiene corte positivo.

Escriba $C=h_{r-2}-h_{r-1}$ y use los parámetros
$$
            M=C-2k,\qquad \eta=J-C,\qquad X=F-s-R-L_0 .
$$
Se tiene
$$
              M=s+V+\delta-F_4,\qquad
              \eta=L_0+V+D_+,\qquad X\ge-1 .                       \tag{4}
$$
En efecto por Diferencias,
$C=2k+m_4+\delta-F_4$ y $J-C=m_{\ge3}-1-F_3-F_4$.
Todos los triples y cuádruples están en $A_0$ y hay al menos uno,
de modo que $1+F_3+F_4$ cuenta exactamente las rectas con alguno
de esos puntos. Para la última cota escriba $i_L$ para el número
de unitarios en cada recta y $u$ para el total. Entonces
$F=\sum(i_L-1)_+-u+\#\{L:i_L>0\}$. La suma es al menos $u-1$ por
conexión de los unitarios y cada recta contada en $s+R+L_0$
contiene un unitario. Esto prueba (4).

Por tanto
$$
 \begin{aligned}
            M&\ge W/12-K^2-K,\\
         \eta-M&\ge W/12-K(k+\delta)-\delta,\\
         F-\eta+M&=X+2s+R+\delta-D_+-F_4\ge -1-2K .
 \end{aligned}                                                       \tag{5}
$$

## 4. Construcción con dominós y cuadrados

Usamos el tablero B de [Reserva](RESERVA_DE_EDADES.md), §2, y el
método de [Mezclas](MEZCLAS_EN_RECTAS_LARGAS.md), §4. En el
triángulo entero $x,y\ge0$, $x+y<W$, se dejan $\delta$ huecos al
principio y se ponen los cortes positivos en orden creciente. Un corte
$c$ en $[a,a+c)$ deja sus columnas a altura $W-a-c$. Tenemos un
rectángulo de ancho $K$ y alto $B$ y una parte superior de área
$E\le K(K+1)/2$.

La edad es la distancia mínima a una marca avanzando arriba o a la
derecha. Bastan las frecuencias $(T,J,C,k)$ de cero a tres. En
efecto, las marcas $(x,y)$ dan maximales $(x,y,r-x-y)$. En grado
$r-i$ se cuentan las celdas con edad a lo sumo $i$ y suma de coordenadas
a lo sumo $r-i$. Hasta $i=3$ esto equivale a tomar las primeras
$i+1$ frecuencias. Para $i\ge4$ se usa toda la parte del tablero
hasta la diagonal correspondiente, que ya da el valor requerido
por Diferencias. Las correcciones por puntos de peso cuatro en
el numerador solo comienzan en grado $r-1$.

Fijamos las $E$ celdas de arriba con marcas y los $k$ treses en $3k$
filas adyacentes por debajo como en Mezclas, (5). Se coloca cada
tres en una barra de ancho dos al borde derecho con una única marca
en la esquina superior derecha y marcas en el resto del ancho.
Sus aportes conjuntos son $2k$ doses, $2k$ unos y
$$
            F_*=2E+2(3K-6)k\le7\cdot10^{12}K^2 .
$$
Debajo agregamos $q=10^{13}K^2$ bandas del segundo tipo de Mezclas,
§4. Se trata de catorce filas con dos filas de dominós verticales
encima de la pieza de doce por seis de $\xi=4$ al extremo derecho,
y dominós verticales en el resto. Por banda el aporte a
$(C,\eta,F)$ es $(15,7K-13,7K-36)$, sin treses.

Quedan por usar $Q$ cuadrados ordinarios, $n_2$ dominós verticales
y $n_1$ marcas sueltas, dados por
$$
 \begin{aligned}
      Q&=M-15q,\\
      n_2&=\eta-M-(7K-28)q,\\
      2n_1&=F-F_*-\eta+M+8q .
 \end{aligned}
$$
Son las ecuaciones de Mezclas, (6), con cero bandas del primer tipo
y cero barras de uno por tres. Por (1) y (5),
$$
            Q\ge0,\qquad n_2\ge K,\qquad n_1\ge8K^2 .
$$
En efecto para $n_2$ basta $W/12\ge K(10^{12}K+K)+2K+7Kq$.
Los parámetros $C,\eta,F,k$ coinciden, de modo que coincide el área
y $n_1$ es entero.

Así se aplica directamente la colocación de Mezclas, §4, desde
(7). En la base las bandas completas de cuadrados van protegidas
por al menos dos filas completas de dominós. En las bandas parciales
bastan las marcas sueltas para completar los anchos. El resto de
las marcas llena filas completas. El argumento solo necesita
$K\ge6$ y las tres desigualdades anteriores. De este modo se realizan
las frecuencias y queda probado el teorema. $\square$

## 5. Control auxiliar

El [programa](control_cuatro_y_exteriores_mixtos.py) con Python 3 y
aserciones activas genera geometrías mediante grupos disjuntos de
exteriores con posibles centros distintos de la recta larga. Se trabaja
por multiplicidades, sin desplegar la recta. El [registro](cuatro_y_exteriores_mixtos.log)
incluye 432 ensayos mixtos con $57\le K\le254$ en los que se cumple
(1). Se comprobaron las identidades, el histograma final a partir
de las bandas y las filas disponibles. La prueba no depende de estos
ensayos.
