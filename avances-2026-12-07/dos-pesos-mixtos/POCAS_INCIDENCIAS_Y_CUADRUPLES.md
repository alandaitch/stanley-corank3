# Pocas incidencias de unitarios con pesos hasta cuatro

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Sea $N$ de rango tres sin lazos. Los tamaños de sus clases
paralelas, llamados pesos, están entre uno y cuatro. Escribimos
$u,t,v$ para los números de unitarios, triples y cuádruples
respectivamente, permitiendo cualquier cantidad de dobles.
No exigimos que aparezcan todos los pesos. Sean $r$ el rango del
dual y $h$ el vector del complejo de independencia del dual.

Para cada recta $L$ de la simplificación, incluso de dos puntos,
sean $w_L$ su masa e $i_L$ su cantidad de unitarios. Usamos
$$
 \begin{gathered}
    W=r-2,\quad c_L=(w_L-5)_+,\quad B=\max c_L,\quad K=W-B,\quad
    F=\sum i_L-u ,\\
    H=h_{r-3},\qquad k=H-h_{r-2},\qquad
    C=h_{r-2}-h_{r-1},\qquad J=h_{r-1}-h_r,\qquad T=h_r .
 \end{gathered}
$$
Como en las notas de tres caídas llamamos cortes a los $c_L>0$.

**Teorema candidato.** Si
$$
   h_{r-3}\ge h_{r-4},\qquad k>0,\qquad K\ge100000,\qquad
                  27F+17k\le 99H/100 ,                              \tag{1}
$$
entonces $h$ es una O-sucesión pura. En particular, dado $c\ge10^8$,
basta que
$$
   h_{r-3}\ge h_{r-4},\qquad 0<k\le cK,\quad
   K\ge50c,\quad F\le H/100 .
$$
Se usa [Tres colas](TRES_COLAS.md), asistido por cómputo, para
unos casos con a lo sumo dos pesos distintos del dos, contando
puntos. El argumento restante es a mano.

Adaptamos [Dos diagonales sin triples](DOS_DIAGONALES_SIN_TRIPLES.md),
en adelante DS, y [Diagonales con unitarios](DIAGONALES_CON_UNITARIOS.md),
DU. El punto delicado es el gasto fijo de $F$ cuando hay muy pocos
unitarios o ninguno. En esa situación algunos rectángulos de dos por
tres usarán un tres en lugar de una unidad de $F$.

## 2. Parámetros de la construcción

Escriba $m_j$ para el número de rectas de masa $j$. Para $a=3,4$
sea $F_a$ la suma, sobre los puntos de peso $a$, del número de
rectas incidentes menos uno. Por [Diferencias](DIFERENCIAS.md),
§2, y el numerador del dual hasta grado $r+2$,
$$
 \begin{aligned}
    \delta&=h_{r-3}-h_{r-4}=W-\sum c_L\ge0,\\
    H&=\binom{W+1}2-\sum\binom{c_L+1}2\ge WK/2,\\
    k&=m_{\ge5}-1-\delta,\qquad C=2k+m_4+\delta-F_4,\\
    J&=2C+m_3-F_3-k,\qquad F=2T-J .
 \end{aligned}                                                       \tag{2}
$$
En particular se prueba la implicación de la segunda condición
numérica del teorema a (1), pues $k/H\le 2c/K\le1/25$. Las
correcciones por puntos de peso cuatro comienzan en grado $r-1$.
Allí el coeficiente del numerador es $F_4-m_4$, lo que explica
el término nuevo en $C$.

Para un conjunto de puntos $S$ ponga
$$
                \tau(S)=1-|S|+\sum_L (|S\cap L|-1)_+ .
$$
Lo usaremos con los triples, con los cuádruples o con ambos juntos.
En los tres casos $0\le\tau(S)\le K$. Para $S$ no vacío la primera
cota sale de la conexión y la segunda de $c_L\ge(|S\cap L|-1)_+$
descontando un corte máximo, que cubre a lo sumo $|S|-1$ en esa
suma. Si $S$ es vacío vale $\tau(S)=1$. Además la suma de grados
menos uno de sus puntos es el número de rectas que los tocan más
$\tau(S)-1$. En particular
$$
                  F_4\le m_{\ge5}+K-1\le k+2K .                    \tag{3}
$$

