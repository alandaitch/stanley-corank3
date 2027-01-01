# Triples de rango tres con masa hasta cuarenta y siete

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

**Teorema candidato asistido por cómputo.** Sea $N$ de rango tres, sin lazos,
con $u,b,t$ clases de pesos uno, dos y tres, respectivamente, y ninguna otra.
Supongamos que los triples tienen rango tres y la masa $n=u+2b+3t$ es a lo
sumo 47. Sean $r=n-3$ y $h$ el vector del complejo de independencia del dual.
Si $h_{r-3}\le h_{r-2}$, entonces $h$ es una O-sucesión pura.

Los dos últimos descensos pueden tener cualquier orden relativo. Para tratarlos
juntos se usan franjas verticales donde se calcula, para cada cantidad de
celdas de edad dos, un intervalo de cantidades realizables de edad uno.
Las franjas aprovechan los escalones del borde para dar más celdas de edad dos
que de edad uno en los casos que lo requieren.

Partimos de [Tres pesos y dos caídas](TRES_PESOS_DOS_CAIDAS.md), en adelante
TP. Sean $M=u+b+t$ y $W=n-4=r-1$. Cada recta de la simplificación, incluidas
las de dos puntos, tiene composición $(i,j,h')$ en orden creciente de pesos.
Su masa es $w=i+2j+3h'$ y su corte es $c=(w-4)_+$. Listamos los cortes positivos
en orden no creciente, con $k$ entradas, $o$ impares y dos máximos $B,B_2$ en
ese orden. Los tres lados de un triángulo de triples dan tres cortes de al
menos dos. Ponemos
$$
 \ell=W-\sum c,\quad H=\binom{W+1}2-\sum\binom{c+1}2,\quad
 D=H-h_{r-1},\quad J=h_{r-1}-h_r .
$$
Por TP, §2, $\ell=h_{r-2}-h_{r-3}\ge0$ y $H=h_{r-2}$. Para $F,F_3$ sumamos
sobre los unitarios y los triples, respectivamente, la cantidad de rectas
por punto menos uno. Si $n_j$ cuenta las rectas de masa $j$, tenemos
$$
 F=2H-2D-3J,\qquad 2D-J=F_3-\ell-n_3,\qquad D=k+n_4-\ell-1.        \tag{1}
$$
La última igualdad usa $D=\sum(w-3)_+-(n-3)$.

Se admiten las siguientes reducciones.

- Por [Caída final](CAIDA_FINAL.md), $D>0$. Por [Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores)
  y el [Corolario D](../../avances-2026-11-30/diez-clases/RESULTADO.md), $M\ge11$
  y cada recta deja al menos seis puntos fuera. Alguno de ellos es triple.
  Así $13\le W\le43$ y $B\le W-8$.
- Por [Peso común en el exterior](PESO_COMUN_EN_EL_EXTERIOR.md), los puntos de
  peso uno o dos tienen rango tres, de modo que $i+j<u+b$ en toda recta.
- Por TP, §4, $b+t\le u+2-\ell$. Resultan $u\ge5$, $3\le t\le15$,
  $0\le b\le15$ y $U=u+t\ge8$. En efecto $3b+4t\le n+2$.
  Por [Cinco a ocho impares](CINCO_A_OCHO_IMPARES.md), abreviado CI, basta
  estudiar $U\ge9$.

## 2. Franjas de ancho seis

Por TP, §2, basta hallar marcas en el tablero del triángulo $x+y<W$ de
coordenadas enteras no negativas con los cortes y $\ell$ posiciones libres.
Recorremos las $W$ abscisas. Una posición libre en $x$ tiene altura $W-x$.
Un corte de longitud $c$ que comienza en $x$ da altura $W-x-c$ en sus $c$
columnas. Usamos cada corte una vez, sin superponer intervalos. El tablero
tiene $H$ celdas. La edad es la distancia a una marca subiendo o avanzando
a la derecha. Todas las edades deben ser a lo sumo dos y se piden $D$ doses
y $J$ unos. Para cada marca en $(x,y)$ se toma el maximal $X^xY^yZ^{r-x-y}$.

Dividimos el tablero en franjas verticales de ancho seis desde la izquierda,
permitiendo un ancho inicial menor, de uno a seis, y completando al final
con columnas vacías. Las reglas siguientes bastan para que dos franjas
cualesquiera puedan usarse juntas en sus posiciones.

- Etiquetamos cada celda con una edad $a=0,1,2$. Un cero se marca.
- Si $a>0$, exigimos $a=1+\min(d,s)$, donde $d,s$ son las etiquetas a
  derecha y arriba dentro de la franja y se pone dos para la que falte.
- Si hay una sucesora en la franja siguiente, prohibimos $a=2$.

Un uno alcanza un cero interno. Un dos tiene un uno interno y no tiene
sucesora marcada, ni interna ni externa. Por tanto la edad real coincide
con la etiqueta. Se puede usar cualquier combinación de las asignaciones
aceptadas en las franjas.

**Cálculo de intervalos.** Para una franja se procesan las filas de arriba
abajo. Para cada fila final etiquetada y cada número acumulado $D'$ de
doses guardamos un intervalo de números de unos. Partimos de la fila vacía,
$D'=0$, intervalo $[0,0]$. Para cada fila nueva se prueban todas las
etiquetas que satisfacen las reglas con la anterior. Se suma su número de
doses a $D'$ y se traslada el intervalo por su número de unos.

Al reunir varias opciones en un estado guardamos intervalos que se solapan
o se tocan por su unión. Si hay un hueco se conserva el de menor inicio.
Las filas se codifican en base tres con la celda de la izquierda como cifra
menos significativa. Para cada estado de salida se recorren las filas de
entrada en orden de código creciente. Al terminar una franja se descarta
el código de fila reuniendo los intervalos en el mismo orden. Después se
combinan las franjas de izquierda a derecha, sumando tanto las cantidades
de doses como los intervalos. Para un total de doses se recorre en orden
creciente la cantidad ya conseguida antes de la franja nueva.

Este cálculo puede perder soluciones al descartar intervalos. Por inducción
cada entero que se conserva tiene una construcción, pues la suma de dos
intervalos enteros es el intervalo de las sumas de extremos. Las tablas se
reutilizan conociendo solo las alturas de la franja y la altura de la primera
columna posterior. Si el ancho inicial es menor que seis se completan sus
alturas con ceros, guardando por separado la altura posterior efectiva.

## 3. Cotas para las incidencias

Dada una lista y los tamaños $u,b,t$, sea $m$ el máximo número de triples
sobre una recta y $\tau=1-t+\sum(h'-1)_+$. Usamos [Rango tres entre los
triples](RANGO_TRES_ENTRE_TRIPLES.md), §2, en adelante RT. Solo necesitamos
las cuentas previas a la sustitución $u\ge140$. Tenemos $2\le m<t$,
$3m\le B+4$. Defina
$$
 \begin{aligned}
 \alpha&=\max\left((m-1)(t-m),\left\lceil(t-1)(t-m)/m\right\rceil\right),\\
 \beta&=\min\left(\binom{t-1}2-\binom{m-1}2,
      \left\lfloor(u+t-b-m-\ell)/2\right\rfloor,
      \left\lfloor(W-\ell-B-B_2)/2\right\rfloor\right).
 \end{aligned}
$$
Se tiene $\alpha\le\tau\le\beta$. En la segunda cota superior se usa
$$
 S+2\tau+b+m+\ell\le u+t,\qquad
 S=\sum_{h'>0}(i-1)_+ +\sum_{h'=0}c.                                \tag{2}
$$
Es (2) de RT conservando $\ell$ como en (6) de TP. La última cota sigue de
que dos rectas suman a lo sumo $t-1$ en $\sum(h'-1)_+$ y los restantes
cortes aportan al menos dos por unidad de la suma. Además
$$
 \sum_c\binom{\min(m,\lfloor(c+4)/3\rfloor)}2\ge\binom t2
$$
por parejas de triples.

**Cotas de $D,J$ y sus combinaciones.** Por TP, (5) y (7), antes de la
última estimación de (7), se tiene
$$
 \begin{aligned}
 D &\ge N_0=\max(1,(t-m)u+m(2\alpha-t+2)-t-\alpha),\\
 D-J&\le\tau\le\beta,\qquad
 2D-J\le Q=t(M-2)-m(m-2)-\ell .                                      \tag{3}
 \end{aligned}
$$
La última cota usa (1). Para $F_3$ cada triple puede aportar a lo sumo
$M-2$, con una reducción de al menos $m-2$ para cada triple de una recta con
$m$. También $J\ge0$. En efecto RT da $D\ge (t-m)u+(m-2)\tau-2$.
Para $m\ge3$ esto excede $\tau$. Para $m=2$ usamos $\tau=\binom{t-1}2$ y
$(t-2)u-2\ge\tau$ por $u\ge\max(5,t-2)$.

Por CI, (1), si $i_L^*$ es el número de puntos impares de una recta,
$$
  2H-4J=F+2D-J=o-\ell+2\sum_L\lfloor i_L^*/2\rfloor-U .
$$
La suma de partes enteras está entre $U$ y $\binom U2$. La cota superior
cuenta parejas. Para la inferior, los impares tienen rango tres porque
incluyen los triples. La matriz de incidencias con las rectas que contienen
al menos dos impares, multiplicada por su traspuesta, es la matriz de unos
más una diagonal estrictamente positiva. Por rango tiene al menos $U$
columnas. Así
$$
     2H-o+\ell-U(U-2)\ \le\ 4J\ \le\ 2H-o+\ell-U .                    \tag{4}
$$

**Cotas de $F$.** Para un corte máximo elegimos $(i,j,h')$ de masa $B+4$
con $0\le i\le u$, $0\le j\le b$, $0\le h'\le m$, $i+j<u+b$, $s=M-i-j-h'\ge6$.
Por (2), $S\le S_0=u+t-b-m-\ell-2\alpha$. Pedimos $i\le S_0+4$ y que la
contribución de la recta a $S$ no exceda $S_0$. Tomamos $G$ como el mínimo
entre las opciones del máximo de estas tres expresiones
$$
 u\left\lfloor\frac{W+2}{B+3}\right\rfloor,\quad
 is-\binom s2+(u-i)(i+j+h'-1),\quad
 \operatorname{trunc}\left((i-1)(W-B)/3\right)+(u-i)(i+j+h'-1).
$$
Si no hay opciones se descartan los tamaños elegidos. La primera expresión
acota $F$ porque cada unitario ve masa $W+3$ en grupos de masa hasta $B+3$.
Para las otras dos se usa (6) de [Uno o dos triples](UNO_O_DOS_TRIPLES.md).
En concreto cada unitario exterior ve al menos $i+j+h'$ rectas. Los $i$
unitarios elegidos ven en principio $is$ grupos de exteriores y el ahorro
no puede superar $\binom s2$ por unicidad de la recta de cada pareja.
También se puede sumar en esos $i$ unitarios la igualdad
$3(f_x-1)=W-\sum_{L\ni x}(w_L-4)$ con $f_x$ rectas por $x$. Cada otro
corte se descuenta a lo sumo una vez, de donde sale $(i-1)(W-B)$ antes de
dividir por tres. Se permite truncar hacia cero porque $F$ es entero.

Para el conjunto de todos los cortes se tiene además
$$
        3F\ge uW+5bt+12\binom t2-\sum c(c+4).                         \tag{5}
$$
En efecto, en un corte positivo
$c(2j+3h')\ge5jh'+12\binom{h'}2$. Para $h'\ge2$ basta expandir con
$c\ge2j+3h'-4$, para $h'=1$, $j\ge1$ basta $c\ge2j-1$ y los demás casos
son inmediatos. Todas las parejas pertinentes están en cortes positivos.
Sumamos la igualdad para $3(f_x-1)$ sobre los unitarios, descartando los
sumandos favorables de masas menores que cuatro y usando
$-ic=-c(c+4)+c(2j+3h')$. Se exige $F\ge f$, con $f$ el máximo de $G$ y
la cota de (5) dividida por tres y redondeada hacia arriba.

## 4. Primer recorrido

Para $13\le W\le43$ recorremos todas las listas de cortes enteros positivos
en orden no creciente de suma hasta $W$, con $B\le W-8$ y tercer corte al
menos dos. Probamos los $t,b$ del §1 con $u=W+4-2b-3t$ y todos los $m$ del
§3. Para una opción viable anotamos las seis cotas de los §§1 y 3
$$
 D\ge N_0,\quad D-J\le\beta,\quad 2D-J\le Q,\quad
 j_0\le J\le j_1,\quad 2H-2D-3J\ge f ,
$$
donde $j_0,j_1$ vienen de (4), con $j_0\ge0$. El control puede redondear
una cota negativa hacia cero cuando el parámetro ya es no negativo.

Por rapidez tomamos primero las seis cotas menos restrictivas, cada una
por separado, entre las opciones de la lista. Recorremos $D$ desde el
mínimo $N_0$ hasta $(2H+3\beta-f)/5$ con esas cotas, y el intervalo entero
de los $J$ que satisfacen todas para ese $D$. Descartamos lo realizado
por las franjas del §2 con primer ancho seis, cortes en orden no creciente y
libres al final. Para los pares que quedan exigimos las seis cotas
simultáneamente para alguna opción individual.

## 5. Conteo de parejas

Adaptamos el §5 de [Tableros de dos triples o de uno](TABLEROS_DE_DOS_TRIPLES.md)
y el §5 de CI. Para cada lista pendiente y opción de $u,b,t,m$ que admite
algún par pendiente empezamos con los seis saldos de parejas
$$
          X,Y,Z,G',V,A=\binom u2,\binom b2,ub,ut,bt,\binom t2.
$$
En cada corte $c$ elegimos una terna $(i,j,h')$ de masa $c+4$, de dos
a $M-6$ puntos, dentro de los tamaños disponibles, con $i+j<u+b$.
Los valores de $h'$ tienen máximo exactamente $m$. En cortes iguales
ordenamos las ternas por $(h',j)$ no decreciente. Sobre dos rectas los
recuentos de cada peso y el número total de puntos suman a lo sumo el
respectivo tamaño global más uno. Descontamos las parejas de la terna
sin permitir saldos negativos.

Para los saldos de parejas de doble con triple y de dos triples se
requiere $V=A=0$ al terminar la lista. Se puede interrumpir una rama si
sus cortes restantes no alcanzan, sumando por corte para $A$ la cota del
§3 y para $V$ el máximo de
$h'\min(b,\lfloor(c+4-3h')/2\rfloor)$ con $0\le h'\le\min(m,\lfloor(c+4)/3\rfloor)$.

En las rectas restantes de masas hasta cuatro ponemos $P,a,d$ rectas de
tipos $(2,1,0),(3,0,0),(4,0,0)$, respectivamente. Exigimos
$2P\le Z$ y $P+3a+6d\le X$. Las demás son parejas. Por (1)
$$
 \begin{aligned}
 D&=k-\ell-1+Y+G'+P+d,\\
 2D-J&=t(M-2)-\ell-\sum_{\rm cortes}h'(i+j+h'-2)-Z+2P-a.
 \end{aligned}                                                       \tag{6}
$$
En efecto las parejas restantes de doble con doble y de triple con
unitario dan masa cuatro. Las de unitario con doble dan masa tres y para
$F_3$ solo reducen el máximo las agrupaciones en cortes positivos.
Para cada par pendiente de la lista ensayamos los $P$ de cero a
$\min(X,\lfloor Z/2\rfloor,D-k+\ell+1-Y-G')$. Recuperamos $d,a$ de (6) y
exigimos todas las cantidades no negativas. Se conservan perfiles que
pueden no provenir de matroides.

## 6. Segundas disposiciones y tabla

Hasta grado $W-1$ se usa la fórmula de TP, con binomial nulo si el
argumento superior es menor que dos,
$$
             h_j=\binom{j+2}2-\sum_c\binom{j-W+c+2}2 .
$$
Se agregan $H-D,H-D-J$ y se reúnen vectores iguales. Los cortes se
recuperan exactamente del vector. En efecto $1-h_j+2h_{j-1}-h_{j-2}$
cuenta los cortes de tamaño al menos $W-j$ para $1\le j\le W-1$,
tomando $h_{-1}=0$.

Para cada ronda $p=0,\ldots,29$ comenzamos con los cortes no crecientes y
$\ell$ ceros para las libres. Si $p\ge14$, para los índices $j$ desde cero
en orden creciente intercambiamos las posiciones $j$ y
$(13p+29j+pj)\bmod(k+\ell)$. Si $p$ es par invertimos la lista. Finalmente
rotamos hacia la izquierda $\lfloor p/2\rfloor$ posiciones. Probamos en
ese orden de cortes las franjas del §2 con anchos iniciales de seis a uno.

El [control](control_triples_de_rango_tres_hasta_43.cpp) recorre 2 047 910
listas con opciones y 76 996 313 270 pares de las cotas agregadas. Al
final del §4 quedan 18 627 pares. El §5 deja 1624 vectores y las rondas
los reducen a 340. La [tabla](maximales_triples_de_rango_tres_hasta_43.txt)
tiene el formato de Tableros. Cada línea da el vector, una barra vertical y
pares de exponentes de maximales cuyo tercer exponente es $r$ menos la
suma de los otros dos. Otra instancia de Codex buscó los maximales de
grado fijo por recocido simulado usando como costo la suma de diferencias
absolutas en todos los grados, sin imponer el tablero. El control exige
exactamente el conjunto de vectores pendientes y enumera los divisores de
cada familia, con coincidencia de los 7274 coeficientes. Esto concluye
la prueba candidata. $\square$

Para reproducir el [registro](triples_de_rango_tres_hasta_43.log) desde
el directorio de esta nota se usa C++17 con aserciones activas.

~~~sh
c++ -std=c++17 -O3 control_triples_de_rango_tres_hasta_43.cpp -o control_hasta43
./control_hasta43 | diff - triples_de_rango_tres_hasta_43.log
~~~