Llame pesados a los triples y cuádruples y sea $\tau$ el valor para
su unión. Denote por $s$ el número de rectas de masa cuatro con un
triple, por $L_0$ la cantidad de rectas de masa tres más la de masa
cinco sin pesados y por $D_+$ la cantidad de cortes sin pesados.
Entonces
$$
 \begin{aligned}
     J-C &=m_{\ge3}-1-F_3-F_4=L_0+m_4-s+D_+-\tau,\\
     s+L_0&\le F+1,\qquad D_+\le K+1 .
 \end{aligned}                                                       \tag{4}
$$
La primera cota de la segunda línea se debe a que cada recta contada
contiene un unitario y $\sum(i_L-1)_+\ge u-1$.

### Tablero y ajuste

Sea $g$ la cantidad de cortes de tamaño uno. Omitiremos $G$ de ellos,
conservando $j=g-G$. Usamos las mismas fórmulas de DS para
$$
   \epsilon=[\delta+G=1],\quad 2p+3q=\delta+G-\epsilon,\quad
   q\in\{0,1\},\quad p\ge0,\quad
   k'=k+p+2q,\qquad P=k'-2G=k+(\delta-3G+q-\epsilon)/2 .
$$
La elección ordinaria de DS toma primero
$$
       G=\min\left(g,\left\lfloor(2k+\delta-1)/3\right\rfloor\right).
$$
Si deja $j=1$ y $G\ge1$ se disminuye $G$ en uno. Como $k\ge g-1-\delta$,
$$
                   P\ge0,\qquad j\le(g+\delta+8)/3 .              \tag{5}
$$
También usaremos la elección $G=g$, $j=0$, cuando comprobemos
directamente que su valor $P_0$ de $P$ es no negativo.

El tablero de DS, §3, tiene área $A=H+G+p+3q$. Se obtienen los
grados pedidos realizando las frecuencias $(T,J,C+q,k',G)$ para
las edades de cero a cuatro. En efecto, las dos diagonales
adicionales corrigen los grados $r-2$ y $r-3$ como en DS y
desde $r-4$ hacia abajo la fórmula del tablero no tiene correcciones
por puntos. Estas frecuencias son no negativas por el orden de los
signos de Diferencias y $k>0$.

Basta ajustar $F$, las edades tres y cuatro y $\psi=2J-A+2k'$.
Por (2) y (4),
$$
 \begin{aligned}
     2(\psi+G)
       &=L_0+D_+-\tau-s+F_4-F+G-q-\epsilon,\\
      |\psi+G|&\le F+k/2+2K+2 .                                    \tag{6}
 \end{aligned}
$$
Para la segunda línea basta acotar la primera entre $-2F-K-3$
y $k+4K+3$, pues $G\le K+1$ al separar el máximo.

## 3. Tres modos de pagar los interiores

Demostraremos que basta alguno de los modos siguientes y que
siempre se dispone de uno, excepto en los casos que se resuelven
por Tres colas.

* **I.** La elección ordinaria con $F\ge j+31$.
* **II.** $G=g$ y $P_0\ge16$.
* **III.** $G=g$, $P_0\ge0$, todos los cortes restantes pares y
  $\delta+G$ par.

En I se conservan las piezas de los §§4 y 5 de DS, con coste
$a_*+21|\psi_*|\le55W+1100$. Aquí $a_*$ es el área fijada,
$\psi_*$ su aporte a $\psi$. En efecto, en la parte combinatoria de
esos apartados solo se usa la cota de $j$ en (5), $F\ge j+31$ y
$k=m_{\ge5}-1-\delta$, además de la cota de $K$. Así el
aporte $F_*$ está entre cero y $F$.

En II y III no se conservan cortes uno. Por tanto en DS, §4, solo
hay índices ordinarios. En II cambie cada pieza de filas $100,211$
por la barra $210,321$ de [Dos diagonales](DOS_DIAGONALES_Y_EDAD_CUATRO.md),
§4. Ocurre a lo sumo dieciséis veces, pues son los únicos aportes
a $F_*$ y el coste en $F_*$ de los interiores ordinarios no excedía
dieciséis. La nueva pieza tiene $F_0=\psi_0=0$, un tres y ningún
cuatro. No cambia el coste y se mantiene la compatibilidad.
En III todos los índices ordinarios tienen longitudes pares, de
modo que los cruces internos se llenan íntegramente con cuadrados
ordinarios. En estos modos $F_*=0$.

En los tres casos se obtienen $b_3\le P$ treses en las regiones
fijadas, sin cuatros. En los bloques libres se sigue DS, §6,
con $P-b_3$ en vez de $P$ treses adicionales a los $2G$.
La cuenta de área de allí, antes de usar las cotas de ese texto,
requiere a lo sumo
$$
             55W+1100+21G+6(P+F)+21(|\psi+G|+17)+528 .
$$
Aquí $21G+6P\le12W+6k+3$ por $G+\delta\le W$. Con (6) queda
a lo sumo
$$
                   109W+2030+27F+17k\le H
$$
por (1) y $H/100\ge500W$. Esto prueba la suficiencia.

## 4. Elegir el modo con triples o con al menos dos unitarios

En cada recta por un unitario la masa de los demás puntos es a lo
sumo $4+c_L$. Así
$$
               4F\ge uW-\sum i_Lc_L,\qquad
               4F\ge K\quad\text{si }u\ge2 .                     \tag{7}
$$
Para la segunda cota, si los unitarios no son colineales se
obtiene $4F\ge W$ en la primera. Si están en una recta $A_0$,
al excluirla cada uno ve masa exterior al menos $W-c_{A_0}$.
Los cortes restantes se cobran a lo sumo una vez y suman a lo sumo
$W-c_{A_0}$. Así $4F\ge(u-1)(W-c_{A_0})$.

Si $u\ge9$, en todo corte uno hay a lo sumo seis unitarios.
Resulta $4F\ge u(g+\delta)-6g\ge3(g+\delta)$. Por (5) y (7) vale I.
Si $2\le u\le8$ y $t\le1$, los cortes uno con un solo unitario
deben tener un triple, por paridad. Los que tienen más unitarios
pueden cobrar cada incidencia a un par ordenado de ellos. De ahí
$$
         4F\ge u(g+\delta)-ut-u(u-1),\qquad
         j\le(2F+16)/3
$$
y alcanza I.

### Dos o más triples y a lo sumo ocho unitarios

Sea $\tau_3$ el valor de $\tau(S)$ para los triples. Escriba $h_L$
para su cantidad en $L$. Sean $g_0,g_1$ las cantidades de cortes uno
sin triple y con triple respectivamente, $D_0$ la cantidad de rectas
sin triple de masa al menos cinco. Contando desde los triples como
en DU, §2,
$$
 \begin{aligned}
  2F_3&=tW+s-\sum h_Lc_L,\qquad k=F_3-\tau_3+D_0-s-\delta,\\
  g_1&\le\binom t2+tu,\qquad s\le tu .
 \end{aligned}                                                       \tag{8}
$$
Estas fórmulas siguen siendo válidas con cuádruples. Cada recta con
un triple ve desde éste masa $2+c_L-[w_L=4]$ y si hay un solo
triple en un corte uno tiene que haber un unitario. A lo sumo una
recta tiene más de $(t+1)/2$ triples. Descontando los $g_0$ cortes
uno al acotar la suma de (8) se obtiene
$$
    2F_3\ge (t-1)K/2+(t+1)(\delta+g_0)/2+s .
$$
Con $D_0\ge g_0$ sigue
$$
       P_0\ge(t-1)(K+\delta+g_0)/4-\tau_3-3g_1/2-s/2-1/2 .
$$
Para $t\ge14$ bastan $\tau_3\le K$, $g_1\le K+1$ y $s\le8t$.
Para $2\le t\le13$ se usan $\tau_3\le\binom t2\le78$,
$g_1\le182$ y $s\le104$. En ambos casos $P_0\ge16$ y vale II.

### Un triple y un unitario

Sea $R$ la suma de los cortes de tamaño al menos dos en rectas sin
el triple. Ahora $2F_3=\delta+g_0+R+s$ y $g_1+s\le1$. De (8)
obtenemos $P_0\ge R/2-2$. Si $P_0\ge16$ sirve II. En el resto
$R<36$. Por el unitario pasa a lo sumo un corte con el triple
y ningún corte uno sin el triple. Luego $4F\ge K-R$. La elección
ordinaria conserva a lo sumo dos cortes uno, pues $P_0\ge-2$
da $2k+\delta-3g\ge-5$. Basta I.

## 5. Dos cuádruples cuando $u+t\le1$

Si $v\le1$, hay a lo sumo dos puntos cuyo peso difiere de dos y
se aplica Tres colas, distinguiendo algún punto adicional si hace
falta. Supongamos $v\ge2$ y elijamos dos cuádruples en su recta $A_0$.
Sean $n$ la cantidad de puntos exteriores y $d\in\{0,1\}$ la de
unitarios exteriores. La masa exterior $K_0=W-c_{A_0}$ satisface
$$
                K_0\ge K,\qquad K_0\ge2n-d .
$$
Para los dos cuádruples, sean $n_1,n_2$ las cantidades de rectas
distintas de $A_0$ que los contienen respectivamente.
Todas esas rectas tienen masa al menos cinco y en cada haz el coste
en cortes es $K_0-n_i$, pues desde el cuádruple se descuenta uno
por grupo de exteriores. Los dos haces son disjuntos al quitar la
recta común. Queda
$$
            2K_0-n_1-n_2\le K_0,\qquad K_0\le2n .
$$
En particular no puede haber otro cuádruple exterior, ni triple
exterior porque de haber triple no habría unitario. Por tanto
$K_0=2n-d$. Escriba $\rho=2n-n_1-n_2$. Entonces
$$
       \rho+\delta+
         \sum_{L\text{ fuera de ambos haces y de }A_0}c_L=d .      \tag{9}
$$
No hay un tercer cuádruple en $A_0$ porque gastaría al menos
$K_0-n=n-d>1$ en esa suma. Así $v=2$.

Si $u=t=0$ se aplica Tres colas. Si $u=0,t=1$, el triple está
en $A_0$ y $d=0$. Los haces de los cuádruples tienen todos los
grupos de un solo punto y los $2n$ cortes correspondientes
miden uno. Todo otro corte, salvo el de $A_0$, es nulo. Por tanto
también el triple ve los $n$ exteriores en rectas distintas, pues
dos dobles con él ya darían corte positivo. Hay al menos $3n+1$
rectas de masa al menos cinco. Así $k\ge3n$, $g=2n$, $\delta=0$
y $P_0\ge0$. El corte de $A_0$ es par y sirve III.

Queda $u=1,t=0$. Ahora $g\le2n$, pues el corte de $A_0$ excede uno
y los demás suman a lo sumo $2n$. Sea $m$ la cantidad de rectas
formadas por el unitario y dos dobles. Afirmamos
$$
                    F\ge n/2,\qquad m\ge n-F-\rho .
$$
Si el unitario está en $A_0$, por (9) los $n$ dobles exteriores
se reparten desde él en grupos de tamaño uno o dos. Entonces
$m=n-F$. Si el unitario es exterior, sea $l$ el número de dobles
en $A_0$. Las dos rectas del unitario con los cuádruples usan en
total $e\le\rho$ dobles, porque cada uno incrementa el defecto
$n-n_i$ en el haz correspondiente. Quedan $n-1+l-e$ dobles en
$F-1$ rectas por el unitario. Ninguna puede contener tres dobles
porque consumiría al menos dos unidades del presupuesto (9).
Así $F\ge1+(n-1-e)/2\ge n/2$ y $m=n+l-e-F$.

Al contar los dos haces, $A_0$ y esas $m$ rectas,
$$
         k\ge2n-\rho+m-\delta\ge3n-F-2
$$
por (9). La elección ordinaria de $G$ deja entonces
$j\le2F/3+4$, usando $g\le2n$ y permitiendo el ajuste final de
una unidad. Como $F\ge n/2\ge K/4$, esto da I. Quedan cubiertos
todos los casos. $\square$

## 6. Controles auxiliares

El [programa](control_pocas_incidencias_y_cuadruples.py) de Python 3
con aserciones activas produjo este
[registro](pocas_incidencias_y_cuadruples.log). Se recalculó la serie
del dual mediante los subconjuntos generadores en 4 092 geometrías
ponderadas de cinco puntos. Hubo 4 627 elecciones del número de
omisiones con $\delta\ge0$ y $k>0$. Se probaron también 2 277
configuraciones con dos cuádruples y cien mil perfiles aritméticos.
Las pruebas de las identidades y de los márgenes son independientes
de estos ensayos.
